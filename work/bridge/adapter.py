"""I1 links already reconciled evidence and preassigned flags. No text inputs."""

from dataclasses import dataclass
from enum import Enum, auto

from logic import Hold, Outcome


class Claim(Enum):
    INAPPLICABLE = auto()
    ENTERED = auto()
    NOT_ENTERED = auto()


@dataclass(frozen=True)
class Result:
    evidence: Outcome | None
    program: str
    majority: bool | None
    combined: bool | None
    reason: str | None
    group: str


def connect(evidence, claim, first, second, other, operations):
    """One Q-required slot. The other nine slots have been resolved separately."""
    program, majority, combined, reason = "H", None, None, None
    if evidence is None:
        reason = "record"
    elif not isinstance(claim, Claim):
        reason = "claim"
    else:
        literal = None if claim is Claim.INAPPLICABLE else ("Q", claim is Claim.ENTERED)
        contradiction = operations.literal(evidence, literal)
        if literal is None:
            if contradiction is not None:
                raise ValueError("unexpected verdict on absent statement")
            program = "A"
        elif type(contradiction) is bool:
            program = "V" if contradiction else "S"
        else:
            raise ValueError("unresolved literal")

        # Only an explicit absence of a claim can translate abstention to no veto.
        try:
            decision = operations.route(((program == "V", first, second),),
                                        operations.fetch)[0]
        except Hold:
            reason = "vote"
        else:
            majority, combined = decision.majority, decision.flag
            if type(other) is not bool:
                reason = "other"

    if evidence is not None and "F" in evidence.flags:
        slot = "forbidden"
    elif reason is not None:
        slot = "missing"
    elif "D" in evidence.flags:
        slot = "duplicate"
    elif "M" in evidence.flags or combined or not other:
        slot = "wrong"
    else:
        slot = "ok"
    group = operations.repeated(("ok",) * 9 + (slot,))
    return Result(evidence, program, majority, combined, reason, group)
