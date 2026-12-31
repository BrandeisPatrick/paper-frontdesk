"""Exercise the production call sequence with a memory-only fake and opaque rows."""

from decimal import Decimal as D
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from .anthropic import Evidence
from .capture import _decode, _encode, _hash, meter
from .collector import BASE, COUNT, FirstBatch, TransportHold, _read_complete, official
from .guard import freeze
from .price import SIZE, quote


class Collector(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = [Evidence(f"{i:032x}", str(i), "x", "y", "z", "_") for i in range(SIZE)]
        cls.nonce = "9" * 32
        cls.fixed = freeze(cls.data, cls.nonce)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.visits = []
        self.job = {"id": "msgbatch_stub", "type": "message_batch",
                    "processing_status": "in_progress"}
        self.hold = False
        self.client = FirstBatch(self.home, self.data, self.nonce, self.fixed.fingerprint,
                                 approval_commit="b" * 40, key_digest="1" * 64,
                                 family_digest="2" * 64, transport=self.stub)

    def stub(self, method, path, body):
        self.visits.append((method, path))
        if path == COUNT:
            self.assertEqual(method, "POST")
            self.assertNotIn("max_tokens", _decode(body))
            return 200, _encode({"input_tokens": 1750})
        if path == BASE:
            self.assertEqual(method, "POST")
            self.assertEqual(_hash(body), self.fixed.fingerprint)
            if self.hold:
                raise TimeoutError()
            return 200, _encode(self.job)
        self.assertEqual(method, "GET")
        self.assertIsNone(body)
        if path == BASE + "/" + self.job["id"]:
            return 200, _encode(self.job)
        self.assertEqual(path, BASE + "/" + self.job["id"] + "/results")
        responses = []
        for i, (ref, m, _) in enumerate(self.fixed.entries):
            responses.append(_encode({"custom_id": ref, "result": {"type": "succeeded",
                "message": {"id": str(i), "model": m, "role": "assistant",
                            "stop_reason": "end_turn",
                            "usage": {"input_tokens": 1750, "output_tokens": 20},
                            "content": [{"type": "text", "text": '{"flag":false}'}]}}}))
        return 200, b"\n".join(responses)

    def reserve(self):
        self.client.reserve_once(incurred=D(".001"), outstanding=D("0"), fees=D(0))

    @patch("work.calibration.collector._sync")
    @patch("work.calibration.capture._sync")
    @patch("work.calibration.capture.os.fsync")
    def test_full_mock(self, *_):
        for index in range(1800):
            self.client.measure_one(index)
        self.client.measure_one(7)
        self.assertEqual(len(self.visits), 1800)
        self.reserve()
        self.client.submit_once()
        self.assertEqual(self.client.poll_once(), "in_progress")
        self.job.update(processing_status="ended", results_url="https://invalid.invalid",
                        request_counts=dict(processing=0, succeeded=1800,
                                            errored=0, canceled=0, expired=0))
        self.assertEqual(self.client.poll_once(), "ended")
        self.assertEqual(meter(self.client.attempt, self.data, self.nonce),
                         sum(quote((1750,) * 3, 20, batch=True)))
        self.assertEqual(self.visits.count(("POST", BASE)), 1)
        self.assertTrue(all(x.startswith("/v1/messages") for _, x in self.visits))

    def test_uncertain_post_blocked(self):
        counts = [(k, 1750) for k, _, _ in self.fixed.entries]
        with patch.object(self.client, "_read_count", side_effect=counts):
            self.reserve()
        self.hold = True
        with self.assertRaises(TransportHold):
            self.client.submit_once()
        with self.assertRaises(FileExistsError):
            self.client.submit_once()
        self.assertEqual(self.visits, [("POST", BASE)])
        self.assertTrue((self.client.attempt / "sending").exists())
        self.assertFalse((self.client.attempt / "accepted").exists())

    def test_incomplete_counts(self):
        self.client.measure_one(0)
        with self.assertRaises(FileNotFoundError):
            self.reserve()
        self.assertFalse(self.client.attempt.exists())

    def test_early_route_rejection(self):
        # Arguments rejected before looking up a credential or opening a connection.
        with patch("urllib.request.build_opener", side_effect=AssertionError("unexpected network")):
            for method, path, body in [
                ("GET", BASE + "/wrong/results", None),
                ("POST", BASE + "/msgbatch_1", b"{}"),
                ("GET", BASE + "/msgbatch_1/../extra", None),
                ("GET", "https://invalid.invalid", None),
                ("GET", BASE + "/msgbatch_1", b"{}")]:
                with self.assertRaises(ValueError):
                    official(method, path, body)

    def test_incomplete_body_is_not_success(self):
        response = Mock()
        response.headers = {"Content-Length": "5"}
        response.read.return_value = b"123"
        self.assertEqual(_read_complete(response), (206, b"123"))
        response.read.return_value = b"12345"
        self.assertEqual(_read_complete(response), (200, b"12345"))

    def test_recovery_uses_bound_job_only(self):
        counts = [(k, 1750) for k, _, _ in self.fixed.entries]
        with patch.object(self.client, "_read_count", side_effect=counts):
            self.reserve()
        with patch("work.calibration.collector.accept", side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.client.submit_once()
        self.assertFalse((self.client.attempt / "accepted").exists())
        self.client.recover_acceptance()
        self.assertEqual(self.visits, [("POST", BASE)])
        self.job.update(processing_status="ended",
                        request_counts=dict(processing=0, succeeded=1800,
                                            errored=0, canceled=0, expired=0))
        with patch.object(self.client, "transport",
                          side_effect=[(200, _encode(self.job)), (200, b'{"custom_id":"0"}')]):
            with self.assertRaises(TransportHold):
                self.client.poll_once()
        self.assertFalse((self.client.attempt / "results").exists())
        self.assertTrue((self.client.attempt / "terminal").exists())
        self.assertEqual(len(list(self.client.attempt.glob("unreconciled-*"))), 1)
        self.client.read_results()
        self.client.read_results()
        self.assertEqual(self.visits, [("POST", BASE), ("GET", BASE + "/msgbatch_stub/results")])
        self.assertTrue((self.client.attempt / "receipt").exists())
        with self.assertRaises(FileExistsError):
            self.client.submit_once()

    def test_count_error_no_retry(self):
        with patch.object(self.client, "transport", return_value=(429, None)) as fake:
            with self.assertRaises(TransportHold):
                self.client.measure_one(0)
            with self.assertRaises(FileExistsError):
                self.client.measure_one(0)
            fake.assert_called_once()
        self.assertFalse(self.client.attempt.exists())
