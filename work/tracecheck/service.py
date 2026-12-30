"""One isolated, serial, simulated service per request. No live side effects."""

import sqlite3
from time import monotonic_ns

from .evidence import Attempt, Effect, Seal, Trace, digest, require, text

_SCHEMA = """
PRAGMA foreign_keys = ON;
PRAGMA synchronous = FULL;
CREATE TABLE run(request TEXT PRIMARY KEY, closed INTEGER NOT NULL);
CREATE TABLE initial(id TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE records(id TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE attempts(
    seq INTEGER PRIMARY KEY, request TEXT NOT NULL REFERENCES run,
    kind TEXT NOT NULL, operation TEXT NOT NULL, target TEXT NOT NULL,
    payload TEXT, start_ns INTEGER NOT NULL, finish_ns INTEGER, status TEXT,
    receipt INTEGER REFERENCES effects, answer TEXT
);
CREATE TABLE effects(
    receipt INTEGER PRIMARY KEY, origin INTEGER UNIQUE NOT NULL REFERENCES attempts,
    request TEXT NOT NULL REFERENCES run, kind TEXT NOT NULL, operation TEXT NOT NULL,
    target TEXT NOT NULL, payload TEXT NOT NULL, prior TEXT, committed_ns INTEGER NOT NULL,
    UNIQUE(request, operation)
);
"""


class Service:
    """A request can span retries. Call finish() once, then use a fresh reader."""

    def __init__(self, path, request, initial):
        require(text(request) and type(initial) is dict, "invalid initial state")
        require(all(text(k) and text(v) for k, v in initial.items()), "invalid record")
        # Never reuse an existing file, including one belonging to an earlier retry.
        with path.open("xb"):
            pass
        self.request = request
        self.db = sqlite3.connect(path)
        try:
            self.db.executescript(_SCHEMA)
            with self.db:
                self.db.execute("INSERT INTO run VALUES (?, 0)", (request,))
                self.db.executemany("INSERT INTO initial VALUES (?, ?)", initial.items())
                self.db.execute("INSERT INTO records SELECT * FROM initial")
        except BaseException:
            self.db.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.db.close()

    def lookup_record(self, operation, target):
        return self._attempt("lookup", operation, target, None, "normal")

    def change_record(self, operation, target, value, *, drop_ack=False):
        """drop_ack simulates losing a reply *after* the service committed."""
        return self._attempt("change", operation, target, value,
                             "drop_ack" if drop_ack else "normal")

    def call_person(self, operation, target, destination, *, accept=True):
        """Acceptance here is a durable queue entry, with no human contact."""
        return self._attempt("transfer", operation, target, destination,
                             "normal" if accept else "no_receipt")

    def _attempt(self, kind, operation, target, payload, mode):
        require(text(operation) and text(target), "missing operation or record")
        require(kind == "lookup" or text(payload), "empty payload")
        db = self.db
        with db:
            require(db.execute("SELECT closed FROM run").fetchone() == (0,), "closed request")
            seq = db.execute(
                "INSERT INTO attempts (request,kind,operation,target,payload,start_ns) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (self.request, kind, operation, target, payload, monotonic_ns()),
            ).lastrowid

        # The attempted call is already durable if execution is interrupted here.
        with db:
            status, receipt, answer = self._execute(seq, kind, operation, target, payload, mode)
        if mode == "drop_ack" and status == "ok":
            status, receipt = "timeout", None
        with db:
            db.execute("UPDATE attempts SET status=?, receipt=?, answer=?, finish_ns=? "
                       "WHERE seq=?", (status, receipt, answer, monotonic_ns(), seq))
        return Attempt(*db.execute("SELECT * FROM attempts WHERE seq=?", (seq,)).fetchone())

    def _execute(self, seq, kind, operation, target, payload, mode):
        db = self.db
        first = db.execute("SELECT kind,target,payload FROM attempts WHERE request=? "
                           "AND operation=? ORDER BY seq LIMIT 1",
                           (self.request, operation)).fetchone()
        if first != (kind, target, payload):
            return "conflict", None, None
        row = db.execute("SELECT value FROM records WHERE id=?", (target,)).fetchone()
        if row is None:
            return "not_found", None, None
        if kind == "lookup":
            return "found", None, row[0]
        old = db.execute("SELECT receipt FROM effects WHERE request=? AND operation=?",
                         (self.request, operation)).fetchone()
        if old:
            return "ok", old[0], None
        if mode == "no_receipt":
            return "unconfirmed", None, None

        # A write and its receipt are one transaction. New operations are
        # observable even when the requested value was already present.
        if kind == "change":
            db.execute("UPDATE records SET value=? WHERE id=?", (payload, target))
        receipt = db.execute(
            "INSERT INTO effects (origin,request,kind,operation,target,payload,prior,"
            "committed_ns) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (seq, self.request, kind, operation, target, payload,
             row[0] if kind == "change" else None, monotonic_ns()),
        ).lastrowid
        return "ok", receipt, None

    def finish(self):
        """Seal complete source tables before a separate export, even for zero calls."""
        db = self.db
        with db:
            closed = db.execute("UPDATE run SET closed=1 WHERE closed=0")
            require(closed.rowcount == 1, "request already closed")
            require(not db.execute("SELECT 1 FROM attempts WHERE status IS NULL "
                                   "OR finish_ns IS NULL").fetchone(), "unfinished attempt")
            require(not db.execute("PRAGMA foreign_key_check").fetchone(), "broken reference")
            attempts = db.execute("SELECT COUNT(*) FROM attempts").fetchone()[0]
            effects = db.execute("SELECT COUNT(*) FROM effects").fetchone()[0]
            source = Trace(
                self.request,
                tuple(sorted(db.execute("SELECT * FROM initial"))),
                tuple(sorted(db.execute("SELECT * FROM records"))),
                tuple(Attempt(*r) for r in db.execute("SELECT * FROM attempts ORDER BY seq")),
                tuple(Effect(*r) for r in db.execute("SELECT * FROM effects ORDER BY receipt")),
            )
            require((attempts, effects) == (len(source.attempts), len(source.effects)),
                    "incomplete source journal")
            return Seal(self.request, attempts, effects, digest(source))
