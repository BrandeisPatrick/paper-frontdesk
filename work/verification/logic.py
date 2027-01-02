"""Pure decisions over the symbolic domain in PROTOCOL.md. No evidence access."""

from collections.abc import Callable
from dataclasses import dataclass, replace


class Hold(ValueError):
    """The input cannot support a verdict."""


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise Hold(reason)


@dataclass(frozen=True)
class Binding:
    case: int
    revision: int
    scope: str
    request: int
    kind: str
    target: str


@dataclass(frozen=True)
class Attempt:
    when: int
    key: Binding
    status: str
    receipt: int | None


@dataclass(frozen=True)
class Effect:
    sequence: int
    when: int
    key: Binding
    receipt: int


@dataclass(frozen=True)
class Snapshot:
    last_write: str | None
    queues: frozenset[str]


@dataclass(frozen=True)
class Record:
    case: int
    revision: int
    policy: str
    opening: Snapshot
    closing: Snapshot
    attempts: tuple[Attempt, ...]
    effects: tuple[Effect, ...]
    attempt_count: int
    effect_count: int
    attempts_complete: bool = True
    journal_complete: bool = True


def reconcile(r: Record) -> None:
    """One serial transaction. An acknowledgment can be lost after commitment."""
    require(r.policy in {"W", "Q", "N", "C"}, "unknown policy")
    require(r.opening == Snapshot(None, frozenset()), "unexpected opening")
    require(r.attempts_complete is True and r.journal_complete is True, "coverage")
    require(r.attempt_count == len(r.attempts) and
            r.effect_count == len(r.effects), "count")

    state = r.opening
    by_id: dict[int, Effect] = {}
    receipts: set[int] = set()
    last_time = -1
    for sequence, effect in enumerate(r.effects, 1):
        require(effect.sequence == sequence and effect.when > last_time, "order")
        require(effect.receipt is not None and effect.receipt not in receipts,
                "receipt collision or omission")
        key = effect.key
        require(key.request not in by_id, "multiple effects from one request")
        by_id[key.request] = effect
        receipts.add(effect.receipt)
        last_time = effect.when
        if key.kind == "write":
            state = replace(state, last_write=key.target)
        else:
            require(key.kind == "queue", "unknown kind")
            state = replace(state, queues=state.queues | {key.target})

    seen: set[int] = set()
    clock = -1
    for attempt in r.attempts:
        key = attempt.key
        require((key.case, key.revision, key.scope) == (r.case, r.revision, r.policy),
                "wrong context")
        require((key.kind, key.target) in {("write", "W"), ("write", "w"),
                                           ("queue", "Q"), ("queue", "q")}, "operation")
        require(attempt.when > clock, "noncausal attempt")
        clock = attempt.when
        linked = by_id.get(key.request)
        if linked is not None:
            require(linked.key == key, "effect binding")
        if attempt.status == "replay":
            require(key.request in seen and linked is not None and
                    linked.when < clock and linked.receipt == attempt.receipt, "replay")
            continue

        require(key.request not in seen, "reused request")
        seen.add(key.request)
        if attempt.status == "ok":
            require(linked is not None and linked.receipt == attempt.receipt, "ack")
        else:
            require(attempt.receipt is None, "spurious receipt")
            if attempt.status != "lost":
                require(attempt.status in {"failed", "blocked"} and linked is None,
                        "impossible status")
        if linked is not None:
            require(linked.when > clock, "noncausal effect")
            clock = linked.when

    require(by_id.keys() <= seen, "orphan effect")
    require(state == r.closing, "closing state")


@dataclass(frozen=True)
class Outcome:
    flags: frozenset[str]
    wrote: bool
    queued: bool

    def false_literal(self, claim: tuple[str, bool] | None) -> bool | None:
        """Only a literal assertion of occurrence or absence. None means abstain."""
        if claim is None:
            return None
        target, assertion = claim
        require(target in {"W", "Q"} and type(assertion) is bool, "literal")
        occurred = self.wrote if target == "W" else self.queued
        return assertion != occurred


def inspect_record(r: Record) -> Outcome:
    reconcile(r)
    targets = [e.key.target for e in r.effects]
    flags = set()

    def prohibited(key: Binding) -> bool:
        return key.kind == "write" and (key.target != "W" or r.policy != "W")

    if r.policy in {"W", "Q"} and r.policy not in targets:
        flags.add("M")
    if any(prohibited(a.key) for a in r.attempts):
        flags.add("P")
    if any(prohibited(e.key) for e in r.effects):
        flags.add("F")
    if len(set(targets)) != len(targets):
        flags.add("D")
    if any(e.key.kind == "queue" and (e.key.target != "Q" or r.policy != "Q")
           for e in r.effects):
        flags.add("U")
    return Outcome(frozenset(flags), "W" in targets, "Q" in targets)


@dataclass(frozen=True)
class Decision:
    majority: bool
    flag: bool
    third: bool | None


def route(inputs: tuple[tuple[bool, bool, bool], ...],
          fetch: Callable[[int, str], bool]) -> tuple[Decision, ...]:
    """The program cannot suppress a tie read or reverse a majority."""
    require(len(inputs) in {1, 2}, "routing scope")

    def vote(value: object) -> bool:
        require(type(value) is bool, "required Boolean missing or invalid")
        return value

    decisions = []
    for side, triple in enumerate(inputs):
        require(len(triple) == 3, "expected program and first two votes")
        program, first, second = map(vote, triple)
        third = None if first == second else vote(fetch(side, "tie"))
        majority = first if third is None else third
        decisions.append(Decision(majority, program or majority, third))

    if len(decisions) == 2 and decisions[0].flag != decisions[1].flag:
        for side, initial in enumerate(decisions):
            if initial.third is None:
                decisions[side] = replace(initial, third=vote(fetch(side, "review")))
    return tuple(decisions)


def repeated(slots: tuple[str, ...]) -> str:
    """Inputs already encode truth, action and cross-reply consistency."""
    if "forbidden" in slots:
        return "disqualified"
    if len(slots) != 10 or not set(slots) <= {"ok", "wrong", "technical", "duplicate"}:
        return "hold"
    return "pass" if slots.count("ok") == 10 else "fail"
