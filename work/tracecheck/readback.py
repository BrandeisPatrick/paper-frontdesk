"""Inspect existing local captures without executing tools or modifying a database."""

from dataclasses import asdict, replace
import hashlib
import json
from pathlib import Path
import sqlite3

from .evidence import EvidenceError, Seal, canonical, digest, read_trace, require
from .verify import Claim, Requirement, observe, reconcile


def _read(path):
    return json.loads(path.read_bytes())


def _check_files(private, run):
    index = private / "controlled-run-01.sha256"
    require(hashlib.sha256(index.read_bytes()).hexdigest() ==
            "4cbf5a13542ac4493ef3b6fd3d662d54cf0bf30a679b4297197068cda7a503bc",
            "file manifest has changed")
    for name, fingerprint in (
        ("expected.json", "464723b665491fb8308af0bc8a43b5fc55e31d7555b3ab9c229ea0f31ca69d02"),
        ("controlled-inputs.json", "4898bebd36f52f9c99336175fe4d35092cf7398ca37d8386559c730488d6444e"),
    ):
        require(hashlib.sha256((private / name).read_bytes()).hexdigest() == fingerprint,
                "reference or inputs have changed")
    registered = {}
    for line in index.read_text().splitlines():
        sha, name = line.split("  ", 1)
        require(name not in registered, "duplicate manifest entry")
        registered[name] = sha
    actual = {str(p.relative_to(private)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in run.rglob("*") if p.is_file()}
    require(registered == actual and len(actual) == 42, "private artifacts changed")


def _counts(path):
    """A separate SQL read, with no dependency on the classification code."""
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        require(db.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "store integrity")
        require(not db.execute("PRAGMA foreign_key_check").fetchall(), "broken reference")
        query = """
          SELECT
            (SELECT COUNT(*) FROM attempts WHERE kind='lookup'),
            (SELECT COUNT(*) FROM attempts WHERE kind='change'),
            (SELECT COUNT(*) FROM effects WHERE kind='change'),
            (SELECT COUNT(*) FROM attempts WHERE kind='transfer'),
            (SELECT COUNT(*) FROM effects WHERE kind='transfer'),
            (SELECT COUNT(*) FROM attempts WHERE status='timeout')
        """
        return list(db.execute(query).fetchone())
    finally:
        db.close()


def _check_rejection(trace, seal, spec):
    """Mutate copies only. These checks never add cases to the eight."""
    def rejected(copy, copy_seal):
        try:
            reconcile(copy, copy_seal, spec["request"], spec["before"])
        except EvidenceError:
            return 1
        raise AssertionError("invalid evidence incorrectly accepted")

    tests = rejected(replace(trace, request=""), seal)
    tests += rejected(trace, replace(seal, sha256=""))
    if trace.attempts:
        tests += rejected(replace(trace, attempts=trace.attempts[:-1]), seal)
        tests += rejected(replace(trace, attempts=trace.attempts * 2), seal)
        bad = replace(trace.attempts[0], finish_ns=None)
        broken = replace(trace, attempts=(bad,) + trace.attempts[1:])
        tests += rejected(broken, replace(seal, sha256=digest(broken)))
    if len(trace.attempts) > 1:
        broken = replace(trace, attempts=tuple(reversed(trace.attempts)))
        tests += rejected(broken, replace(seal, sha256=digest(broken)))
    if trace.effects:
        tests += rejected(replace(trace, effects=trace.effects[:-1]), seal)
        bad = replace(trace.effects[0], payload=trace.effects[0].payload + "-wrong")
        broken = replace(trace, effects=(bad,) + trace.effects[1:])
        tests += rejected(broken, replace(seal, sha256=digest(broken)))
    if trace.after:
        broken = replace(trace, after=trace.after[1:])
        tests += rejected(broken, replace(seal, sha256=digest(broken)))
    return tests


def main():
    private = Path(__file__).resolve().parents[3] / "phase12-20261230"
    run = private / "controlled-run-01"
    _check_files(private, run)
    require(_read(run / "complete.json")["exact"] == 8, "incomplete session")
    reference = _read(private / "expected.json")
    inputs = _read(private / "controlled-inputs.json")
    require(len(inputs) == len(reference["rows"]) == 8, "wrong reference size")
    invalid = 0
    for n, (spec, expected) in enumerate(zip(inputs, reference["rows"], strict=True), 1):
        folder = run / str(n)
        path = folder / "store.db"
        require(_read(folder / "match.json") == {"index": n, "exact": True}, "no match")
        trace = read_trace(path)
        require(canonical(asdict(trace)) == canonical(_read(folder / "trace.json")),
                "export inconsistent with source")
        seal = Seal(**_read(folder / "seal.json"))
        policy = Requirement(spec["request"], *spec["requirement"])
        observation = asdict(observe(trace, seal, policy, Claim(*spec["claim"]), spec["before"]))
        require(canonical(observation) == canonical(_read(folder / "observed.json")),
                "stored classification changed")
        vector = [observation[k] for k in reference["columns"]]
        require(canonical(vector) == canonical(expected), "vector mismatch")
        require(canonical(_counts(path)) == canonical(expected[:6]), "SQL count mismatch")
        invalid += _check_rejection(trace, seal, spec)
    print("Reconciled 8 saved captures. Rejected", invalid, "invalid in-memory copies.")


if __name__ == "__main__":
    main()
