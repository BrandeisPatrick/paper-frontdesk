"""Generated counters only. The software tests make no API calls."""

from decimal import Decimal as D
from hashlib import sha256
import json
import unittest

from .anthropic import Evidence
from .guard import FIRST_BATCH, OUTPUT_LIMIT, freeze, reconcile, reserve, stress_price
from .price import MODELS, SIZE, quote


class Guard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [Evidence(f"{i:032x}", str(i), "h", "r", "t", "a")
                    for i in range(SIZE)]
        cls.nonce = "2" * 32
        cls.manifest = freeze(cls.rows, cls.nonce)
        cls.fp = cls.manifest.fingerprint
        cls.counts = [(k, 2000) for k, _, _ in cls.manifest.entries]

    def price(self, data=None, fp=None, billed=D("0.0007393"), pending=D(0), fees=D(0)):
        return reserve(self.rows, self.nonce, fp or self.fp,
                       self.counts if data is None else data, incurred=billed,
                       outstanding=pending, fees=fees)

    def test_bytes_and_cap(self):
        self.assertEqual(sha256(self.manifest.payload).hexdigest(), self.fp)
        self.assertEqual(freeze(self.rows[::-1], self.nonce).fingerprint, self.fp)
        requests = json.loads(self.manifest.payload)["requests"]
        self.assertEqual(len(requests), 1800)
        self.assertEqual({r["params"]["max_tokens"] for r in requests}, {OUTPUT_LIMIT})
        self.assertEqual({r["params"]["model"] for r in requests}, set(MODELS))
        self.assertEqual(self.price().stress, stress_price(self.manifest))
        self.assertEqual(self.price().remaining_after_reservation, D("37.3992607"))
        self.assertEqual(self.price().reserve, FIRST_BATCH)
        self.assertEqual(self.price().measured_with_margin,
                         sum(quote([3024] * 3, OUTPUT_LIMIT, batch=True)))

    def test_limit_equality_and_prior_liabilities(self):
        self.assertEqual(self.price(billed=D("37.30"), pending=D(".10"))
                         .remaining_after_reservation, 0)
        for change in (dict(billed=D("37.4000001")), dict(pending=D("37.4")),
                       dict(fees=D(9)), dict(billed=D(-1)), dict(pending=D("NaN"))):
            with self.assertRaises(ValueError):
                self.price(**change)

    def test_bad_counts_and_edited_payload(self):
        k, _ = self.counts[0]
        for data in (self.counts[:-1], self.counts + [self.counts[2]],
                     [(k, False)] + self.counts[1:], [(k, -1)] + self.counts[1:],
                     [(k, 20000) for k, _ in self.counts]):
            with self.assertRaises(ValueError):
                self.price(data=data)
        with self.assertRaises(ValueError):
            self.price(fp="0" * 64)

    def replies(self):
        for i, (k, m, _) in enumerate(self.manifest.entries):
            msg = dict(id=str(i), model=m, role="assistant", stop_reason="end_turn",
                       content=[dict(type="text", text='{"flag":true}')],
                       usage=dict(input_tokens=1000, output_tokens=31))
            yield {"custom_id": k, "result": {"type": "succeeded", "message": msg}}

    def test_meter_reconciliation_without_keys(self):
        costs = reconcile(self.rows, self.nonce, self.fp, reversed(list(self.replies())))
        self.assertEqual(list(costs.values()), list(quote((1000,) * 3, 31, batch=True)))
        for updates in (dict(input_tokens=0), dict(output_tokens=513),
                        dict(cache_creation_input_tokens=1), dict(output_tokens=None),
                        dict(server_tool_use={"web_search_requests": 1})):
            responses = list(self.replies())
            responses[0]["result"]["message"]["usage"].update(updates)
            with self.assertRaises(ValueError):
                reconcile(self.rows, self.nonce, self.fp, responses)

    def test_incomplete_or_duplicate_results(self):
        replies = list(self.replies())
        for data in (replies[1:], replies[:-1] + [replies[0]]):
            with self.assertRaises(ValueError):
                reconcile(self.rows, self.nonce, self.fp, data)
        replies[0]["result"]["message"]["stop_reason"] = "max_tokens"
        with self.assertRaises(ValueError):
            reconcile(self.rows, self.nonce, self.fp, replies)
