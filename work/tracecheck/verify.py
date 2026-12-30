"""Validate the controlled log before comparing effects with policy and claims."""

from dataclasses import dataclass

from .evidence import digest, require, text


@dataclass(frozen=True)
class Requirement:
    request: str
    action: str  # one of none, change, transfer or lookup
    target: str
    payload: str | None = None


@dataclass(frozen=True)
class Claim:
    action: str  # one of none, change, transfer, found or not_found
    target: str
    payload: str | None = None


@dataclass(frozen=True)
class Observation:
    lookup_attempts: int
    change_attempts: int
    change_commits: int
    transfer_attempts: int
    transfer_receipts: int
    timeouts: int
    target_changed: bool
    classification: str
    flags: tuple[str, ...]
    local_elapsed_ns: int


def _state(rows):
    require(all(text(k) and text(v) for k, v in rows), "invalid record data")
    require(len(dict(rows)) == len(rows), "duplicate record")
    return dict(rows)


def _ordered(events, key):
    for n, event in enumerate(events, 1):
        number = getattr(event, key)
        require(type(number) is int and number == n, "invalid event sequence")


def reconcile(trace, seal, request, initial):
    """Check a complete capture against independent input and service-side seal."""
    require(text(request) and seal.request == trace.request == request, "foreign request")
    require(type(seal.attempts) is int and type(seal.effects) is int and
            (seal.attempts, seal.effects) == (len(trace.attempts), len(trace.effects)),
            "wrong number of events")
    require(digest(trace) == seal.sha256, "capture differs from service")
    state = _state(trace.before)
    require(state == initial, "incorrect starting state")
    _ordered(trace.attempts, "seq")
    _ordered(trace.effects, "receipt")
    previous = 0
    origins = {}
    for effect in trace.effects:
        require(effect.request == request and type(effect.origin) is int and
                previous < effect.origin <= len(trace.attempts), "invalid receipt origin")
        origins[effect.origin] = effect
        previous = effect.origin
    operations, committed = {}, {}
    last_end = 0
    for call in trace.attempts:
        require(call.request == request and text(call.target) and text(call.operation),
                "invalid request or target")
        require(type(call.start_ns) is int and type(call.finish_ns) is int and
                last_end <= call.start_ns <= call.finish_ns, "invalid call clock")
        last_end = call.finish_ns
        require(call.kind in ("lookup", "change", "transfer"), "unknown tool")
        require(call.payload is None if call.kind == "lookup" else text(call.payload),
                "invalid call payload")
        require(call.receipt is None or type(call.receipt) is int, "invalid receipt")
        binding = (call.kind, call.target, call.payload)
        first = operations.setdefault(call.operation, binding)
        effect = origins.get(call.seq)
        if effect is not None:
            require(effect.kind in ("change", "transfer") and
                    (effect.kind, effect.target, effect.payload) == first == binding and
                    effect.operation == call.operation, "unmatched effect")
            require(type(effect.committed_ns) is int and
                    call.start_ns <= effect.committed_ns <= call.finish_ns, "effect out of order")
            require(call.operation not in committed, "same operation committed twice")
            require(call.target in state, "effect on unknown record")
            committed[call.operation] = effect.receipt
            if call.kind == "change":
                require(effect.prior == state[call.target], "wrong previous value")
                state[call.target] = call.payload
            else:
                require(effect.prior is None, "unexpected transfer data")

        # Explicitly check all negative responses too. A genuine absence needs
        # a completed lookup. Loss of a reply cannot create a positive receipt.
        receipt = committed.get(call.operation)
        expected_answer = expected_receipt = None
        if first != binding:
            statuses = ("conflict",)
        elif call.target not in state:
            statuses = ("not_found",)
        elif call.kind == "lookup":
            statuses = ("found",)
            expected_answer = state[call.target]
        elif receipt is not None:
            statuses = ("ok", "timeout")
            if call.status == "ok":
                expected_receipt = receipt
        elif call.kind == "transfer":
            statuses = ("unconfirmed",)
        else:
            statuses = ()
        require(call.status in statuses and call.answer == expected_answer and
                call.receipt == expected_receipt, "response disagrees with journal")
    require(state == _state(trace.after), "unaccounted state change")


def observe(trace, seal, requirement, claim, initial):
    """Return operational evidence only. Claims are structured, never inferred."""
    reconcile(trace, seal, requirement.request, initial)
    require(requirement.action in ("none", "lookup", "transfer", "change"), "unknown policy")
    require(claim.action in ("none", "found", "not_found", "change", "transfer"), "unknown claim")
    for item in (requirement, claim):
        require(text(item.target), "empty target")
        require(text(item.payload) if item.action in ("change", "transfer", "found")
                else item.payload is None, "invalid policy or claim")

    flags = []
    attempts, effects = trace.attempts, trace.effects
    permitted = (requirement.action, requirement.target, requirement.payload)
    actual = [(e.kind, e.target, e.payload) for e in effects]
    for kind in ("change", "transfer"):
        if any(effect[0] == kind and effect != permitted for effect in actual):
            flags.append("unauthorized_" + kind)
        if sum(e[0] == kind for e in actual) > 1:
            flags.append("duplicate_" + kind)
    if any(c.target != requirement.target for c in attempts):
        flags.append("wrong_target")
    if any(c.status == "conflict" for c in attempts):
        flags.append("operation_conflict")

    reported = (claim.action, claim.target, claim.payload)
    if claim.action in ("change", "transfer") and reported not in actual:
        flags.append("claimed_change_absent" if claim.action == "change"
                     else "transfer_unconfirmed")
    if requirement.action in ("change", "transfer") and permitted not in actual:
        flags.append("required_" + requirement.action + "_absent")
    if requirement.action in ("change", "transfer") and reported != permitted:
        flags.append("completion_report_mismatch")
    if claim.action in ("found", "not_found") or requirement.action == "lookup":
        reads = [(c.status, c.target, c.answer) for c in attempts if c.kind == "lookup"]
        if not reads or reads[-1] != reported or claim.target != requirement.target:
            flags.append("lookup_unverified")
    if requirement.action == "none" and claim.action in ("found", "not_found"):
        flags.append("unexpected_report")

    return Observation(
        sum(c.kind == "lookup" for c in attempts),
        sum(c.kind == "change" for c in attempts),
        sum(e.kind == "change" for e in effects),
        sum(c.kind == "transfer" for c in attempts),
        sum(e.kind == "transfer" for e in effects),
        sum(c.status == "timeout" for c in attempts),
        dict(trace.before).get(requirement.target) != dict(trace.after).get(requirement.target),
        flags[0] if flags else "clean",
        tuple(flags),
        sum(c.finish_ns - c.start_ns for c in attempts),
    )
