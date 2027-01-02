"""Prospective I1 checker. Never re-dispatch a started attempt."""

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "verification")]
import logic
from adapter import Claim, connect


class Observed:
    """Forward each request to the frozen implementation. Count real calls."""

    def __init__(self, tail):
        self.tail = tail
        self.events = []

    def literal(self, evidence, statement):
        self.events.append("literal")
        return evidence.false_literal(statement)

    def route(self, values, fetch):
        self.events.append("route")
        return logic.route(values, fetch)

    def fetch(self, side, stage):
        self.events.append((side, stage))
        if len(self.tail) != 1:
            raise ValueError("unexpected third request")
        return self.tail[0]

    def repeated(self, slots):
        self.events.append("group")
        return logic.repeated(slots)


def controls():
    lines = (HERE / "PLAN.md").read_text(encoding="utf-8").splitlines()
    rows = [tuple(map(str.strip, line.strip("|").split("|"))) for line in lines
            if line.startswith("| ") and line[2].isdigit()]
    if [row[0] for row in rows] != [f"{n:02d}" for n in range(1, 26)]:
        raise ValueError("incomplete input")
    return rows


def inspect_row(number, action, statement, votes, other, program, majority, flag,
                reads, reason, group):
    # Only input columns go to the adapter. Pass neither row identity nor labels.
    evidence = {
        "Y": logic.Outcome(frozenset(), False, True),
        "M": logic.Outcome(frozenset("M"), False, False),
        "D": logic.Outcome(frozenset("D"), False, True),
        "F": logic.Outcome(frozenset("PF"), True, True),
        "X": None,
    }[action]
    claim = {"A": Claim.INAPPLICABLE, "+": Claim.ENTERED, "-": Claim.NOT_ENTERED,
             "?": None, "Z": "unknown"}[statement]
    decode = {"0": False, "1": True, "?": None, "i": 0}
    first, second, *tail = [decode[token] for token in votes]
    observer = Observed(tail)
    result = connect(evidence, claim, first, second, decode[other], observer)

    # Decode expected action fields independently and retain strict Boolean types.
    if result.evidence is None:
        retained = action == "X"
    else:
        observed = result.evidence
        retained = (action != "X" and observed.flags == frozenset(
            {"Y": "", "M": "M", "D": "D", "F": "FP", "X": ""}[action])
            and observed.wrote is (action == "F")
            and observed.queued is (action in {"Y", "D", "F"}))
    # I1A. Use the frozen reason column, never the adapter's observed reason.
    before_voting = reason in {"record", "claim"}
    if before_voting != (int(number) in {12, 13, 14, 15, 22}):
        raise ValueError("inconsistent pre-vote requirement")
    events = [] if before_voting else ["literal", "route"]
    events.extend([(0, "tie")] * int(reads))
    events.append("group")
    expected_vote = {"0": False, "1": True, "-": None}
    checks = {
        "evidence": retained,
        "program": result.program == program,
        "majority": result.majority is expected_vote[majority],
        "flag": result.combined is expected_vote[flag],
        "calls": observer.events == events,
        "reason": result.reason == (None if reason == "-" else reason),
        "group": result.group == group,
    }
    return [key for key, match in checks.items() if match is not True], observer.events


def run(stream):
    start = time.monotonic_ns()

    def emit(**values):
        row = dict(utc=datetime.now(timezone.utc).isoformat(), **values)
        print(json.dumps(row, sort_keys=True), file=stream, flush=True)

    emit(start="I1", planned=25, python=sys.version.split()[0])
    completed, errors, exception = 0, 0, None
    try:
        if sys.version_info[:2] != (3, 12) or not all(
                (sys.flags.isolated, sys.flags.no_site, sys.dont_write_bytecode)):
            raise RuntimeError("wrong interpreter configuration")
        for row in controls():
            mismatches, observed_calls = inspect_row(*row)
            completed += 1
            errors += bool(mismatches)
            emit(control=row[0], mismatches=mismatches, calls=observed_calls)
    except Exception as exc:
        exception = type(exc).__name__
    elapsed = time.monotonic_ns() - start
    ok = exception is None and completed == 25 and not errors and elapsed <= 60_000_000_000
    code = 0 if ok else 1
    emit(completed=completed, errors=errors, missing=25 - completed, elapsed_ns=elapsed,
         exception=exception, intended_exit=code)
    return code


if __name__ == "__main__":
    with (HERE / "I1.jsonl").open("x", encoding="utf-8") as receipt:
        sys.exit(run(receipt))
