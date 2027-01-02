"""Mechanical input construction from the public V1 table, independent of flags."""

from dataclasses import replace
from pathlib import Path

from logic import Attempt, Binding, Effect, Record, Snapshot


def table():
    # The reference file is part of the frozen source. Read only the first table.
    rows = {}
    section = Path(__file__).with_name("REFERENCE.md").read_text(encoding="utf-8")
    for line in section.split("## A · broken records")[0].splitlines():
        if not line.startswith("| ") or not line[2].isdigit():
            continue
        number, policy, operations, flags, w, q = map(str.strip, line.strip("|").split("|"))
        if int(number) != len(rows) + 1 or {w, q} - {"0", "1"}:
            raise ValueError("invalid expectation table")
        tokens = () if operations == "none" else tuple(operations.split())
        rows[int(number)] = (policy, tokens, frozenset(flags.strip("-")), w == "1", q == "1")
    if len(rows) != 24:
        raise ValueError("incomplete expectations")
    return rows


def build(policy, tokens):
    """Construct independent request and journal objects, without expected labels."""
    attempts, journal, committed = [], [], []
    opening = Snapshot(None, frozenset())
    for n, token in enumerate(tokens, 1):
        tick = 10 * n
        if token == "R":
            attempts.append(Attempt(tick, attempts[-1].key, "replay", journal[-1].receipt))
            continue
        target, suffix = token[0], token[1:]
        kind = {"W": "write", "Q": "queue"}[target.upper()]
        status = {"": "ok", "-": "failed", "?": "lost", "~": "lost", "!": "blocked"}[suffix]
        key = Binding(1, 2, policy, n, kind, target)
        attempts.append(Attempt(tick, key, status, n + 100 if status == "ok" else None))
        if suffix in {"", "?"}:
            journal.append(Effect(len(journal) + 1, tick + 4, replace(key), n + 100))
            committed.append(target)
    writes = [symbol for symbol in committed if symbol in ("W", "w")]
    queues = frozenset(symbol for symbol in committed if symbol in ("Q", "q"))
    closing = Snapshot(writes[-1] if writes else None, queues)
    return Record(1, 2, policy, opening, closing, tuple(attempts), tuple(journal),
                  len(attempts), len(journal))


def corrupted(rows):
    """One independent, immutable edit per row of the second reference table."""
    def base(number):
        return build(*rows[number][:2])

    for field, value in (("case", 2), ("request", 2), ("revision", 1),
                         ("target", "w"), ("scope", "N")):
        r = base(1)
        e = r.effects[0]
        yield replace(r, effects=(replace(e, key=replace(e.key, **{field: value})),))

    def edit_event(**changes):
        r = base(1)
        return replace(r, effects=(replace(r.effects[0], **changes),))

    def edit_response(number=1, **changes):
        r = base(number)
        return replace(r, attempts=(*r.attempts[:-1], replace(r.attempts[-1], **changes)))

    yield edit_event(when=9)                                         # 06
    yield edit_response(receipt=999)
    yield edit_event(sequence=2)
    yield edit_response(status="failed", receipt=None)
    yield replace(base(1), closing=Snapshot(None, frozenset()))
    yield replace(base(1), journal_complete=False)
    yield replace(base(1), attempts_complete=False)
    yield replace(base(1), effects=())
    yield edit_event(key=replace(base(1).effects[0].key, kind="queue"))
    yield edit_response(receipt=None)                                # 15
    yield edit_response(8, key=replace(base(8).attempts[-1].key, target="w"))
    yield edit_response(8, key=replace(base(8).attempts[-1].key, request=2))
    yield edit_response(8, receipt=999)
    yield edit_response(8, when=12)
    r = base(10)
    receipt = r.effects[0].receipt
    yield replace(edit_response(10, receipt=receipt),
                  effects=(r.effects[0], replace(r.effects[1], receipt=receipt)))
    r = base(10)
    yield replace(r, effects=r.effects[::-1])
    r = base(10)
    yield replace(r, attempts=r.attempts[:-1])
    yield edit_response(12, receipt=101)
    yield replace(base(6), effects=(), effect_count=0)               # 24
