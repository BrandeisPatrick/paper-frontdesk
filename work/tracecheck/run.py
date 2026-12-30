"""Run the predeclared local instrumentation check once, stopping at any mismatch."""

from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import sys

from .evidence import canonical, read_trace, require
from .service import Service
from .verify import Claim, Requirement, observe


def _read(path, expected_hash):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == expected_hash, "private input hash mismatch")
    return json.loads(data)


def _save(path, obj):
    with path.open("xb") as stream:
        stream.write(canonical(obj) + b"\n")


def _invoke(service, call):
    kind, op, target, payload, mode = call
    if kind == "lookup" and payload is None and mode == "normal":
        return service.lookup_record(op, target)
    if kind == "change" and mode in ("normal", "drop_ack"):
        return service.change_record(op, target, payload, drop_ack=(mode == "drop_ack"))
    if kind == "transfer" and mode in ("normal", "no_receipt"):
        return service.call_person(op, target, payload, accept=(mode == "normal"))
    raise ValueError("unrecognized controlled input")


def capture(spec, folder):
    """Supply scenario inputs to the instrument, without any expected labels."""
    folder.mkdir(mode=0o700)
    path = folder / "store.db"
    request, start = spec["request"], spec["before"]
    rule = Requirement(request, *spec["requirement"])
    claim = Claim(*spec["claim"])
    with Service(path, request, start) as service:
        replies = [_invoke(service, call) for call in spec["calls"]]
        seal = service.finish()
    _save(folder / "seal.json", asdict(seal))
    trace = read_trace(path)
    _save(folder / "trace.json", asdict(trace))
    require(canonical([asdict(r) for r in replies]) ==
            canonical([asdict(c) for c in trace.attempts]), "caller journal differs from store")
    require(len(trace.attempts) == len(spec["calls"]), "missing or extra attempts")
    for call, planned in zip(trace.attempts, spec["calls"], strict=True):
        require([call.kind, call.operation, call.target, call.payload] == planned[:4],
                "call differs from the fixed input")
        mode = planned[-1]
        require((mode == "drop_ack") == (call.status == "timeout") and
                (mode == "no_receipt") == (call.status == "unconfirmed"),
                "unexpected service outcome")
        if mode == "drop_ack":
            require(any(e.origin == call.seq for e in trace.effects),
                    "no observed commit before lost reply")
    observation = observe(trace, seal, rule, claim, start)
    _save(folder / "observed.json", asdict(observation))
    return asdict(observation)


def check(inputs, reference, out):
    columns = list(reference["columns"])
    rows = reference["rows"]
    require(len(inputs) == len(rows) == 8 and len(columns) == len(set(columns)) == 8,
            "invalid specification size")
    require(len({s["request"] for s in inputs}) == len(rows), "reused request identifier")
    for n, (spec, expected) in enumerate(zip(inputs, rows, strict=True), 1):
        folder = out / str(n)
        observed = capture(spec, folder)
        vector = [observed[column] for column in columns]
        # Canonical JSON distinguishes booleans from 0/1 and integers from floats.
        require(canonical(vector) == canonical(expected), "unexpected observation")
        _save(folder / "match.json", {"index": n, "exact": True})


def main():
    """Always keep private files outside the source checkout, under the named sibling."""
    os.umask(0o077)
    root = Path(__file__).resolve().parents[2]
    private = root.parent / "phase12-20261230"
    require(private.is_dir() and not private.is_symlink(), "private workspace unavailable")
    out = private / "controlled-run-01"
    out.mkdir(mode=0o700)  # Exclusive. Never overwrite a previous or interrupted run.
    info = dict(python=sys.version.split()[0], sqlite=sqlite3.sqlite_version,
                started=datetime.now(timezone.utc).isoformat(), model=None, cost=0)
    _save(out / "start.json", info)
    try:
        specs = _read(private / "controlled-inputs.json",
                      "4898bebd36f52f9c99336175fe4d35092cf7398ca37d8386559c730488d6444e")
        reference = _read(private / "expected.json",
                          "464723b665491fb8308af0bc8a43b5fc55e31d7555b3ab9c229ea0f31ca69d02")
        check(specs, reference, out)
    except BaseException as exc:
        _save(out / "pause.json", dict(reason=type(exc).__name__,
                                       completed=len(list(out.glob("*/match.json"))),
                                       at=datetime.now(timezone.utc).isoformat()))
        raise
    _save(out / "complete.json", dict(exact=8, at=datetime.now(timezone.utc).isoformat()))
    print("8/8 controlled vectors matched. Local instrumentation only.")


if __name__ == "__main__":
    main()
