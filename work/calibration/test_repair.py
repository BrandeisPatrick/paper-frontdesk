"""Offline counters only. No credentials, examples from the study or outbound calls."""

from decimal import Decimal as D
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from .anthropic import Evidence, _vote
from .basis import PROMPT
from .capture import _decode, _encode, _hash
from .collector import BASE, TransportHold
from .delivery import divide
from .guard import freeze
from .price import MODELS, SIZE
from .repair import PREVIOUS, RepairBatch, RepairDelivery, predecessor


def reply(j, text, n=0, stop="end_turn"):
    return dict(type="succeeded", message=dict(
        id=f"{j}_{n}", model=MODELS[j], role="assistant", stop_reason=stop,
        content=[dict(type="text", text=text)], usage=dict(input_tokens=1000, output_tokens=20)))


SIMPLE = '{"flag":false}'
STRUCTURED = '{"basis":"A","correct":"2","declared":"9","flag":false}'


class Schema(unittest.TestCase):
    def test_only_flag_decides(self):
        for j in [0, 1]:
            for text in (STRUCTURED, STRUCTURED.replace('"A"', '"' + 'x ' * 60 + '"')):
                self.assertFalse(_vote(reply(j, text), MODELS[j], repair=True)[1])
            self.assertTrue(_vote(reply(j, STRUCTURED.replace("false", "true")),
                                  MODELS[j], repair=True)[1])

    def test_wrong_schema_or_incomplete(self):
        for j in (0, 1):
            for text in (SIMPLE, STRUCTURED[:-1], STRUCTURED.replace('"A"', '""'),
                         STRUCTURED.replace('"A"', '" "'), STRUCTURED.replace('"9"', '1'),
                         STRUCTURED.replace("false", '"false"'), STRUCTURED.replace("false", '0'),
                         STRUCTURED.replace('"basis"', '"base"'),
                         STRUCTURED.replace('"flag":', '"flag":true,"flag":'),
                         '{"flag":false,"basis":"a","correct":"b","declared":"c"}'):
                with self.assertRaises(ValueError):
                    _vote(reply(j, text), MODELS[j], repair=True)
            with self.assertRaises(ValueError):
                _vote(reply(j, STRUCTURED, stop="max_tokens"), MODELS[j], repair=True)
            with self.assertRaises(ValueError):
                _vote(reply(j, STRUCTURED), MODELS[j])
        with self.assertRaises(ValueError):
            _vote(reply(2, STRUCTURED), MODELS[2], repair=True)
        self.assertFalse(_vote(reply(2, SIMPLE), MODELS[2], repair=True)[1])

    def test_missing_predecessor(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                predecessor(Path(tmp))


class RepairTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = [Evidence(f"{i:032x}", str(i), "x", "y", "z", "_") for i in range(SIZE)]
        cls.nonce = "4" * 32
        cls.manifest = freeze(cls.data, cls.nonce, repair=True)
        cls.parts = divide(cls.manifest, repair=True)
        cls.keys = b"\n".join(_encode(dict(case_id=c.case_id, planted=i < 200,
                                          program_flag=False)) for i, c in enumerate(cls.data))
        cls.groups = b"\n".join(_encode(dict(case_id=c.case_id, family=i % 20))
                                 for i, c in enumerate(cls.data))

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        proof = patch("work.calibration.repair.predecessor")
        proof.start()
        self.addCleanup(proof.stop)
        self.c = RepairBatch(Path(tmp.name), self.data, self.nonce, self.manifest.fingerprint,
                             approval_commit="a" * 40, key_digest=_hash(self.keys),
                             family_digest=_hash(self.groups), transport=self.fake)
        self.read = 0
        self.posts = []
        self.fail = False

    def arm(self, incurred=PREVIOUS):
        with patch.object(self.c, "_read_count", side_effect=[
                (k, 1000) for k, _, _ in self.manifest.entries]):
            binding = self.c.reserve_once(incurred=incurred, outstanding=D(0), fees=D(0))
        d = RepairDelivery(self.c, approved_hashes=list(map(_hash, self.parts)),
                           disposition="b" * 40, reservation_digest=binding)
        d.arm()
        return d

    def fake(self, method, path, body):
        if method == "POST":
            self.assertEqual(path, BASE)
            self.assertNotEqual(body, self.manifest.payload)
            j = self.parts.index(body)
            self.posts.append(j)
        else:
            j = int(path.split("msgbatch_")[-1].split("/")[0])
        if path.endswith("/results"):
            data = _decode(self.parts[j])["requests"]
            out = []
            for n, r in enumerate(data):
                text = SIMPLE if j == 2 or (self.fail and j == n == 0) else STRUCTURED
                out.append(_encode(dict(custom_id=r["custom_id"], result=reply(j, text, n))))
            return 200, b"\n".join(reversed(out))
        return 200, _encode(dict(type="message_batch", id=f"msgbatch_{j}",
                                 processing_status="ended", request_counts=dict(
                                     processing=0, succeeded=SIZE, errored=0, canceled=0, expired=0)))

    def load(self):
        self.read += 1
        return self.keys, self.groups

    def test_only_two_changed(self):
        old = divide(freeze(self.data, self.nonce))
        self.assertEqual(self.parts[2], old[2])
        for j in (0, 1):
            rows = _decode(self.parts[j])["requests"]
            self.assertNotEqual(self.parts[j], old[j])
            for row in rows:
                p = row["params"]
                self.assertEqual(p["system"], PROMPT)
                self.assertEqual(p["max_tokens"], 512)
                self.assertEqual(p["thinking"], {"type": "disabled"})
                schema = p["output_config"]["format"]["schema"]
                self.assertEqual(list(schema["properties"]), ["basis", "correct", "declared", "flag"])
                self.assertEqual(schema["required"], list(schema["properties"]))

    def test_ledger_and_single_attempt(self):
        with self.assertRaises(ValueError):
            self.arm(D(0))
        d = self.arm()
        with self.assertRaises(FileExistsError):
            self.arm()
        with self.assertRaises(FileExistsError):
            d.arm()
        (self.c.attempt / "measured").write_bytes(b"[]")
        with self.assertRaises(ValueError):
            d.submit_one(0)
        self.assertEqual(self.posts, [])

    def terminal(self):
        d = self.arm()
        for i in range(3):
            d.submit_one(i)
            d.poll(i)
        with self.assertRaises(ValueError):
            d.submit_one(1)
        self.assertEqual(self.posts, [0, 1, 2])
        return d

    def test_invalid_reply_holds_whole_set(self):
        d = self.terminal()
        self.fail = True
        with self.assertRaises(TransportHold):
            d.capture(0)
        with self.assertRaises(FileNotFoundError):
            d.analyze(self.load)
        self.assertEqual(self.read, 0)

    def test_complete(self):
        d = self.terminal()
        for i in range(3):
            d.capture(i)
        with self.assertRaises(FileNotFoundError):
            d.analyze(self.load)
        self.assertEqual(self.read, 0)
        self.assertGreater(d.meter(), 0)
        result = d.analyze(self.load)
        self.assertEqual(result["majority"]["found"], 0)
        self.assertFalse(result["within_numeric_limits"])
        self.assertEqual(self.read, 1)
        (d._dir(2) / "results").write_bytes(b"edited")
        with self.assertRaises(ValueError):
            d.analyze(self.load)
        self.assertEqual(self.read, 1)
