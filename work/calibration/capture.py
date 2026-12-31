"""Offline first-attempt journal for a trusted collector. No HTTP or secrets.

A caller must check authorization, the official origin, job and rates. This
journal protects against accidental reuse and partial scoring by that caller.
It does not authenticate a provider or lock out an administrator.
"""

from datetime import datetime, timezone
from decimal import Decimal as D
from hashlib import sha256
from math import sqrt
import json
import os
import re

from .anthropic import Key, _json, _rows, _unique_members, _vote, require, score
from .guard import FIRST_BATCH, OUTPUT_LIMIT, TOTAL, freeze, reconcile, reserve
from .price import MODELS, RATES, SIZE


def _hash(data):
    return sha256(data).hexdigest()


def _reject(token):
    raise ValueError("invalid numeric literal")


def _decode(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_members,
                      parse_constant=_reject)


def _encode(data):
    return _json(data).encode()


def _sync(folder):
    fd = os.open(folder, os.O_DIRECTORY | os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _store(folder, name, raw):
    require(not folder.is_symlink() and folder.stat().st_mode & 0o077 == 0,
            "use a restricted private directory")
    fd = os.open(folder / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as fh:
        fh.write(raw)
        fh.flush()
        os.fsync(fh.fileno())
    _sync(folder)


def _keep_identical(folder, name, raw):
    """On manual readback, allow only an exact copy of an existing artifact."""
    try:
        _store(folder, name, raw)
    except FileExistsError:
        require((folder / name).read_bytes() == raw, "preserve conflicting captures separately")


def _now():
    return datetime.now(timezone.utc).isoformat()


def _rates():
    return {m: [str(x) for x in pair] for m, pair in zip(MODELS, RATES, strict=True)}


def _expected(folder, name, expected):
    raw = (folder / name).read_bytes()
    require(_hash(raw) == expected, "record changed")
    return raw


def prepare_submission(private_root, evidence, nonce, fingerprint, counts, *,
                       incurred, outstanding, fees, approval_commit, key_digest,
                       family_digest):
    """Reserve once on the single canonical private root. Never auto-resubmit.

    Counts come from the collector, matched to this exact manifest. Pass only
    validated ledger figures and the reviewed commit with the dated approval.
    A pre-existing directory, even an interrupted write, blocks resubmission.
    """
    require(not private_root.is_symlink() and private_root.is_dir()
            and private_root.stat().st_mode & 0o077 == 0, "use private storage")
    require(re.fullmatch("[0-9a-f]{40}", approval_commit), "missing approved commit")
    for pointer in (key_digest, family_digest):
        require(re.fullmatch("[0-9a-f]{64}", pointer), "invalid reference pointer")
    stable = tuple(evidence)
    counts = list(counts)
    quote = reserve(list(stable), nonce, fingerprint, counts,
                    incurred=incurred, outstanding=outstanding, fees=fees)
    manifest = freeze(list(stable), nonce)
    require(manifest.fingerprint == fingerprint, "different manifest")
    folder = private_root / "original-2a-attempt-1"
    folder.mkdir(mode=0o700)
    _sync(private_root)
    _store(folder, "measured", _encode(counts))
    _store(folder, "request", manifest.payload)
    _store(folder, "reservation", _encode({
        "time": _now(), "attempt": 1, "commit": approval_commit, "amount": str(quote.reserve),
        "previous": str(incurred), "other": str(outstanding), "fees": str(fees),
        "count_file": _hash(_encode(counts)), "request": fingerprint,
        "key": key_digest, "families": family_digest, "rates": _rates(),
        "byte_estimate": str(quote.stress), "count_estimate": str(quote.measured_with_margin)
    }))
    return folder


def take_once(folder, fingerprint):
    """Record a durable liability before returning the only outgoing body."""
    raw = (folder / "reservation").read_bytes()
    item = _decode(raw)
    require(item["request"] == fingerprint and item["rates"] == _rates(),
            "different payload or tariff")
    _expected(folder, "measured", item["count_file"])
    data = _expected(folder, "request", fingerprint)
    _store(folder, "sending", _encode({"time": _now(), "reservation": _hash(raw)}))
    return data


def _reservation(folder):
    mark = _decode((folder / "sending").read_bytes())
    raw = _expected(folder, "reservation", mark["reservation"])
    meta = _decode(raw)
    require(meta["rates"] == _rates() and D(meta["amount"]) == FIRST_BATCH,
            "changed tariff or reservation")
    _expected(folder, "measured", meta["count_file"])
    _expected(folder, "request", meta["request"])
    return meta


def accept(folder, raw):
    """Log the exact official acceptance response. No unverified URL is used."""
    meta = _reservation(folder)
    _keep_identical(folder, "acknowledgment", raw)
    obj = _decode(raw)
    require(type(obj) is dict and obj.get("type") == "message_batch" and
            type(obj.get("id")) is str and re.fullmatch(r"msgbatch_[a-zA-Z0-9_-]+", obj["id"]),
            "ambiguous provider acknowledgment")
    if (folder / "accepted").exists():
        _binding(folder)
        return
    _store(folder, "accepted", _encode({"time": _now(), "job": obj["id"],
                                       "ack": _hash(raw), "request": meta["request"]}))


def _binding(folder):
    meta = _reservation(folder)
    job = _decode((folder / "accepted").read_bytes())
    obj = _decode(_expected(folder, "acknowledgment", job["ack"]))
    require(obj["id"] == job["job"] and meta["request"] == job["request"],
            "different job or request")
    return meta, job


def _ended(job, status):
    obj = _decode(status)
    require(obj.get("id") == job["job"] and obj.get("type") == "message_batch" and
            obj.get("processing_status") == "ended", "unsettled or mismatched batch")
    expected = dict(processing=0, succeeded=SIZE * len(MODELS), errored=0, canceled=0, expired=0)
    require(obj.get("request_counts") == expected and
            all(type(n) is int for n in obj["request_counts"].values()), "incomplete batch")


def keep_capture(folder, status, results):
    """Retain raw terminal artifacts even for failed batches. No automatic replacement."""
    _, job = _binding(folder)
    _keep_identical(folder, "terminal", status)
    _keep_identical(folder, "results", results)
    _ended(job, status)
    expected = {"job": job["job"], "terminal": _hash(status), "results": _hash(results)}
    if (folder / "receipt").exists():
        item = _decode((folder / "receipt").read_bytes())
        require(all(item.get(k) == v for k, v in expected.items()), "capture mismatch")
        return
    _store(folder, "receipt", _encode({"time": _now(), **expected}))


def _meter(folder, evidence, nonce):
    meta, job = _binding(folder)
    receipt = _decode((folder / "receipt").read_bytes())
    require(receipt["job"] == job["job"], "receipt from a different job")
    _ended(job, _expected(folder, "terminal", receipt["terminal"]))
    raw = _expected(folder, "results", receipt["results"])
    rows = [_decode(line) for line in raw.splitlines()]
    amounts = reconcile(evidence, nonce, meta["request"], rows)
    gross = sum(amounts.values()) + D(meta["fees"])
    require(gross <= FIRST_BATCH and gross + D(meta["previous"]) + D(meta["other"]) <= TOTAL,
            "liabilities exceed the applicable budget")
    statement = {"charges": {m: str(x) for m, x in amounts.items()}, "gross": str(gross),
                 "job": job["job"], "request": meta["request"], "capture": receipt["results"],
                 "key": meta["key"], "families": meta["families"]}
    return rows, statement


def meter(folder, evidence, nonce):
    """Run before opening any label. Unknown expenses remain a manual hold."""
    _, statement = _meter(folder, evidence, nonce)
    _keep_identical(folder, "meter", _encode(statement))
    return D(statement["gross"])


def wilson(success, total):
    """Descriptive 95% intervals without a correction for template dependence."""
    require(0 <= success <= total and total > 0, "bad binomial counts")
    z = 1.959963984540054
    p = success / total
    divisor = 1 + z * z / total
    center = (p + z * z / (2 * total)) / divisor
    width = z * sqrt((p * (1-p) + z * z / (4 * total)) / total) / divisor
    return [max(0.0, center-width), min(1.0, center+width)]


def _diagnostics(evidence, nonce, rows, keys, families, summary, *, repair=False):
    groups = {k: {"planted": 0, "clean": 0, "panel_missed": 0, "panel_false_flags": 0,
                  "third_missed": 0, "third_false_flags": 0} for k in range(20)}
    individual = {m: {"missed": 0, "false_flags": 0} for m in MODELS}
    ordered = {row["custom_id"]: (cid, row["params"]["model"])
               for cid, row in _rows(evidence, nonce, OUTPUT_LIMIT, repair=repair)}
    votes = {}
    for row in rows:
        cid, model = ordered[row["custom_id"]]
        votes[cid, model] = _vote(row["result"], model, repair=repair)[1]
    for key in keys:
        g = groups[families[key.case_id]]
        g["planted" if key.planted else "clean"] += 1
        positive = 0
        for model in MODELS:
            marked = votes[key.case_id, model]
            positive += marked
            if marked != key.planted:
                individual[model]["missed" if key.planted else "false_flags"] += 1
        for prefix, marked in (("panel", positive >= 2), ("third", votes[key.case_id, MODELS[2]])):
            if marked != key.planted:
                g[prefix + ("_missed" if key.planted else "_false_flags")] += 1
    require(all(g["planted"] == 10 and g["clean"] == 20 for g in groups.values()),
            "unexpected family composition")
    summary["by_family"] = groups
    summary["by_judge"] = individual
    for gate in ("majority", "third_alone"):
        result = summary[gate]
        result["nominal_detection_95"] = wilson(result["found"], 200)
        result["nominal_false_flag_95"] = wilson(result["false_flags"], 400)
    return summary


def analyze(folder, evidence, nonce, load_references):
    """Recheck the same result bytes and metering before key access."""
    previous = _decode((folder / "meter").read_bytes())
    rows, current = _meter(folder, evidence, nonce)
    require(previous == current, "meter or capture changed")
    key_raw, family_raw = load_references()
    require(_hash(key_raw) == current["key"] and _hash(family_raw) == current["families"],
            "different frozen reference")
    keys = [Key(**_decode(line)) for line in key_raw.splitlines()]
    indices = [_decode(line) for line in family_raw.splitlines()]
    families = {r["case_id"]: r["family"] for r in indices}
    require(len(indices) == len(families) == SIZE and
            all(type(f) is int and 0 <= f < 20 for f in families.values())
            and set(families) == {key.case_id for key in keys}, "family key mismatch")
    report = score(evidence, keys, rows, run_nonce=nonce, max_tokens=OUTPUT_LIMIT)
    return _diagnostics(evidence, nonce, rows, keys, families, report)
