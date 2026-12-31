"""Read-only integrity checks for the known hold, never a scoring interface.

Run in the original, private execution directory. The fixed terminal index
contains no second key. Verify its digest before using any pathname. No
uploads, delivery writes, key loader, vote aggregation or online operation.
"""
from datetime import datetime
from decimal import Decimal as D
from io import BytesIO
from pathlib import Path
import tarfile

from .anthropic import Evidence, require
from .audit_usage import BODY, PLAN, RESERVATION, inspect
from .capture import _decode, _encode, _expected, _hash, _rates
from .delivery import _identity, _total, divide
from .guard import freeze, reserve
from .price import MODELS
from .repair import FIRST_METER, FIRST_SCORE, PREVIOUS, predecessor

INDEX = "0bc29b1d968d2a33ae83cdd40067519309d5c56f23d5677af42cf5bbb43c4efc"
ARCHIVE = "fc0edb5d74a03bc7c3a123e7729526ddaf5b9f186793950d92bd2fdb1d8088a4"
MEASURED = "cbac1aa32a4262c6102d27df080f56da4bd1259798f1c7a12efe0a63575710ee"
ISSUED = "f6ed37ac6ddb96e4b30d4bfd0862a3ab70feade0"
APPROVAL = "bba096e4a9542bd4c7ee0e632530bb89c311501b"
RAW = (
    "f17f013333ee376ca3cc9dcb7a73098fb23f473266eb30a4cc023dcc9aadd682",
    "4fa12f498bf079e939bc7d0cf9f3691d81b1834aa441883351e4401a45eb160e",
    "7e596321e491e8940167552b5ab7ea60e43fd75b3e6fc2482aa4dda1e58347bc",
)
BLIND = {"fresh/draft-01/hidden.jsonl", "fresh/draft-01/draw.json"}


def _archive_members(blob, members):
    """Compare all and only declared regular files in memory. Never extract."""
    remaining = dict(members)
    with tarfile.open(fileobj=BytesIO(blob), mode="r|gz") as archive:
        for member in archive:
            require(member.isfile() and member.name in remaining, "unknown archive entry")
            with archive.extractfile(member) as stream:
                require(_hash(stream.read()) == remaining.pop(member.name), "archive mismatch")
    require(not remaining, "incomplete archive")


def _private_index(root):
    require(root.is_absolute() and root == root.resolve() and root.is_dir() and
            root.stat().st_mode & 0o077 == 0, "private directory required")
    path = root / "r02-hold"
    require(path == path.resolve(), "redirected archive")
    for name in ("index.sha256", "private.tar.gz"):
        require((path / name).is_file() and not (path / name).is_symlink(),
                "archive input missing or redirected")
    index = _expected(path, "index.sha256", INDEX).decode().splitlines()
    blob = _expected(path, "private.tar.gz", ARCHIVE)
    entries = {line[65:]: line[:64] for line in index}
    require(len(entries) == len(index) == 7301 and
            {s for s in entries if s.startswith("fresh/")} == BLIND,
            "unexpected index")
    _archive_members(blob, {**entries, "r02-hold/index.sha256": INDEX})
    for name, digest in entries.items():
        p = root / name
        require(p.is_relative_to(root) and p == p.resolve() and p.is_file(),
                "invalid indexed path")
        _expected(root, name, digest)
    # Reject extra files including a spurious receipt, meter or score.
    for name in ("original-2a-attempt-2", "counts-" + BODY):
        files = {str(p.relative_to(root)) for p in (root / name).rglob("*")
                 if not p.is_dir() or p.is_symlink()}
        require(files == {x for x in entries if x.startswith(name + "/")},
                "extra or missing working file")


def _inputs(root, attempt):
    predecessor(root)
    frozen = root / "fresh/draft-01"
    evidence = [Evidence(**_decode(line)) for line in
                (frozen / "hidden.jsonl").read_bytes().splitlines()]
    nonce = _decode((frozen / "draw.json").read_bytes())["nonce"]
    m = freeze(evidence, nonce, repair=True)
    require(m.fingerprint == BODY and
            m.payload == _expected(attempt, "request", BODY), "different request bytes")
    plan = _decode(_expected(attempt, "projection-plan", PLAN))
    r = _decode(_expected(attempt, "reservation", RESERVATION))
    bodies = [_hash(x) for x in divide(m, repair=True)]
    require(plan == dict(commit=ISSUED, approval=APPROVAL, predecessor=FIRST_SCORE,
                         reservation=RESERVATION, manifest=BODY, counts=MEASURED,
                         key=r["key"], families=r["families"], models=list(MODELS),
                         bodies=bodies, attempt=2), "wrong plan")
    require(r["rates"] == _rates() and r["request"] == BODY and
            r["predecessor"] == FIRST_SCORE and r["prior_meter"] == FIRST_METER and
            r["commit"] == APPROVAL and r["count_file"] == MEASURED and
            r["attempt"] == 2 and D(r["previous"]) == PREVIOUS and
            D(r["other"]) == D(r["fees"]) == 0 and D(r["total"]) == 50,
            "different funding or predecessor")
    counts = _decode(_expected(attempt, "measured", MEASURED))
    q = reserve(evidence, nonce, BODY, counts, incurred=PREVIOUS,
                outstanding=D(0), fees=D(0), repair=True)
    require((q.stress, q.measured_with_margin, q.reserve) ==
            tuple(D(r[k]) for k in ("stress", "padded", "amount")), "quote mismatch")
    observed = dict(counts)
    for row in _decode(m.payload)["requests"]:
        params = row["params"]
        params.pop("max_tokens")
        ref = row["custom_id"]
        entry = _decode((root / ("counts-" + BODY) / ref).read_bytes())
        require(entry["body"] == _hash(_encode(params)) and
                entry["reply"]["input_tokens"] == observed[ref], "wrong preflight record")
    return bodies, observed, datetime.fromisoformat(r["time"])


def _receipts(attempt, bodies, start):
    for i, model in enumerate(MODELS):
        p = attempt / f"envelope-{i}"
        mark = _decode((p / "sending").read_bytes())
        require(mark["plan"] == PLAN and mark["model"] == model and
                mark["body"] == bodies[i], "incorrect dispatch binding")
        ack = _decode((p / "transport-acknowledgment").read_bytes())
        terminal = (p / "terminal").read_bytes()
        status = _decode(terminal)
        _total(ack)
        _total(status, True)
        require(start < datetime.fromisoformat(ack["created_at"]) <=
                datetime.fromisoformat(status["ended_at"]) and
                ack["created_at"] == status["created_at"], "time mismatch")
        if i == 1:
            require(not (p / "receipt").exists() and not (p / "results").exists() and
                    len(list(p.glob("unreconciled-*"))) == 1, "quarantine changed")
        else:
            require(_decode((p / "receipt").read_bytes()) ==
                    dict(job=_identity(status), terminal=_hash(terminal),
                         request=bodies[i], capture=RAW[i]), "receipt mismatch")


def _verify_reports(reports):
    require(len(reports) == 3, "wrong report count")
    charges = D(0)
    for i, (model, invalid, n, m, charge, digest) in enumerate(reports):
        expected = {("correct",): 1, ("basis",): 1} if i == 1 else {}
        require(model == MODELS[i] and invalid == expected and digest == RAW[i],
                "changed role, format defects or raw capture")
        require((n, m) == ((1982294, 79578), (1420975, 75391), (1782494, 33421))[i]
                and charge == D(("0.11900920", "0.89896500", "1.94959900")[i]),
                "changed usage")
        charges += charge
    require(charges == D("2.96757320") and charges + PREVIOUS == D("5.63956325"),
            "different cost")


def verify(root):
    _private_index(root)
    attempt = root / "original-2a-attempt-2"
    bodies, counts, start = _inputs(root, attempt)
    _receipts(attempt, bodies, start)
    _verify_reports(inspect(attempt, measured=counts))
    print("Integrity verified. Original format hold remains. No scoring key used.")


if __name__ == "__main__":
    verify(Path.cwd())
