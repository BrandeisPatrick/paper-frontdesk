"""Proposed four-way arithmetic. No files, keys, provider access or authority.

Only for invented test vectors until a versioned eligibility decision, a
separate provenance audit, and review. This module cannot accept a provider
capture. Its caller must establish identity, provenance and the exact nature
of the two defects. It cannot grant a checkpoint pass.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Row:
    index: int
    family: int
    planted: bool
    votes: tuple[bool, bool, bool]
    second_blank: str | None = None


def _require(ok):
    if not ok:
        raise ValueError("inconsistent sensitivity input")


def _validate(rows):
    _require(len(rows) == 600)
    for row in rows:
        _require(type(row) is Row and type(row.index) is int and type(row.family) is int)
        _require(type(row.planted) is bool and type(row.votes) is tuple and
                 len(row.votes) == 3 and all(type(v) is bool for v in row.votes))
        _require(row.second_blank is None or
                 (type(row.second_blank) is str and row.second_blank in ("basis", "correct")))
    _require({r.index for r in rows} == set(range(600)))
    _require(Counter((r.family, r.planted) for r in rows) ==
             {(f, t): 10 if t else 20 for f in range(20) for t in (False, True)})
    _require(Counter(r.second_blank for r in rows) ==
             {None: 598, "basis": 1, "correct": 1})


def _counts(rows, choices):
    found = flags = 0
    for row in rows:
        first, second, third = row.votes
        if first + choices.get(row.second_blank, second) + third >= 2:
            found += row.planted
            flags += not row.planted
    return found, flags


def _limits(pair):
    return pair[0] >= 186 and pair[1] <= 4


def _bounds(rows):
    # The second vote can change a majority exactly when the other two split.
    sure_found = sure_flags = movable_found = movable_flags = 0
    for r in rows:
        a, b, c = r.votes
        if r.second_blank and a != c:
            movable_found += r.planted
            movable_flags += not r.planted
        elif (a and b) or (a and c) or (b and c):
            sure_found += r.planted
            sure_flags += not r.planted
    return ((sure_found, sure_flags + movable_flags),
            (sure_found + movable_found, sure_flags))


def compare(rows):
    """Return aggregate counts and agreement across four hypothetical votes.

    The first element of each pair is detections among 200 errors, the second
    is flags among 400 correct replies. Repeated count pairs stay repeated.
    Never disclose row-level votes or the assignment producing a given count.
    """
    rows = tuple(rows)
    _validate(rows)
    recorded = _counts(rows, {})
    third = tuple(sum(r.votes[2] for r in rows if r.planted == t) for t in (True, False))
    scenarios = sorted(_counts(rows, {"basis": b, "correct": c})
                       for b, c in product((False, True), repeat=2))
    worst, best = _bounds(rows)
    _require(recorded in scenarios and best in scenarios and worst in scenarios)
    _require(all(worst[0] <= f <= best[0] and best[1] <= p <= worst[1]
                 for f, p in scenarios))
    n = sum(_limits(x) and _limits(third) for x in scenarios)
    _require((n == 4) == (_limits(worst) and _limits(third)))
    _require((n == 0) == (not _limits(best) or not _limits(third)))
    return dict(recorded=recorded, third=third, scenarios=scenarios,
                combinations_meeting_all_four_limits=n)
