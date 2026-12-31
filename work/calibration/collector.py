"""Narrow transport for an authorized 2(a) first attempt. No CLI or auto-launch.

No network on import or construction. Only the lead may invoke after the
documented approval, source, cost, isolation and role checks. Counting also
transmits evidence. Never instantiate a live collection for a local check.
"""

from http.client import IncompleteRead
import os
import re
import ssl
from time import monotonic_ns, time_ns
from urllib import error, request

from .anthropic import require
from .capture import (_binding, _decode, _encode, _hash, _keep_identical, _now, _store,
                      _sync, accept, keep_capture, prepare_submission, take_once)
from .guard import freeze


ORIGIN = "https://api.anthropic.com"
BASE = "/v1/messages/batches"
COUNT = "/v1/messages/count_tokens"
MAX_READ = 256_000_000


class TransportHold(Exception):
    """The status is retained. Do not infer acceptance or retry an uncertain POST."""


class _FixedHost(request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def _request_ref(headers):
    value = (headers or {}).get("request-id", "")
    return value if re.fullmatch(r"req_[A-Za-z0-9_-]{1,128}", value) else None


def _read_complete(response):
    """Do not treat a bounded short read as a complete result."""
    size = response.headers.get("Content-Length")
    if size is not None and (not re.fullmatch(r"[0-9]{1,10}", size)
                             or not 0 < int(size) <= MAX_READ):
        return 206, None
    try:
        blob = response.read(MAX_READ + 1)
    except IncompleteRead as exc:
        return 206, exc.partial[:MAX_READ]
    if not 0 < len(blob) <= MAX_READ or (size is not None and len(blob) != int(size)):
        return 206, blob[:MAX_READ]
    return 200, blob


def official(method, path, data):
    """A single official request. No arbitrary URLs, redirects, SDK retries or fallback."""
    require((method == "POST" and path in (BASE, COUNT) and type(data) is bytes)
            or (method == "GET" and data is None and re.fullmatch(
                BASE + r"/msgbatch_[A-Za-z0-9_-]+(?:/results)?", path)),
            "unapproved route")
    key = os.environ.get("ANT_KEY")
    require(key and key.strip(), "missing Anthropic credential")
    opener = request.build_opener(_FixedHost(), request.HTTPSHandler(
        context=ssl.create_default_context()))
    headers = {"anthropic-version": "2023-06-01", "x-api-key": key,
               "Content-Type": "application/json", "Accept": "*/*"}
    req = request.Request(ORIGIN + path, method=method, headers=headers, data=data)
    try:
        with opener.open(req, timeout=150) as response:
            if response.geturl() != ORIGIN + path or response.status != 200:
                return response.status, None
            code, blob = _read_complete(response)
            return code, blob, _request_ref(response.headers)
    except error.HTTPError as exc:
        # No response text or credentials in errors, logs, or exception messages.
        code, ref = exc.code, _request_ref(exc.headers)
        exc.close()
        return code, None, ref
    except Exception:
        return None, None


def _call(folder, transport, method, path, data):
    start = monotonic_ns()
    event = {"utc": _now(), "method": method, "route_digest": _hash(path.encode()),
             "body": None if data is None else _hash(data)}
    label = "event-" + str(time_ns())
    _store(folder, label + ".start", _encode(event))
    try:
        code, result, *refs = transport(method, path, data)
    except Exception:
        code, result, refs = None, None, []
    ok = type(result) is bytes and 0 < len(result) <= MAX_READ and code == 200
    if ok and method == "POST" and path == BASE:
        # Save the irreplaceable acknowledgment before any derived event markers.
        _store(folder, "transport-acknowledgment", result)
    if code == 206 and type(result) is bytes:
        _store(folder, label + ".partial", result)
    reference = _request_ref({"request-id": refs[0]}) if refs and type(refs[0]) is str else None
    _store(folder, label + ".end", _encode({
        "utc": _now(), "elapsed_ns": monotonic_ns() - start,
        "status": code if type(code) is int else None, "provider_request": reference,
        "response": _hash(result) if ok else None}))
    if not ok:
        raise TransportHold("request incomplete, check the private event before continuing")
    return result


class CountRequests:
    """Collect measured inputs with no access to a batch submission method."""

    def _row(self, number):
        require(type(number) is int and 0 <= number < len(self.manifest.entries),
                "invalid position")
        if not hasattr(self, "_requests"):
            self._requests = _decode(self.manifest.payload)["requests"]
        req = self._requests[number]
        ref, model, _ = self.manifest.entries[number]
        require(req["custom_id"] == ref and req["params"]["model"] == model,
                "wrong manifest row")
        params = dict(req["params"])
        params.pop("max_tokens")
        return ref, _encode(params)

    def measure_one(self, number):
        """No loop, no retry. Resume a completed count from its exact bytes."""
        require(not self.attempt.exists(), "attempt already opened")
        ref, body = self._row(number)
        if not self.counts.exists():
            self.counts.mkdir(mode=0o700)
            _sync(self.root)
        path = self.counts / ref
        if not path.exists():
            # A failed or uncertain count never silently replays on loop restart.
            _store(self.counts, ref + ".started", _encode({"utc": _now(), "body": _hash(body)}))
            raw = _call(self.counts, self.transport, "POST", COUNT, body)
            _store(self.counts, ref, _encode({"body": _hash(body), "reply": _decode(raw)}))
        return self._read_count(ref, body)

    def _read_count(self, ref, body):
        item = _decode((self.counts / ref).read_bytes())
        require(item["body"] == _hash(body), "token count for different body")
        n = item["reply"]["input_tokens"]
        require(type(n) is int and n > 0, "invalid measured count")
        return (ref, n)


class FirstBatch(CountRequests):
    """Reviewed frozen payload plus an injected transport. Only one attempt path.

    The owner decision is a substantive prerequisite checked by the lead,
    not a claim a function argument alone can prove.
    """

    def __init__(self, private_root, evidence, nonce, fingerprint, *,
                 approval_commit, key_digest, family_digest, transport):
        require(private_root.is_dir() and not private_root.is_symlink() and
                private_root.stat().st_mode & 0o077 == 0, "need private storage")
        self.root = private_root
        self.evidence = tuple(evidence)
        self.nonce = nonce
        self.manifest = freeze(list(self.evidence), nonce)
        require(self.manifest.fingerprint == fingerprint, "manifest changed")
        require(re.fullmatch(r"[a-f0-9]{40}", approval_commit) and
                all(re.fullmatch(r"[a-f0-9]{64}", h) for h in (key_digest, family_digest)),
                "missing commitment")
        self.fingerprint = fingerprint
        self.approval = approval_commit
        self.key_digest = key_digest
        self.family_digest = family_digest
        self.transport = transport
        self.attempt = private_root / "original-2a-attempt-1"
        self.counts = private_root / ("counts-" + fingerprint)

    def reserve_once(self, *, incurred, outstanding, fees):
        counts = [self._read_count(*self._row(i)) for i in range(len(self.manifest.entries))]
        return prepare_submission(self.root, self.evidence, self.nonce, self.fingerprint,
                                  counts, incurred=incurred, outstanding=outstanding, fees=fees,
                                  approval_commit=self.approval, key_digest=self.key_digest,
                                  family_digest=self.family_digest)

    def submit_once(self):
        folder = self.attempt
        binding = _decode((folder / "reservation").read_bytes())
        require(binding["commit"] == self.approval and binding["key"] == self.key_digest and
                binding["families"] == self.family_digest and
                binding["request"] == self.fingerprint, "different review or references")
        data = take_once(folder, self.fingerprint)
        raw = _call(folder, self.transport, "POST", BASE, data)
        accept(folder, raw)

    def recover_acceptance(self):
        """Caller-initiated local readback of the original acknowledgment, no POST."""
        raw = (self.attempt / "transport-acknowledgment").read_bytes()
        accept(self.attempt, raw)
        self._bound_job()

    def _bound_job(self):
        meta, job = _binding(self.attempt)
        require(meta["request"] == self.fingerprint and meta["commit"] == self.approval and
                meta["key"] == self.key_digest and meta["families"] == self.family_digest,
                "different application")
        return job

    def poll_once(self):
        """Check the recorded job and save original status before considering results."""
        job = self._bound_job()
        require(not (self.attempt / "terminal").exists(), "use retained terminal status")
        path = BASE + "/" + job["job"]
        raw = _call(self.attempt, self.transport, "GET", path, None)
        _store(self.attempt, "status-" + str(time_ns()), raw)
        status = _decode(raw)
        require(status["id"] == job["job"] and status["type"] == "message_batch",
                "unexpected job")
        phase = status["processing_status"]
        require(phase in ("in_progress", "canceling", "ended"), "unknown batch status")
        if phase == "ended":
            # Hold the exact final status before retrieving the same job's results.
            _keep_identical(self.attempt, "terminal", raw)
            self.read_results()
        return phase

    def read_results(self):
        """Explicit same-job GET after a terminal status, never a POST.

        Keep short responses separate from the immutable result. Resume from
        complete local bytes if the receipt write alone was interrupted.
        """
        job = self._bound_job()
        raw = (self.attempt / "terminal").read_bytes()
        status = _decode(raw)
        require(status["id"] == job["job"] and status["type"] == "message_batch" and
                status["processing_status"] == "ended", "no terminal status for this job")
        saved = self.attempt / "results"
        if saved.exists():
            keep_capture(self.attempt, raw, saved.read_bytes())
            return
        path = BASE + "/" + job["job"] + "/results"
        body = _call(self.attempt, self.transport, "GET", path, None)
        try:
            count = len(self.manifest.entries)
            ids = [_decode(line)["custom_id"] for line in body.splitlines()]
            require(len(ids) == count and set(ids) == {k for k, _, _ in self.manifest.entries},
                    "missing or mismatched items")
        except (ValueError, KeyError, TypeError, RecursionError):
            _store(self.attempt, "unreconciled-" + str(time_ns()), body)
            raise TransportHold("preserved incomplete results for manual review") from None
        keep_capture(self.attempt, raw, body)
