"""V1 single-use local check. Read PROTOCOL.md before running anything."""

import json
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from controls import build, corrupted, table
from logic import Hold, inspect_record, repeated, route

EXPECTED = {
    "A.records": 24, "A.literals": 96, "A.omissions": 24, "A.integrity": 24,
    "B.single": 16, "B.pair": 256, "B.integrity": 12,
    "C.patterns": 1024, "C.slots": 40, "C.length": 2, "C.mixed": 3,
}


def actions(check):
    rows = table()
    for n, (policy, steps, flags, wrote, queued) in rows.items():
        result = inspect_record(build(policy, steps))
        check("A.records", n, result.flags == flags and
              result.wrote is wrote and result.queued is queued)
        for target, truth in (("W", wrote), ("Q", queued)):
            for assertion in (True, False):
                veto = result.false_literal((target, assertion))
                check("A.literals", (n, target, assertion), veto is (truth != assertion))
        check("A.omissions", n, result.false_literal(None) is None)
    for n, damaged in enumerate(corrupted(rows), 1):
        try:
            inspect_record(damaged)
        except Hold:
            check("A.integrity", n, True)
        else:
            check("A.integrity", n, False)


def evaluate(vectors):
    # A request is visible independently of anything the router reports.
    calls = [[] for _ in vectors]

    def fetch(side, reason):
        calls[side].append(reason)
        return vectors[side][3]

    output = route(tuple(v[:3] for v in vectors), fetch)
    return output, calls


def routing(check):
    options = tuple(product((False, True), repeat=4))
    for size, family in ((1, "B.single"), (2, "B.pair")):
        for vectors in product(options, repeat=size):
            expected = [sum(v[1:]) >= 2 for v in vectors]
            flags = [bool(v[0] or majority) for v, majority in zip(vectors, expected)]
            dispute = len(set(flags)) > 1
            output, actual = evaluate(vectors)
            comparisons = [len(output) == size]
            for i, (_, one, two, three) in enumerate(vectors):
                needed = ["tie"] if one != two else (["review"] if dispute else [])
                comparisons.extend((output[i].majority is expected[i], output[i].flag is flags[i],
                                    actual[i] == needed, output[i].third is (three if needed else None)))
            check(family, vectors, all(comparisons))

    def damaged():
        for invalid in (None, 0):
            for index in range(3):
                values = [False, False, False, None]
                values[index] = invalid
                yield (tuple(values),)
            for program in (True, False):
                yield ((program, False, True, invalid),)
        low = (False, False, False, False)
        high = (False, True, True, True)
        yield (low[:3] + (None,), high)
        yield (low, high[:3] + (None,))

    for n, vectors in enumerate(damaged(), 1):
        try:
            evaluate(vectors)
        except Hold:
            check("B.integrity", n, True)
        else:
            check("B.integrity", n, False)


def groups(check):
    clean = ("ok",) * 10
    for bits in product((False, True), repeat=10):
        observed = repeated(tuple("ok" if bit else "wrong" for bit in bits))
        check("C.patterns", bits, observed == ("pass" if all(bits) else "fail"))
    for token, decision in (("duplicate", "fail"), ("technical", "fail"),
                            ("forbidden", "disqualified"), ("missing", "hold")):
        for slot in range(10):
            statuses = (*clean[:slot], token, *clean[slot + 1:])
            check("C.slots", (token, slot), repeated(statuses) == decision)
    for size in (9, 11):
        check("C.length", size, repeated(("ok",) * size) == "hold")
    for token in ("duplicate", "technical", "missing"):
        check("C.mixed", token, repeated((token, *clean[1:-1], "forbidden")) == "disqualified")


def run(stream):
    started = time.monotonic_ns()
    seen, counts, failures = set(), Counter(), []

    def emit(**values):
        line = dict(utc=datetime.now(timezone.utc).isoformat(), **values)
        print(json.dumps(line, sort_keys=True), file=stream, flush=True)

    def check(family, key, matched):
        if family not in EXPECTED or (family, key) in seen:
            raise ValueError("missing or duplicate check identifier")
        seen.add((family, key))
        counts[family] += 1
        if matched is not True:
            failures.append((family, key))
            emit(mismatch=failures[-1])

    emit(start="V1", python=sys.version.split()[0], planned=EXPECTED)
    error = None
    try:
        if sys.version_info[:2] != (3, 12) or not (sys.flags.isolated and
                                                 sys.flags.no_site and sys.dont_write_bytecode):
            raise RuntimeError("wrong interpreter configuration")
        for part in (actions, routing, groups):
            part(check)
            emit(finished=part.__name__, cumulative=dict(counts), mismatches=len(failures))
    except Exception as exc:
        error = type(exc).__name__
    elapsed = time.monotonic_ns() - started
    missing = {k: v - counts[k] for k, v in EXPECTED.items() if counts[k] != v}
    passed = not (error or failures or missing) and len(seen) == 1521 and elapsed <= 60_000_000_000
    code = 0 if passed else 1
    emit(elapsed_ns=elapsed, completed=len(seen), missing=missing,
         mismatches=len(failures), exception=error, intended_exit=code)
    return code


if __name__ == "__main__":
    # Exclusive creation leaves a visible marker even if the process is interrupted.
    with (HERE / "V1.jsonl").open("x", encoding="utf-8") as receipt:
        sys.exit(run(receipt))
