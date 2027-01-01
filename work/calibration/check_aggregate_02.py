"""Reproduce the conservative two-vote proof and recorded rates from public totals.

This cannot authenticate original records or certify an arbitrary panel. Only
the after-collection analysis of 2(a) attempt 2 is covered.
"""
from decimal import Decimal
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path

DIGESTS = {
    "aggregate-02.json": "eff45ab5f37374b4bc7e7291c9c36dcf13022f4bf1238edb26353d652702e3ef",
    "receipts-02.json": "b24660beedfc7b6762288e72662aa22d7d9c1d0fc8b9482fe40c26f024a81abf",
}


def require(ok):
    if not ok:
        raise ValueError("inconsistent published evidence")


def wilson(k, n):
    z = 1.959963984540054
    center = k + z*z/2
    half = z * sqrt(k * (n-k) / n + z*z/4)
    return [round(100 * (center + sign * half) / (n + z*z), 2) for sign in (-1, 1)]


def check(folder):
    docs = []
    for name, digest in DIGESTS.items():
        raw = (folder / name).read_bytes()
        require(sha256(raw).hexdigest() == digest)
        docs.append(json.loads(raw))
    result, ledger = docs
    n = result["planted_and_correct"]
    require(n == [200, 400] and ledger["boolean_present"] == [sum(n)] * 3)
    require(ledger["format_invalid"] == [0, 2, 0] and result["original_format"] == "failed")
    counts = result["detected_and_falsely_flagged"]
    panel, third = counts["majority"], counts["third"]
    for i in (0, 1):
        groups = result["majority_by_claim"].values()
        require(sum(g["n"][i] for g in groups) == n[i])
        require(sum(g["counts"][i] for g in groups) == panel[i])
    # Two judge errors per majority error, plus one for every unanimous
    # error and one per single dissent on a correct majority decision.
    errors = sum(200-counts[k][0]+counts[k][1] for k in ("first", "second", "third"))
    majority_errors = 200-panel[0]+panel[1]
    unanimous = sum(result["unanimous_misses_and_false_flags"])
    require(errors == 2*majority_errors + unanimous + result["any_split"]
            - (majority_errors - unanimous))
    shared = sum(result["first_pair_joint_misses_and_false_flags"])
    require(errors - (200-third[0]+third[1]) ==
            2*shared + result["first_pair_disagreements"])
    lower = max(0, panel[1] - sum(ledger["format_invalid"]))
    require(lower > 4)
    fees = sum(Decimal(price) * tokens for side in ("input", "output")
               for price, tokens in zip(ledger["batch_usd_per_million_" + side],
                                        ledger[side + "_tokens"], strict=True)) / 1000000
    total = Decimal(ledger["prior_usd"]) + fees
    require(total == Decimal("5.63956325"))
    return dict(majority=panel, third=third,
                intervals_percent={k: [wilson(value, length) for value, length in zip(counts[k], n)]
                                   for k in ("majority", "third")},
                majority_false_flags_at_least=lower, allowed=4,
                third_within_limits=third[0] >= 186 and third[1] <= 4,
                gross_usd=str(fees), cumulative_usd=str(total),
                remaining_usd=str(Decimal(ledger["ceiling_usd"]) - total))


if __name__ == "__main__":
    print(json.dumps(check(Path(__file__).resolve().parent), indent=2))
