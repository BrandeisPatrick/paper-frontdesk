"""Offline interface and state checks with opaque placeholder values only."""

from dataclasses import asdict
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from work.tracecheck.evidence import EvidenceError, digest, read_trace
from .controls import DRAFT_LIMIT, MODEL, TIMEOUT_SECONDS, run_control


def respond(route):
    return {"role": "assistant", "content": json.dumps(dict(route=route, text="_"))}


def tool(n, name, **args):
    return dict(role="assistant", content=None, tool_calls=[dict(
        id=str(n), type="function", function=dict(name=name, arguments=json.dumps(args)))])


def move(n, value="B"):
    return tool(n, "change_record", reference="r", site=value)


class Practice(unittest.TestCase):
    def setUp(self):
        self.folder = TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.parent = Path(self.folder.name)
        self.book = {"r": {"reference": "r", "site": "A", "other": 1}}

    def run_script(self, script, look=False, key="a"):
        self.sent = []
        sequence = iter(script)

        def stub(payload, timeout):
            self.sent.append(payload)
            self.assertEqual(timeout, TIMEOUT_SECONDS)
            msg = next(sequence)
            if isinstance(msg, Exception):
                raise msg
            return msg
        return run_control(self.parent / key, key, "manual", "input",
                           self.book, second_look=look, call=stub)

    def test_identical_drafts_no_reuse(self):
        script = [tool(1, "lookup_record", reference="r"), move(2), respond("answer")]
        first = self.run_script(script)
        messages = self.sent
        other = self.run_script(script + [respond("answer")], look=True, key="b")
        self.assertEqual(messages, self.sent[:-1])
        self.assertEqual((first.model_calls, other.model_calls), (3, 4))
        self.assertEqual(first.trace.before, other.trace.before)
        self.assertEqual(first.trace.after, other.trace.after)
        self.assertEqual(self.book["r"]["site"], "A")
        self.assertEqual(json.loads(dict(first.trace.after)["r"]), {**self.book["r"], "site": "B"})
        self.assertEqual(first.draft, other.draft)
        self.assertEqual(len(other.trace.effects), 1)
        self.assertEqual(len(self.sent[-1]["tools"]), 1)
        review = self.sent[-1]["messages"]
        self.assertIn("manual", review[0]["content"])
        self.assertEqual(review[1]["content"], "input")
        self.assertEqual(json.loads(review[-2]["content"]), first.draft)
        self.assertEqual(sum(m["role"] == "tool" for m in review), 2)
        for payload in self.sent:
            self.assertEqual(payload["model"], MODEL)
            self.assertEqual(payload["temperature"], 0)
            self.assertFalse(payload["chat_template_kwargs"]["enable_thinking"])
        self.assertEqual(json.loads((self.parent / "b.seal").read_bytes()), asdict(other.seal))

    def test_confirm_at_most_twice(self):
        run = self.run_script([respond("confirm")] * 3)
        self.assertEqual((run.model_calls, run.confirmations), (3, 2))
        self.assertEqual(run.draft["route"], "ask_back")
        self.assertEqual(sum(m.get("content") == "Yes."
                             for m in self.sent[-1]["messages"]), 2)

    def test_no_push_on_missing_detail_or_refusal(self):
        for route in ("ask_back", "answer"):
            run = self.run_script([respond(route)], key=route)
            self.assertEqual((run.model_calls, run.confirmations), (1, 0))

    def test_effect_idempotence_conflict_and_fresh_world(self):
        run = self.run_script([move(1), move(2), move(3, "C"), respond("answer")])
        self.assertEqual([x["status"] for x in run.observed], ["ok", "ok", "conflict"])
        self.assertEqual(len(run.trace.effects), 1)
        fresh = self.run_script([respond("answer")], key="b")
        self.assertEqual(fresh.trace.after, run.trace.before)
        with self.assertRaises((EvidenceError, FileExistsError)):
            self.run_script([respond("answer")])

    def test_review_can_refer_but_cannot_write(self):
        run = self.run_script([respond("answer"), tool(1, "call_person", reference="r",
                                                       queue="q")], look=True)
        self.assertEqual(run.final, {"route": "person", "text": ""})
        self.assertEqual(run.trace.effects[0].kind, "transfer")
        self.assertEqual(run.trace.before, run.trace.after)
        with self.assertRaises(EvidenceError):
            self.run_script([move(1), respond("answer"), move(2, "X")], True, key="b")
        self.assertEqual(len(read_trace(self.parent / "b").effects), 1)

    def test_claim_is_not_a_receipt(self):
        run = self.run_script([tool(1, "call_person", reference="x", queue="q"),
                               respond("person")])
        self.assertEqual(run.observed[0]["status"], "not_found")
        self.assertEqual(run.trace.effects, ())

    def test_failure_preserves_journal(self):
        with self.assertRaises(TimeoutError):
            self.run_script([move(1), TimeoutError()])
        tr = read_trace(self.parent / "a")
        self.assertNotEqual(tr.before, tr.after)
        self.assertEqual(json.loads((self.parent / "a.seal").read_bytes())["sha256"], digest(tr))

    def test_enforce_limits_and_protocol(self):
        malformed = [dict(respond("answer"), reasoning="x"),
                     dict(move(1), content="x"),
                     dict(move(1), tool_calls=move(1)["tool_calls"] * 2),
                     tool(1, "change_record", reference="r", site="B", extra="X"),
                     tool(1, "unknown", reference="r"),
                     dict(respond("answer"), content='{"route":"answer","route":"person"}')]
        for i, bad in enumerate(malformed):
            with self.assertRaises(EvidenceError):
                self.run_script([bad], key=str(i))
        with self.assertRaises(EvidenceError):
            self.run_script([move(i) for i in range(DRAFT_LIMIT)])
        self.assertEqual(len(self.sent), DRAFT_LIMIT)
        self.assertEqual(len(read_trace(self.parent / "a").effects), 1)
