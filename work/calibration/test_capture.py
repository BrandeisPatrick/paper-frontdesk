"""Local-only attempt accounting against generated opaque counters."""

from decimal import Decimal as D
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from .anthropic import Evidence
from .capture import (accept, analyze, keep_capture, meter, prepare_submission,
                      take_once, wilson)
from .guard import freeze
from .price import SIZE, quote


def encoded(obj):
    return json.dumps(obj, separators=(",", ":")).encode()


def fingerprint(data):
    return sha256(data).hexdigest()


class Journal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nonce = "c" * 32
        cls.data = [Evidence(f"{i:032x}", str(i), "x", "y", "z", "_") for i in range(SIZE)]
        cls.manifest = freeze(cls.data, cls.nonce)
        cls.counts = [(k, 2000) for k, _, _ in cls.manifest.entries]
        cls.keys = b"".join(encoded(dict(case_id=c.case_id, planted=i < 200,
                                         program_flag=False)) + b"\n" for i, c in enumerate(cls.data))
        cls.families = b"".join(encoded(dict(case_id=c.case_id, family=i % 20)) + b"\n"
                               for i, c in enumerate(cls.data))
        cls.job = dict(type="message_batch", id="msgbatch_unit", processing_status="in_progress")
        cls.done = {**cls.job, "processing_status": "ended",
                    "request_counts": dict(processing=0, succeeded=1800, errored=0,
                                           canceled=0, expired=0)}
        cls.results = b"".join(encoded({"custom_id": k, "result": {"type": "succeeded",
            "message": dict(id=str(i), model=m, role="assistant", stop_reason="end_turn",
                            usage=dict(input_tokens=2000, output_tokens=9),
                            content=[dict(type="text", text='{"flag":true}')])}}) + b"\n"
            for i, (k, m, _) in enumerate(cls.manifest.entries))

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)
        self.folder = self.reserve()
        self.opened = 0

    def reserve(self):
        return prepare_submission(self.path, self.data, self.nonce, self.manifest.fingerprint,
                                  self.counts, incurred=D("0.0007393"), outstanding=D("0.07"),
                                  fees=D("0.04"), approval_commit="a" * 40,
                                  key_digest=fingerprint(self.keys),
                                  family_digest=fingerprint(self.families))

    def send(self):
        self.assertEqual(take_once(self.folder, self.manifest.fingerprint), self.manifest.payload)

    def capture(self, body=None):
        self.send()
        accept(self.folder, encoded(self.job))
        keep_capture(self.folder, encoded(self.done), body if body is not None else self.results)

    def report(self):
        def load():
            self.opened += 1
            return self.keys, self.families
        return analyze(self.folder, self.data, self.nonce, load)

    def test_no_second_reservation_or_submission(self):
        self.send()
        with self.assertRaises(FileExistsError):
            self.reserve()
        with self.assertRaises(FileExistsError):
            self.send()
        with self.assertRaises(FileNotFoundError):
            self.report()
        self.assertEqual(self.opened, 0)

    def test_changed_bytes_and_duplicate_fields(self):
        (self.folder / "request").write_bytes(b"[]")
        with self.assertRaises(ValueError):
            self.send()
        self.assertFalse((self.folder / "sending").exists())

    def test_nonmatching_or_nonterminal_job(self):
        self.send()
        accept(self.folder, encoded(self.job))
        with self.assertRaises(ValueError):
            keep_capture(self.folder, encoded({**self.done, "id": "msgbatch_other"}), self.results)
        self.assertEqual((self.folder / "results").read_bytes(), self.results)
        self.assertFalse((self.folder / "receipt").exists())

    def test_invalid_json_and_missing_data_hold(self):
        self.capture(self.results.replace(b'"usage":', b'"usage":{},"usage":', 1))
        with self.assertRaises(ValueError):
            meter(self.folder, self.data, self.nonce)
        with self.assertRaises(FileNotFoundError):
            self.report()
        self.assertEqual(self.opened, 0)

    def test_reconcile_before_unblinding(self):
        self.capture()
        with self.assertRaises(FileNotFoundError):
            self.report()
        self.assertEqual(self.opened, 0)
        gross = meter(self.folder, self.data, self.nonce)
        self.assertEqual(gross, sum(quote((2000,) * 3, 9, batch=True)) + D(".04"))
        report = self.report()
        self.assertEqual(self.opened, 1)
        self.assertFalse(report["within_numeric_limits"])
        self.assertEqual(report["majority"]["found"], 200)
        self.assertEqual(report["third_alone"]["false_flags"], 400)
        self.assertEqual(sum(x["panel_false_flags"] for x in report["by_family"].values()), 400)
        self.assertEqual(len(report["by_judge"]), 3)
        (self.folder / "results").write_bytes(self.results[:-1])
        with self.assertRaises(ValueError):
            self.report()
        self.assertEqual(self.opened, 1)

    def test_truncated_capture_cannot_unblind(self):
        self.capture(self.results.split(b"\n", 1)[1])
        with self.assertRaises(ValueError):
            meter(self.folder, self.data, self.nonce)
        with self.assertRaises(FileNotFoundError):
            self.report()
        self.assertEqual(self.opened, 0)

    def test_recover_between_artifacts_without_posting(self):
        self.send()
        (self.folder / "acknowledgment").write_bytes(encoded(self.job))
        accept(self.folder, encoded(self.job))
        accept(self.folder, encoded(self.job))
        with self.assertRaises(ValueError):
            accept(self.folder, encoded({**self.job, "id": "msgbatch_conflict"}))
        (self.folder / "terminal").write_bytes(encoded(self.done))
        keep_capture(self.folder, encoded(self.done), self.results)
        keep_capture(self.folder, encoded(self.done), self.results)
        with self.assertRaises(ValueError):
            keep_capture(self.folder, encoded(self.done), self.results + b"\n")
        first = meter(self.folder, self.data, self.nonce)
        self.assertEqual(first, meter(self.folder, self.data, self.nonce))
        with self.assertRaises(FileExistsError):
            self.send()

    def test_wilson(self):
        self.assertAlmostEqual(wilson(186, 200)[0], .886, places=3)
        self.assertAlmostEqual(wilson(4, 400)[1], .0254, places=4)
