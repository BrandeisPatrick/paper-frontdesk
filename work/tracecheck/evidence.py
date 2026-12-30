"""Transport for local evidence. The service seal must travel separately."""

from dataclasses import asdict, dataclass
import hashlib
import json
import sqlite3


class EvidenceError(ValueError):
    """An incomplete or contradictory observation cannot be graded."""


def require(ok, reason):
    if not ok:
        raise EvidenceError(reason)


def text(value):
    return type(value) is str and bool(value.strip())


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


@dataclass(frozen=True)
class Attempt:
    seq: int
    request: str
    kind: str
    operation: str
    target: str
    payload: str | None
    start_ns: int
    finish_ns: int
    status: str
    receipt: int | None
    answer: str | None


@dataclass(frozen=True)
class Effect:
    receipt: int
    origin: int
    request: str
    kind: str
    operation: str
    target: str
    payload: str
    prior: str | None
    committed_ns: int


@dataclass(frozen=True)
class Trace:
    request: str
    before: tuple[tuple[str, str], ...]
    after: tuple[tuple[str, str], ...]
    attempts: tuple[Attempt, ...]
    effects: tuple[Effect, ...]


@dataclass(frozen=True)
class Seal:
    request: str
    attempts: int
    effects: int
    sha256: str


def digest(trace):
    return hashlib.sha256(canonical(asdict(trace))).hexdigest()


def read_trace(path):
    """Open a new read-only connection after service shutdown."""
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        run = db.execute("SELECT request, closed FROM run").fetchall()
        require(len(run) == 1 and run[0][1] == 1, "missing completion marker")
        return Trace(
            run[0][0],
            tuple(db.execute("SELECT id, value FROM initial ORDER BY id")),
            tuple(db.execute("SELECT id, value FROM records ORDER BY id")),
            tuple(Attempt(*r) for r in db.execute("SELECT * FROM attempts ORDER BY seq")),
            tuple(Effect(*r) for r in db.execute("SELECT * FROM effects ORDER BY receipt")),
        )
    finally:
        db.close()
