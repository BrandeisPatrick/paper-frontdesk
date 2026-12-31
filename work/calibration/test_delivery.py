"""No provider. Synthetic counters exercise three projections and interrupted state."""

from decimal import Decimal as D
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from .anthropic import Evidence
from .capture import _decode, _encode, _hash, _now
from .collector import BASE, FirstBatch, TransportHold
from .delivery import Delivery, divide
from .guard import freeze
from .price import MODELS, SIZE, quote


class Projections(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = [Evidence(f"{i:032x}", str(i), "x", "y", "z", "_") for i in range(SIZE)]
        cls.nonce = "3" * 32
        cls.manifest = freeze(cls.data, cls.nonce)
        cls.parts = divide(cls.manifest)
        cls.keys = b"\n".join(_encode(dict(case_id=c.case_id, planted=i < 200,
                                          program_flag=False)) for i, c in enumerate(cls.data))
        cls.groups = b"\n".join(_encode(dict(case_id=c.case_id, family=i % 20))
                                 for i, c in enumerate(cls.data))

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.c = FirstBatch(Path(tmp.name), self.data, self.nonce, self.manifest.fingerprint,
                            approval_commit="a" * 40, key_digest=_hash(self.keys),
                            family_digest=_hash(self.groups), transport=self.fake)
        self.posts = 0
        self.failure = None
        self.read_keys = 0
        with patch.object(self.c, "_read_count",
                          side_effect=[(k, 1000) for k, _, _ in self.manifest.entries]):
            self.c.reserve_once(incurred=D(".001"), outstanding=D(0), fees=D("0.05"))
        with self.assertRaises(TransportHold):
            self.c.submit_once()
        self.root = self.c.attempt
        begin = next(self.root.glob("event-*.start"))
        digest = _hash(begin.read_bytes() + begin.with_suffix(".end").read_bytes())
        self.proof = dict(post_status=401, lookup=200, source_digest=digest, more=False,
                          body=self.manifest.fingerprint, provider_time_follows_attempt=True,
                          sending_utc=_decode((self.root / "sending").read_bytes())["time"],
                          utc=_now(), age_seconds=130, exact_matches=0, unknowns=0)
        self.delivery = Delivery(self.c, approved_hashes=list(map(_hash, self.parts)),
                                 disposition="b" * 40,
                                 reservation_digest=_hash((self.root / "reservation").read_bytes()))

    def fake(self, method, path, body):
        if method == "POST":
            self.posts += 1
            if body == self.manifest.payload:
                return 401, None
            j = self.parts.index(body)
            if self.failure == "timeout" and j == 1:
                raise TimeoutError()
            if self.failure == "duplicate":
                j = 0
        else:
            j = int(path.split("msgbatch_")[-1].split("/")[0])
        if path.endswith("/results"):
            if self.failure == "swap":
                j = (j + 1) % 3
            data = _decode(self.parts[j])["requests"]
            out = []
            for n, r in enumerate(data):
                msg = dict(id=str(n) if self.failure == "repeat" else f"{j}_{n}",
                           model=MODELS[j], role="assistant", stop_reason="end_turn",
                           content=[dict(type="text", text='{"flag":false}')],
                           usage=dict(input_tokens=1000, output_tokens=9))
                out.append(_encode(dict(custom_id=r["custom_id"],
                                        result=dict(type="succeeded", message=msg))))
            return 200, b"\n".join(out)
        job = dict(type="message_batch", id=f"msgbatch_{j}", processing_status="ended",
                   request_counts=dict(processing=0, succeeded=600, errored=0,
                                       canceled=0, expired=0))
        if self.failure == "wrong" and path != BASE:
            job["id"] = "msgbatch_5"
        return 200, _encode(job)

    def load(self):
        self.read_keys += 1
        return self.keys, self.groups

    def post(self):
        d = self.delivery
        d.arm(self.proof)
        for j in range(3):
            d.submit_one(j)

    def test_complete_then_tamper(self):
        self.post()
        d = self.delivery
        for i in range(3):
            d.poll(i)
        for i in range(3):
            d.capture(i)
        gross = d.meter()
        self.assertEqual(gross, sum(quote((1000,) * 3, 9, batch=True)) + D(".05"))
        self.assertEqual(d.analyze(self.load)["majority"]["found"], 0)
        with self.assertRaises(ValueError):
            d.submit_one(0)
        (d._dir(1) / "results").write_bytes(b"{}")
        with self.assertRaises(ValueError):
            d.analyze(self.load)
        self.assertEqual((self.posts, self.read_keys), (4, 1))

    def test_no_unblinding_partial_or_swapped(self):
        self.post()
        d = self.delivery
        d.poll(0)
        with self.assertRaises(FileNotFoundError):
            d.capture(0)
        d.poll(1)
        d.poll(2)
        self.failure = "swap"
        with self.assertRaises(TransportHold):
            d.capture(0)
        with self.assertRaises(FileNotFoundError):
            d.analyze(self.load)
        self.assertEqual(self.read_keys, 0)

    def test_no_late_original_or_changed_reservation(self):
        with self.assertRaises(ValueError):
            self.delivery.arm(dict(self.proof, exact_matches=1))
        self.delivery.arm(self.proof)
        (self.root / "reservation").write_bytes(b"{}")
        with self.assertRaises(ValueError):
            self.delivery.submit_one(0)
        self.assertEqual(self.posts, 1)

    def test_interrupted_no_reissue(self):
        self.failure = "timeout"
        with self.assertRaises(TransportHold):
            self.post()
        with self.assertRaises(ValueError):
            self.delivery.submit_one(1)
        with self.assertRaises(FileNotFoundError):
            self.delivery.submit_one(2)
        self.assertEqual((self.posts, self.read_keys), (3, 0))

    def test_duplicate_job(self):
        self.failure = "duplicate"
        with self.assertRaises(ValueError):
            self.post()
        self.assertEqual(self.posts, 3)

    def test_foreign_status(self):
        self.post()
        self.failure = "wrong"
        with self.assertRaises(ValueError):
            self.delivery.poll(0)

    def test_global_repeated_reply(self):
        self.post()
        self.failure = "repeat"
        d = self.delivery
        for j in range(3):
            d.poll(j)
        for j in range(3):
            d.capture(j)
        with self.assertRaises(ValueError):
            d.meter()
        self.assertEqual(self.read_keys, 0)
