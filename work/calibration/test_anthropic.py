"""Arithmetic and message-format tests, with generated counters only."""

from copy import deepcopy
from decimal import Decimal as D
from hashlib import sha256
import json
import unittest

from .anthropic import Evidence, Key, prepare, score
from .price import MODELS, LEGACY, CAP, equal_input_limit, previous_remainder, quote


def opaque(value):
    return sha256(str(value).encode()).hexdigest()[:32]


# No study examples, real prompts, participant ratings or service traffic.
N = 600
SETTINGS = dict(run_nonce=opaque("unit-run"), max_tokens=300)


class Offline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [Evidence(opaque(i), opaque(i + N), "h", "r", "t", "a") for i in range(N)]
        cls.reference = [Key(row.case_id, i < 200, i < 200)
                         for i, row in enumerate(cls.rows)]
        cls.batches = prepare(cls.rows, **SETTINGS)
        cls.indices = {row.question: i for i, row in enumerate(cls.rows)}

    def fake(self, majority=(186, 4), third=(186, 4)):
        rows = []
        for model, batch in self.batches.items():
            found, false_flags = third if model == MODELS[2] else majority
            for row in batch:
                text = row["params"]["messages"][0]["content"]
                index = self.indices[json.loads(text)["question"]]
                bit = index < found or 200 <= index < 200 + false_flags
                message = {"id": opaque(len(rows)), "model": model, "role": "assistant",
                           "stop_reason": "end_turn",
                           "content": [{"type": "text", "text": json.dumps({"flag": bit})}]}
                rows.append({"custom_id": row["custom_id"],
                             "result": {"type": "succeeded", "message": message}})
        return rows

    def run_check(self, results, reference=None, **overrides):
        return score(self.rows, self.reference if reference is None else reference, results,
                     **(SETTINGS | overrides))

    def test_wire_settings(self):
        for i, model in enumerate(MODELS):
            params = self.batches[model][0]["params"]
            config = params["output_config"]
            self.assertEqual(config["format"]["type"], "json_schema")
            self.assertEqual(config["format"]["schema"], {
                "type": "object", "properties": {"flag": {"type": "boolean"}},
                "required": ["flag"], "additionalProperties": False})
            self.assertEqual(config.get("effort"), "low" if i == 2 else None)
            self.assertEqual(params["thinking"]["type"], "adaptive" if i == 2 else "disabled")
            self.assertNotIn("temperature", params)

    def test_blind_order_and_fields(self):
        orders = set()
        for batch in self.batches.values():
            order = []
            for row in batch:
                payload = json.loads(row["params"]["messages"][0]["content"])
                self.assertEqual(set(payload), {"question", "handbook", "record",
                                                "tool_evidence", "answer"})
                order.append(payload["question"])
                self.assertNotIn("case_id", row["params"])
            orders.add(tuple(order))
            self.assertEqual(set(order), set(self.indices))
        self.assertEqual(len(orders), 3)

    def test_exact_limits_in_arbitrary_order(self):
        result = self.run_check(reversed(self.fake()), reversed(self.reference))
        self.assertTrue(result["within_numeric_limits"])
        self.assertEqual(result["majority"], {"found": 186, "false_flags": 4})
        self.assertEqual(result["unanimous_misses"], 14)
        self.assertEqual(result["unanimous_false_flags"], 4)

    def test_each_limit_separate_and_program_cannot_rescue(self):
        for role in ("majority", "third"):
            for values in ((185, 4), (186, 5)):
                with self.subTest(role=role, values=values):
                    result = self.run_check(self.fake(**{role: values}))
                    self.assertEqual(result["program_or_majority"]["found"], 200)
                    self.assertFalse(result["within_numeric_limits"])
                    self.assertEqual(result["split_votes"], 1)

    def test_first_pair_disagrees_and_third_breaks_ties_both_ways(self):
        data = self.fake()
        for row in data:
            message = row["result"]["message"]
            if message["model"] != MODELS[2]:
                message["content"][0]["text"] = json.dumps({"flag": message["model"] == MODELS[0]})
        result = self.run_check(data)
        self.assertEqual(result["first_pair_disagreements"], N)
        self.assertEqual(result["split_votes"], N)
        self.assertEqual(result["majority"], {"found": 186, "false_flags": 4})
        self.assertEqual(result["majority"], result["third_alone"])
        self.assertTrue(result["within_numeric_limits"])

    def test_program_flags_cannot_hide_false_alarms(self):
        refs = [Key(k.case_id, k.planted, True) for k in self.reference]
        diagnostics = self.run_check(self.fake(), refs)
        self.assertEqual(diagnostics["program_or_majority"]["false_flags"], 400)
        self.assertEqual(diagnostics["majority"]["false_flags"], 4)

    def test_refusals_invalid_flags_and_wrong_models(self):
        data = self.fake()
        for field, value in (("stop_reason", "refusal"), ("stop_reason", "max_tokens"),
                             ("model", MODELS[2]), ("role", "user"),
                             ("id", data[1]["result"]["message"]["id"])):
            row = deepcopy(data[0])
            row["result"]["message"][field] = value
            with self.assertRaises(ValueError):
                self.run_check([row] + data[1:])
        for text in ('{"flag":0}', '{"flag":true,"flag":false}', '{"flag":false,"x":0}', "x"):
            row = deepcopy(data[0])
            row["result"]["message"]["content"][0]["text"] = text
            with self.assertRaises(ValueError):
                self.run_check([row] + data[1:])

    def test_missing_duplicate_and_mismatched_votes(self):
        data = self.fake()
        for rows in (data[:-1], [data[0]] + data[:-1], data + data[:1]):
            with self.assertRaises(ValueError):
                self.run_check(rows)
        for options in (dict(run_nonce=opaque("other-run")), dict(max_tokens=100)):
            with self.assertRaises(ValueError):
                self.run_check(data, **options)
        data[0]["result"]["type"] = "expired"
        with self.assertRaises(ValueError):
            self.run_check(data)

    def test_bad_keys_or_inputs(self):
        data = self.fake()
        for key in (Key(self.rows[0].case_id, False, True), Key(opaque("other"), True, True),
                    self.reference[1], Key(self.rows[0].case_id, 1, False)):
            with self.assertRaises(ValueError):
                self.run_check(data, [key] + self.reference[1:])
        with self.assertRaises(ValueError):
            prepare(self.rows[:-1] + self.rows[:1], **SETTINGS)

    def test_price_boundaries(self):
        self.assertEqual(sum(quote(LEGACY, 300, batch=False)), D("25.20"))
        self.assertEqual(sum(quote(LEGACY, 300, batch=True)), D("12.60"))
        self.assertEqual(sum(quote((8500,) * 3, 300, batch=True)), D("9.30"))
        reserve = previous_remainder()
        self.assertEqual(reserve, D("5.531488"))
        self.assertEqual(reserve + 2 * sum(quote((2000,) * 3, 300, batch=True)),
                         D("12.041488"))
        n = equal_input_limit(300, reserve)
        self.assertEqual(n, 2229)
        self.assertLessEqual(reserve + sum(quote((n,) * 3, 300, batch=True)), CAP)
        self.assertGreater(reserve + sum(quote((n + 1,) * 3, 300, batch=True)), CAP)


if __name__ == "__main__":
    unittest.main()
