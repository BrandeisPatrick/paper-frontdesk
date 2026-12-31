"""Sole prospective repair of 2(a). No CLI or automatic transmission.

Keep the first run immutable. Only the reviewed lead can select the trusted
root, check the source evidence and permissions, confirm prices, provide a
transport and make a live request. This code does not authorize any of them.
"""

from decimal import Decimal as D
import re

from .anthropic import require
from .capture import (_decode, _encode, _expected, _hash, _now, _rates,
                      _store, _sync)
from .collector import CountRequests
from .delivery import Delivery
from .guard import FIRST_BATCH, TOTAL, freeze, reserve
from .price import MODELS


PREVIOUS = D("2.67199005")
FIRST_SCORE = "928103a1460745d1b82317ea77bb537bd8ec62769b5a986682b1eb152725b903"
FIRST_METER = "a27808196c0ffbfb1fe0de01c8cf528101c40d7555e652355b870bf57360a893"
FIRST_BODY = "46c4f30d1a4f3b2f17bd5f8105cda90faf6cd31fb9114b999c4b17439b05d344"


def predecessor(root):
    prior = root / "original-2a-attempt-1"
    require(not prior.is_symlink(), "unexpected redirection")
    result = _decode(_expected(prior, "score-01.json", FIRST_SCORE))
    usage = _decode(_expected(prior, "projection-meter", FIRST_METER))
    require(result["within_numeric_limits"] is False and
            D(usage["gross"]) + D("0.0007393") == PREVIOUS, "first outcome required")


class RepairBatch(CountRequests):
    """No single-envelope send method. Count only the frozen second manifest."""

    def __init__(self, private_root, evidence, nonce, fingerprint, *,
                 approval_commit, key_digest, family_digest, transport):
        require(private_root.is_dir() and not private_root.is_symlink() and
                private_root.stat().st_mode & 0o077 == 0, "need private storage")
        predecessor(private_root)
        self.root = private_root
        self.evidence = tuple(evidence)
        self.nonce = nonce
        self.manifest = freeze(list(self.evidence), nonce, repair=True)
        require(self.manifest.fingerprint == fingerprint and fingerprint != FIRST_BODY,
                "unexpected second manifest")
        require(re.fullmatch(r"[a-f0-9]{40}", approval_commit) and
                all(re.fullmatch(r"[a-f0-9]{64}", h) for h in (key_digest, family_digest)),
                "missing commitment")
        self.fingerprint = fingerprint
        self.approval = approval_commit
        self.key_digest = key_digest
        self.family_digest = family_digest
        self.transport = transport
        self.attempt = private_root / "original-2a-attempt-2"
        self.counts = private_root / ("counts-" + fingerprint)

    def _commitments(self):
        return dict(attempt=2, previous=str(PREVIOUS), other="0", fees="0",
                    amount=str(FIRST_BATCH), total=str(TOTAL), rates=_rates(),
                    predecessor=FIRST_SCORE, prior_meter=FIRST_METER,
                    commit=self.approval, request=self.fingerprint,
                    key=self.key_digest, families=self.family_digest)

    def reserve_once(self, *, incurred, outstanding, fees):
        predecessor(self.root)
        require(incurred == PREVIOUS and outstanding == fees == D(0), "recheck ledger")
        counts = [self._read_count(*self._row(i)) for i in range(len(self.manifest.entries))]
        quote = reserve(list(self.evidence), self.nonce, self.fingerprint, counts,
                        incurred=incurred, outstanding=outstanding, fees=fees, repair=True)
        folder = self.attempt
        folder.mkdir(mode=0o700)
        _sync(self.root)
        _store(folder, "measured", _encode(counts))
        _store(folder, "request", self.manifest.payload)
        body = _encode(dict(self._commitments(), time=_now(), count_file=_hash(_encode(counts)),
                            stress=str(quote.stress), padded=str(quote.measured_with_margin)))
        _store(folder, "reservation", body)
        return _hash(body)


class RepairDelivery(Delivery):
    """Three direct, disjoint envelopes. No rejection or fallback route."""

    repair = True

    def _source(self):
        predecessor(self.c.root)
        require(self.root == self.c.root / "original-2a-attempt-2" and
                not self.root.is_symlink() and self.root.stat().st_mode & 0o077 == 0,
                "unexpected repair path")
        require(not (self.root / "sending").exists() and not list(self.root.glob("event-*")),
                "unplanned full submission")
        m = _decode(_expected(self.root, "reservation", self.reservation_digest))
        require(all(m[k] == v for k, v in self.c._commitments().items()),
                "review, terms, roles or ledger changed")
        _expected(self.root, "request", m["request"])
        _expected(self.root, "measured", m["count_file"])
        return m, FIRST_SCORE

    def _plan(self, proof=None):
        require(proof is None, "no recovery or transport amendment")
        m, prior = self._source()
        return dict(commit=self.incident, approval=m["commit"], predecessor=prior,
                    reservation=self.reservation_digest, manifest=m["request"],
                    counts=m["count_file"], key=m["key"], families=m["families"],
                    models=list(MODELS), bodies=self.hashes, attempt=2)

    def arm(self):
        plan = self._plan()
        m, _ = self._source()
        counts = _decode(_expected(self.root, "measured", m["count_file"]))
        q = reserve(list(self.c.evidence), self.c.nonce, m["request"], counts, repair=True,
                    incurred=PREVIOUS, outstanding=D(0), fees=D(0))
        require(q.stress == D(m["stress"]) and q.measured_with_margin == D(m["padded"]) and
                q.reserve == D(m["amount"]), "recheck costs")
        _store(self.root, "projection-plan", _encode(plan))

    def _check_plan(self):
        return _hash(_expected(self.root, "projection-plan", _hash(_encode(self._plan()))))
