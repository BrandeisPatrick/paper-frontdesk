"""Read-only transport and cost audit of the held second attempt.

No key, cases, agreement statistics, vote values, result files or network.
This deliberately cannot create a meter, release a key or qualify a test.
"""
from collections import Counter
from decimal import Decimal as D
from pathlib import Path
import sys

from .anthropic import _vote, require
from .basis import SUPPORT
from .capture import _decode, _expected, _hash
from .collector import BASE
from .delivery import _identity, _total
from .guard import OUTPUT_LIMIT
from .price import MODELS, SIZE, per_call
from .repair import PREVIOUS

BODY = "d8421d7e7a438271637966a93afe19eb8d2d3eb4bac084c0e1d4fdc0147b428a"
RESERVATION = "f59ba918f7178aa55e1b46b4a66aa5661e491dba54a251f210ec84962a102479"
PLAN = "506f13c5b80f1db149f45a12e328e0dc95433337cd0d49a4e0798b61c10a21c4"


def receipt_chain(folder, ident, binding, raw):
    events = sorted(folder.glob("event-*.start"))
    require(len(events) == len(list(folder.glob("event-*.end"))) >= 3,
            "unpaired transport event")
    job = BASE + "/" + ident
    statuses = sorted(folder.glob("status-*"))
    require(len(statuses) == len(events) - 2, "unmatched status records")
    for pos, item in enumerate(events):
        start = _decode(item.read_bytes())
        end = _decode(item.with_suffix(".end").read_bytes())
        method, route, body = "GET", job, None
        if pos == 0:
            method, route, body = "POST", BASE, binding["body"]
            digest = binding["ack"]
        elif pos == len(events) - 1:
            route += "/results"
            digest = _hash(raw)
        else:
            status = statuses[pos - 1].read_bytes()
            require(_identity(_decode(status)) == ident, "unexpected status binding")
            if pos == len(events) - 2:
                require(status == (folder / "terminal").read_bytes(), "terminal mismatch")
            digest = _hash(status)
        require(start["method"] == method and start["route_digest"] == _hash(route.encode())
                and start["body"] == body and end["status"] == 200
                and digest and end["response"] == digest, "transport digest or route mismatch")


def inspect(root, *, measured=None):
    """Keep only format, billing and capture summaries, never votes or case IDs."""
    reports = []
    require(not (root / "projection-meter").exists() and not (root / "score-02.json").exists(),
            "this audit is for an unscored hold")
    _expected(root, "reservation", RESERVATION)
    plan = _decode(_expected(root, "projection-plan", PLAN))
    rows = _decode(_expected(root, "request", BODY))["requests"]
    expected = {r["custom_id"]: r["params"]["model"] for r in rows}
    require(len(rows) == len(expected) == SIZE * len(MODELS), "manifest mismatch")
    if measured is not None:
        require(set(measured) == set(expected), "missing or extra input measurements")
    jobs, messages = set(), set()
    total = D(0)
    for i, model in enumerate(MODELS):
        folder = root / f"envelope-{i}"
        binding = _decode((folder / "accepted").read_bytes())
        ack = _decode(_expected(folder, "transport-acknowledgment", binding["ack"]))
        terminal = _decode((folder / "terminal").read_bytes())
        ident = _identity(terminal)
        require(ident == _identity(ack) == binding["job"] and ident not in jobs and
                binding["body"] == plan["bodies"][i], "job mismatch")
        _total(terminal, True)
        jobs.add(ident)
        files = list(folder.glob("unreconciled-*")) + list(folder.glob("results"))
        require(len(files) == 1, "unique raw response required")
        raw = files[0].read_bytes()
        receipt_chain(folder, ident, binding, raw)
        if files[0].name == "results":
            require(_hash(raw) == _decode((folder / "receipt").read_bytes())["capture"],
                    "changed capture")
        data = [_decode(line) for line in raw.splitlines()]
        require(len(data) == SIZE, "missing response")
        invalid = Counter()
        charge = D(0)
        read = written = 0
        for row in data:
            require(expected.pop(row["custom_id"]) == model, "wrong request or model")
            result = row["result"]
            try:
                _vote(result, model, repair=True)
            except ValueError as error:
                require(i < 2 and str(error) == "invalid comparison fields or verdict",
                        "unclassified validation failure")
                blocks = result["message"]["content"]
                reply = _decode(next(b["text"] for b in blocks if b["type"] == "text").encode())
                require(list(reply) == [*SUPPORT, "flag"] and type(reply["flag"]) is bool and
                        all(type(reply[k]) is str for k in SUPPORT), "invalid type or field")
                missing = tuple(k for k in SUPPORT if not reply[k].strip())
                require(missing, "unexpected format violation")
                invalid[missing] += 1
            msg = result["message"]
            require(msg["id"] not in messages, "duplicate response")
            messages.add(msg["id"])
            usage = msg["usage"]
            n, m = usage["input_tokens"], usage["output_tokens"]
            require(type(n) is int and 0 < n <= 100000 and type(m) is int and
                    0 < m <= OUTPUT_LIMIT and not any(usage.get(k) for k in (
                        "cache_creation_input_tokens", "cache_read_input_tokens",
                        "server_tool_use", "iterations")), "unexpected billing")
            if measured is not None:
                require(n == measured[row["custom_id"]], "input count differs from preflight")
            read += n
            written += m
            charge += per_call(model, n, m, batch=True)
        reports.append((model, dict(invalid), read, written, charge, _hash(raw)))
        total += charge
        print(model, "format failures", dict(invalid), "tokens", read, written,
              "USD", charge, "raw sha256", _hash(raw))
    require(not expected and len(messages) == 1800 and len(jobs) == 3, "incomplete account")
    print("held run usage", total, "cumulative", total + PREVIOUS,
          "headroom", D(50) - total - PREVIOUS)
    return tuple(reports)


if __name__ == "__main__":
    inspect(Path(sys.argv[1]))
