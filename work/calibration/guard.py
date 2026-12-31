"""Offline checks for a single 2(a) manifest. No API, credentials or data files.

This module cannot authorize a run. The caller independently verifies authority,
provider prices, payload provenance and the current ledger before any submission.
"""

from collections import Counter
from dataclasses import dataclass
from decimal import Decimal as D
from hashlib import sha256

from .anthropic import _json, _vote, prepare, require
from .price import MODELS, SIZE, per_call


TOTAL = D("50")
FIRST_BATCH = D("12.60")
OUTPUT_LIMIT = 512
MAX_BYTES = 256_000_000
PAD = 1024


@dataclass(frozen=True)
class Manifest:
    payload: bytes
    fingerprint: str
    # identifier, model, bytes for the exact request parameters
    entries: tuple[tuple[str, str, int], ...]


@dataclass(frozen=True)
class Estimate:
    stress: D
    measured_with_margin: D
    reserve: D
    remaining_after_reservation: D


def freeze(evidence, nonce, *, repair=False):
    """Produce stable bytes with joined IDs and disjoint order for each model."""
    batches = prepare(evidence, nonce, OUTPUT_LIMIT, repair=repair)
    rows = sorted((r for batch in batches.values() for r in batch),
                  key=lambda r: r["custom_id"])
    payload = _json({"requests": rows}).encode()
    require(0 < len(payload) < MAX_BYTES, "payload too large")
    entries = tuple((r["custom_id"], r["params"]["model"], len(_json(r["params"]).encode()))
                    for r in rows)
    require(len({k for k, _, _ in entries}) == len(MODELS) * SIZE, "duplicate ID")
    require(Counter(m for _, m, _ in entries) == {m: SIZE for m in MODELS},
            "incomplete panel")
    return Manifest(payload, sha256(payload).hexdigest(), entries)


def _amount(x):
    require(isinstance(x, D) and x.is_finite() and x >= 0, "invalid cost")
    return x


def stress_price(manifest):
    """A stress scenario only. Not a token bound or payment authorization."""
    return sum(per_call(m, n + PAD, OUTPUT_LIMIT, batch=True)
               for _, m, n in manifest.entries)


def reserve(evidence, nonce, fingerprint, measurements, *, incurred, outstanding, fees, repair=False):
    """Measurements are independent (request ID, input token count) pairs.

    Require complete vendor counts. Use the larger of padded estimates and a
    conservative byte scenario, plus known additional charges. Hold the full
    tranche through any ambiguous submission. No account side effects.
    """
    manifest = freeze(evidence, nonce, repair=repair)
    require(manifest.fingerprint == fingerprint, "request bytes changed")
    expected = {k: m for k, m, _ in manifest.entries}
    measured = D(0)
    for k, n in measurements:
        require(type(k) is str and k in expected, "missing or duplicate count ID")
        require(type(n) is int and 0 < n <= 100_000 - PAD, "invalid input measurement")
        measured += per_call(expected.pop(k), n + PAD, OUTPUT_LIMIT, batch=True)
    require(not expected, "not all inputs counted")
    stress = stress_price(manifest)
    require(max(measured, stress) + _amount(fees) <= FIRST_BATCH,
            "batch would exceed its allowance")
    left = TOTAL - _amount(incurred) - _amount(outstanding) - FIRST_BATCH
    require(left >= 0, "not enough left for the reservation")
    return Estimate(stress, measured, FIRST_BATCH, left)


def _billed(usage, field):
    n = usage.get(field)
    require(type(n) is int and n >= 0, "missing or invalid metering")
    return n


def reconcile(evidence, nonce, fingerprint, responses, *, repair=False):
    """Preflight provider-captured results before opening the label key.

    Capture and keep every raw status and bill privately even on failure. Return
    list-price usage using the recorded batch tariff. Unknown usage, nonzero
    cache creation or extra tool charges require manual billing reconciliation.
    """
    manifest = freeze(evidence, nonce, repair=repair)
    require(manifest.fingerprint == fingerprint, "different frozen inputs")
    expected = {k: m for k, m, _ in manifest.entries}
    amounts = {m: D(0) for m in MODELS}
    seen = set()
    for row in responses:
        require(type(row) is dict and type(row.get("custom_id")) is str and
                row["custom_id"] in expected, "unexpected call identity")
        model = expected.pop(row["custom_id"])
        ident, _ = _vote(row.get("result"), model, repair=repair)
        require(ident not in seen, "duplicate message")
        seen.add(ident)
        usage = row["result"]["message"].get("usage")
        require(type(usage) is dict, "unmetered response")
        n = _billed(usage, "input_tokens")
        out = _billed(usage, "output_tokens")
        require(n > 0 and 0 < out <= OUTPUT_LIMIT, "inconsistent usage")
        for key in ("cache_creation_input_tokens", "cache_read_input_tokens"):
            if key in usage:
                require(_billed(usage, key) == 0, "check cache billing separately")
        for key in ("server_tool_use", "iterations"):
            require(not usage.get(key), "unexpected extended billing")
        amounts[model] += per_call(model, n, out, batch=True)
    require(not expected, "unaccounted calls")
    require(sum(amounts.values()) <= FIRST_BATCH, "reconcile unexpected overrun")
    return amounts
