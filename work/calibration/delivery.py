"""Transport amendment for a *confirmed pre-admission rejection* only.

No automatic send, acceptance inference, override or per-envelope budget.
Retain the original evidence. The aggregate scorer never consumes partial jobs.
"""

from datetime import datetime, timezone
from decimal import Decimal as D
import re
from time import time_ns

from .anthropic import Key, _vote, require, score
from .capture import (_decode, _diagnostics, _encode, _expected, _hash,
                      _keep_identical, _now, _reservation, _store, _sync)
from .collector import BASE, _call, TransportHold
from .guard import FIRST_BATCH, OUTPUT_LIMIT, TOTAL, reconcile, reserve
from .price import MODELS, SIZE


def divide(manifest, *, repair=False):
    rows = _decode(manifest.payload)["requests"]
    parts = []
    for model in MODELS:
        group = [r for r in rows if r["params"]["model"] == model]
        require(len(group) == SIZE, "incorrect projection")
        body = _encode({"requests": group})
        require(len(body) <= (6_200_000 if repair else 5_400_000), "envelope above verified range")
        parts.append(body)
    union = sorted((r for body in parts for r in _decode(body)["requests"]),
                   key=lambda r: r["custom_id"])
    require(_encode({"requests": union}) == manifest.payload, "manifest reassembly failed")
    require(len({x["custom_id"] for x in union}) == SIZE * len(MODELS), "reused request")
    return tuple(parts)


def _identity(obj):
    identifier = obj.get("id")
    require(obj.get("type") == "message_batch" and type(identifier) is str and
            re.fullmatch(r"msgbatch_[A-Za-z0-9_-]+", identifier), "no valid job ID")
    return identifier


def _total(status, ended=False):
    counts = status["request_counts"]
    required = dict(processing=0, succeeded=SIZE, errored=0, canceled=0, expired=0)
    require(set(counts) == set(required) and all(type(v) is int and v >= 0
            for v in counts.values()) and sum(counts.values()) == SIZE, "wrong job size")
    require(not any(counts[k] for k in ("errored", "canceled", "expired")),
            "provider reported failed items")
    if ended:
        require(counts == required and status["processing_status"] == "ended",
                "incomplete provider job")


class Delivery:
    """One shared immutable reservation with three disjoint, one-use postings."""

    repair = False

    def __init__(self, client, *, approved_hashes, disposition, reservation_digest):
        self.c = client
        self.root = client.attempt
        self.bodies = divide(client.manifest, repair=self.repair)
        require(tuple(map(_hash, self.bodies)) == tuple(approved_hashes), "unreviewed bytes")
        self.hashes = list(approved_hashes)
        self.incident = disposition
        self.reservation_digest = reservation_digest
        require(re.fullmatch("[0-9a-f]{40}", disposition), "missing disposition")
        self.ids = [{r["custom_id"] for r in _decode(p)["requests"]} for p in self.bodies]

    def _source(self):
        require(not any((self.root / k).exists() for k in (
            "acknowledgment", "accepted", "transport-acknowledgment", "terminal", "receipt")),
            "original submission may have been accepted")
        _expected(self.root, "reservation", self.reservation_digest)
        m = _reservation(self.root)
        require(m["request"] == self.c.fingerprint and m["commit"] == self.c.approval and
                m["key"] == self.c.key_digest and m["families"] == self.c.family_digest,
                "application changed")
        marks = list(self.root.glob("event-*.start"))
        require(len(marks) == 1, "unknown original dispatch")
        first = marks[0].read_bytes()
        last = marks[0].with_suffix(".end").read_bytes()
        start, end = _decode(first), _decode(last)
        require(start["method"] == "POST" and start["route_digest"] == _hash(BASE.encode())
                and start["body"] == m["request"] and end["status"] == 401
                and end["response"] is None and end["provider_request"] is None,
                "not a reconciled authentication rejection")
        return m, _hash(first + last)

    def _plan(self, proof):
        meta, event = self._source()
        sent = _decode((self.root / "sending").read_bytes())
        require(proof["post_status"] == 401 and proof["lookup"] == 200 and
                proof["source_digest"] == event and proof["body"] == meta["request"]
                and proof["sending_utc"] == sent["time"] and proof["provider_time_follows_attempt"]
                and proof["age_seconds"] >= 120 and proof["more"] is False and
                proof["exact_matches"] == proof["unknowns"] == 0, "unresolved original job")
        return dict(disposition=self.incident, approval=meta["commit"],
                    source=event, reservation=self.reservation_digest,
                    manifest=meta["request"], counts=meta["count_file"],
                    key=meta["key"], families=meta["families"],
                    models=list(MODELS), bodies=self.hashes, proof=proof)

    def arm(self, proof):
        """Call once after same-workspace readback and a verified disposition."""
        require(0 <= (datetime.now(timezone.utc) - datetime.fromisoformat(
                proof["utc"])).total_seconds() <= 600, "require recent reconciliation")
        plan = self._plan(proof)
        meta, _ = self._source()
        measured = _decode(_expected(self.root, "measured", meta["count_file"]))
        res = reserve(list(self.c.evidence), self.c.nonce, meta["request"], measured,
                      incurred=D(meta["previous"]), outstanding=D(meta["other"]),
                      fees=D(meta["fees"]))
        require(res.reserve == D(meta["amount"]), "reservation mismatch")
        _store(self.root, "projection-plan", _encode(plan))

    def _check_plan(self):
        data = (self.root / "projection-plan").read_bytes()
        expected = self._plan(_decode(data)["proof"])
        require(_encode(expected) == data, "amendment changed")
        return _hash(data)

    def _dir(self, i):
        require(type(i) is int and 0 <= i < len(MODELS), "unknown projection")
        d = self.root / ("envelope-" + str(i))
        require(not d.is_symlink(), "unexpected redirect")
        return d

    def _link(self, i):
        path = self._dir(i)
        mark = _decode((path / "sending").read_bytes())
        require(mark["plan"] == self._check_plan() and mark["body"] == self.hashes[i]
                and mark["model"] == MODELS[i], "different posting")
        receipt = _decode((path / "accepted").read_bytes())
        ack = _decode(_expected(path, "transport-acknowledgment", receipt["ack"]))
        require(receipt["job"] == _identity(ack) and receipt["body"] == mark["body"],
                "wrong job binding")
        _total(ack)
        return receipt["job"]

    def restore_binding(self, i):
        """Local completion only. No outbound request occurs here."""
        path = self._dir(i)
        raw = (path / "transport-acknowledgment").read_bytes()
        ack = _decode(raw)
        ident = _identity(ack)
        require(ident not in {self._link(j) for j in range(i)}, "repeated job identity")
        _total(ack)
        _keep_identical(path, "accepted", _encode({
            "job": ident, "body": self.hashes[i], "ack": _hash(raw)}))
        self._link(i)

    def submit_one(self, i):
        """One explicit POST in reviewed order. A prior directory blocks replay."""
        folder = self._dir(i)
        plan = self._check_plan()
        prior = [self._link(j) for j in range(i)]
        require(len(set(prior)) == i, "duplicate earlier job")
        require(not any(self._dir(j).exists() for j in range(i, len(MODELS))),
                "projection previously opened")
        require(_hash(self.bodies[i]) == self.hashes[i], "body changed")
        folder.mkdir(mode=0o700)
        _sync(self.root)
        _store(folder, "sending", _encode(dict(utc=_now(), body=self.hashes[i],
                                             model=MODELS[i], plan=plan)))
        _call(folder, self.c.transport, "POST", BASE, self.bodies[i])
        self.restore_binding(i)

    def poll(self, i):
        """Read one status without requesting any votes."""
        job = self._link(i)
        folder = self._dir(i)
        saved = folder / "terminal"
        if saved.exists():
            raw = saved.read_bytes()
        else:
            raw = _call(folder, self.c.transport, "GET", BASE + "/" + job, None)
            _store(folder, "status-" + str(time_ns()), raw)
        status = _decode(raw)
        require(_identity(status) == job, "different job")
        phase = status["processing_status"]
        require(phase in ("in_progress", "ended"), "unrecognized job state")
        if phase == "ended":
            _keep_identical(folder, "terminal", raw)
        _total(status, phase == "ended")
        return phase, status["request_counts"]

    def _terminal(self, i):
        job = self._link(i)
        raw = (self._dir(i) / "terminal").read_bytes()
        status = _decode(raw)
        require(_identity(status) == job, "unexpected result source")
        _total(status, True)
        return job, _hash(raw)

    def _complete(self):
        jobs = [self._terminal(i) for i in range(len(MODELS))]
        require(len(set(j for j, _ in jobs)) == len(MODELS), "duplicate job identity")
        return jobs

    def _parse(self, i, body):
        rows = [_decode(s) for s in body.splitlines()]
        require(len(rows) == SIZE and {r["custom_id"] for r in rows} == self.ids[i],
                "wrong projection members")
        for row in rows:
            _vote(row["result"], MODELS[i], repair=self.repair)
        return rows

    def capture(self, i):
        job, terminal = self._complete()[i]
        folder = self._dir(i)
        out = folder / "results"
        body = out.read_bytes() if out.exists() else _call(
            folder, self.c.transport, "GET", BASE + "/" + job + "/results", None)
        try:
            self._parse(i, body)
        except (ValueError, TypeError, KeyError, RecursionError):
            _store(folder, "unreconciled-" + str(time_ns()), body)
            raise TransportHold("unreconciled response, retain all charges") from None
        _keep_identical(folder, "results", body)
        _keep_identical(folder, "receipt", _encode(dict(
            job=job, terminal=terminal, request=self.hashes[i], capture=_hash(body))))

    def _meter(self):
        rows, digests = [], []
        for i, (job, terminal) in enumerate(self._complete()):
            path = self._dir(i)
            raw = (path / "receipt").read_bytes()
            entry = _decode(raw)
            require(entry["job"] == job and entry["terminal"] == terminal and
                    entry["request"] == self.hashes[i], "wrong receipt")
            rows.extend(self._parse(i, _expected(path, "results", entry["capture"])))
            digests.append(_hash(raw))
        meta, _ = self._source()
        amounts = reconcile(list(self.c.evidence), self.c.nonce, self.c.fingerprint, rows,
                            repair=self.repair)
        gross = sum(amounts.values()) + D(meta["fees"])
        require(gross <= FIRST_BATCH and
                gross + D(meta["previous"]) + D(meta["other"]) <= TOTAL, "overrun")
        return rows, dict(gross=str(gross), charges={m: str(v) for m, v in amounts.items()},
                          plan=self._check_plan(), receipts=digests,
                          key=meta["key"], families=meta["families"])

    def meter(self):
        rows, statement = self._meter()
        _keep_identical(self.root, "projection-meter", _encode(statement))
        return D(statement["gross"])

    def analyze(self, load_references):
        saved = (self.root / "projection-meter").read_bytes()
        rows, current = self._meter()
        require(saved == _encode(current), "costs or captures changed")
        raw, mapping = load_references()
        require(_hash(raw) == current["key"] and _hash(mapping) == current["families"],
                "reference fingerprints changed")
        keys = [Key(**_decode(line)) for line in raw.splitlines()]
        indices = [_decode(line) for line in mapping.splitlines()]
        families = {r["case_id"]: r["family"] for r in indices}
        require(len(indices) == len(families) == SIZE and set(families) == {k.case_id for k in keys}
                and all(type(x) is int and 0 <= x < 20 for x in families.values()),
                "family mapping mismatch")
        evidence = list(self.c.evidence)
        result = score(evidence, keys, rows, run_nonce=self.c.nonce, max_tokens=OUTPUT_LIMIT,
                       repair=self.repair)
        return _diagnostics(evidence, self.c.nonce, rows, keys, families, result,
                            repair=self.repair)
