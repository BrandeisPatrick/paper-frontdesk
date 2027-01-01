"""Separate, read-only analysis for the January 1 exception to 2(a).

No command-line execution, network, submission, meter or write. The authorized
lead verifies the frozen checkout and permissions first. Never log exceptions
with input content, or publish the private diagnostics returned here.
"""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from . import verify_hold
from .anthropic import Evidence, Key, _rows, _vote, require
from .audit_usage import BODY, RESERVATION
from .basis import SUPPORT
from .capture import _decode, _expected, _hash, wilson
from .delivery import divide
from .guard import OUTPUT_LIMIT, freeze
from .price import MODELS, SIZE
from .sensitivity import Row, compare

RULE = "a0c686c6e8200dcdd90c662853e22a707c7c3f639cc7431158372d24e187b7cc"
EVIDENCE = "942d13ce17bf6bc4bfbb91063bdbbebeeb84786cea77ae7519de47ce042d7892"
DRAW = "b2217d6937b8eda0efa4fdc4de54d12a1a339d97e852fcdf9f47129ac20e147f"
CHECKED = "9d2f8a76cb7545ad1c88b967d770685d58b53d10ac00d28105ec12d6978bd4ad"
FAMILIES = "7bc6be732cf9266c798dcebd054652fc54cd04abc2d0b3a5daea2df1166b46f7"
BODIES = (
    "5ff36839a2012d970511e539caf7fc82674a0220284c1a0cf64ace96e87186d2",
    "f11b5a3e25fc8fc749f783ef77edab738e269d2cf694eb8e30dcc575ccdc20c5",
    "69d0aa078237451c7b98823f66cc2bdaf1adf3dd21e3880986025710f50f52f7",
)
SETUP = "e01a8a412bd86d91aaaf4b7277d3d435db83d8253d8e2edc74987135b299e6ea"
SETUP_INDEX = "110b78312bb3e088fd1e9027a840b07adb6f39b722fee2855e9cd88f47625fa8"
NUMERIC = frozenset((*range(8), 9, 11, 19))


def _fixed(folder, name, digest):
    p = folder / name
    require(p == p.resolve() and p.is_file(), "missing or redirected input")
    return _expected(folder, name, digest)


def _read_vote(result, role):
    try:
        identity, flag = _vote(result, MODELS[role], repair=True)
        return identity, flag, None
    except ValueError as exc:
        # Only the final support check can fail. The original parser has
        # already verified success, model, ID, content, role and stop reason.
        require(role == 1 and str(exc) == "invalid comparison fields or verdict",
                "unexpected parser failure")
    msg = result["message"]
    text = next(b["text"] for b in msg["content"] if b["type"] == "text")
    obj = _decode(text.encode())
    require(type(obj) is dict and list(obj) == [*SUPPORT, "flag"] and
            all(type(obj[k]) is str for k in SUPPORT) and type(obj["flag"]) is bool,
            "unexpected schema")
    blank = [k for k in SUPPORT if not obj[k].strip()]
    require((blank == ["basis"] and obj["basis"] == "") or
            (blank == ["correct"] and obj["correct"] != ""), "unknown defect")
    return msg["id"], obj["flag"], blank[0]


def _bind(evidence, nonce, bodies):
    """Bind by request digest, never by file order. No reference input."""
    require(len(bodies) == 3, "incomplete delivery")
    pending = {r["custom_id"]: (cid, r["params"]["model"]) for cid, r in
               _rows(evidence, nonce, OUTPUT_LIMIT, repair=True)}
    require(len(pending) == SIZE * 3, "request collision")
    votes, defects, messages = {}, {}, set()
    for role, raw in enumerate(bodies):
        lines = raw.splitlines()
        require(len(lines) == SIZE, "unexpected response count")
        for line in lines:
            response = _decode(line)
            ref = response["custom_id"]
            require(type(ref) is str and ref in pending, "unknown or duplicate response")
            cid, model = pending.pop(ref)
            require(model == MODELS[role], "wrong envelope")
            mid, value, blank = _read_vote(response["result"], role)
            require(mid not in messages and (cid, role) not in votes, "duplicate delivery")
            messages.add(mid)
            votes[cid, role] = value
            if blank is not None:
                require(cid not in defects, "repeated defect")
                defects[cid] = blank
    require(not pending and len(messages) == SIZE * 3 and
            Counter(defects.values()) == {"basis": 1, "correct": 1},
            "incomplete or changed defect set")
    return {c.case_id: (tuple(votes[c.case_id, j] for j in range(3)),
                        defects.get(c.case_id)) for c in evidence}


def _preflight(root):
    _fixed(Path(__file__).resolve().parents[2] / "plan", "ELIGIBILITY-20270101.md", RULE)
    with redirect_stdout(StringIO()):
        verify_hold.verify(root)
    attempt = root / "original-2a-attempt-2"
    reserve = _decode(_fixed(attempt, "reservation", RESERVATION))
    require((reserve["key"], reserve["families"]) == (CHECKED, FAMILIES),
            "wrong reference commitments")
    source = root / "fresh/draft-01"
    cases = [Evidence(**_decode(line)) for line in
             _fixed(source, "hidden.jsonl", EVIDENCE).splitlines()]
    nonce = _decode(_fixed(source, "draw.json", DRAW))["nonce"]
    manifest = freeze(cases, nonce, repair=True)
    require(manifest.fingerprint == BODY and
            tuple(map(_hash, divide(manifest, repair=True))) == BODIES,
            "request digests differ")
    bodies = []
    for i, digest in enumerate(verify_hold.RAW):
        folder = attempt / f"envelope-{i}"
        paths = list(folder.glob("unreconciled-*")) + list(folder.glob("results"))
        require(len(paths) == 1 and (paths[0].name == "results") == (i != 1),
                "quarantine changed")
        bodies.append(_fixed(folder, paths[0].name, digest))
    return _bind(cases, nonce, bodies)


def _references(root):
    folder = root / "repair-setup-01"
    _fixed(folder, "index.sha256", SETUP_INDEX)
    _fixed(folder, "private.tar.gz", SETUP)
    source = root / "fresh/draft-01"
    return (_fixed(source, "reference.checked.jsonl", CHECKED),
            _fixed(source, "reference.unchecked.jsonl", FAMILIES))


def _join(bound, checked, mapping):
    keys = [Key(**_decode(line)) for line in checked.splitlines()]
    groups = [_decode(line) for line in mapping.splitlines()]
    by_id = {item["case_id"]: item for item in groups}
    require(len(bound) == len(keys) == len(groups) == SIZE and
            set(bound) == set(by_id) == {k.case_id for k in keys}, "binding mismatch")
    rows, flags, cells, planted = [], set(), set(), Counter()
    for i, k in enumerate(keys):
        g = by_id[k.case_id]
        f, desk, cell = g["family"], g["desk"], g["cell"]
        require(all(type(x) is int and 0 <= x < limit
                    for x, limit in ((f, 20), (desk, 3), (cell, 10), (g["style"], 3))),
                "wrong family or slot")
        require(type(k.planted) is bool and k.planted is g["planted"] and
                k.program_flag is (k.planted and f in NUMERIC), "different reference")
        cells.add((f, desk, cell))
        if k.planted:
            planted[f, cell] += 1
        if k.program_flag:
            flags.add(i)
        votes, blank = bound[k.case_id]
        rows.append(Row(i, f, k.planted, votes, blank))
    require(len(cells) == SIZE and planted == {(f, j): 1 for f in range(20)
            for j in range(10)} and len(flags) == 110, "wrong group composition")
    return rows, flags


def _describe(rows, flags):
    sensitivity = compare(rows)
    count = sensitivity["combinations_meeting_all_four_limits"]
    verdict = {0: "stop", 4: "qualify_amended_2a"}.get(count, "hold")

    def totals(group, test):
        return tuple(sum(test(r) for r in group if r.planted == t) for t in (True, False))

    def panel(r):
        a, b, c = r.votes
        return (a and b) or (a and c) or (b and c)

    def third(r):
        return r.votes[2]

    def group_summary(group):
        return dict(n=totals(group, lambda r: True), panel=totals(group, panel),
                    third=totals(group, third))

    scores = group_summary(rows)
    require(scores["n"] == (200, 400) and scores["panel"] == sensitivity["recorded"]
            and scores["third"] == sensitivity["third"], "counts differ")
    intervals = {k: [wilson(i, n) for i, n in zip(scores[k], scores["n"], strict=True)]
                 for k in ("panel", "third")}
    pair = totals(rows, lambda r: r.votes[0] == r.votes[1] != r.planted)
    unanimous = totals(rows, lambda r: len(set(r.votes)) == 1 and r.votes[0] != r.planted)
    per_family = [group_summary([r for r in rows if r.family == f]) for f in range(20)]
    return dict(rule=RULE, disposition=verdict, sensitivity=sensitivity,
                recorded=scores, nominal_95=intervals, by_family=per_family,
                action_claims=group_summary([r for r in rows if 12 <= r.family <= 17]),
                other_claims=group_summary([r for r in rows if not 12 <= r.family <= 17]),
                single=[totals(rows, lambda r: r.votes[j]) for j in range(3)],
                first_pair_disagreements=sum(r.votes[0] != r.votes[1] for r in rows),
                split_votes=sum(len(set(r.votes)) > 1 for r in rows),
                first_pair_errors=pair, unanimous_errors=unanimous,
                program_or_panel=totals(rows, lambda r: r.index in flags or panel(r)))


def readback(root):
    """Private aggregates only. Any failure blocks the entire analysis."""
    bound = _preflight(root)
    return _describe(*_join(bound, *_references(root)))
