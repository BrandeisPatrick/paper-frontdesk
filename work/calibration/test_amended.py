"""Fictional data only. No study evidence, private path or service access."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from . import amended as a
from .anthropic import Evidence, _rows
from .capture import _decode, _encode, _hash
from .guard import OUTPUT_LIMIT
from .price import MODELS
from .test_repair import reply, SIMPLE, STRUCTURED
from .test_sensitivity import invented


def lines(rows):
    return b"\n".join(map(_encode, rows))


class Adapter(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = [Evidence(f"{i:032x}", str(i), "X", "Y", "Z", "A") for i in range(600)]
        cls.nonce = "2" * 32
        cls.keys, cls.groups = [], []
        requests = [[], [], []]
        for cid, request in _rows(cls.cases, cls.nonce, OUTPUT_LIMIT, repair=True):
            i = int(cid, 16)
            family, slot = divmod(i, 30)
            planted = slot < 10
            j = MODELS.index(request["params"]["model"])
            text = STRUCTURED if j < 2 else SIMPLE
            if j == 1 and i == 0:
                text = text.replace('"A"', '""')
            if j == 1 and i == 10:
                text = text.replace('"2"', '" "')
            if planted:
                text = text.replace("false", "true")
            requests[j].append(dict(custom_id=request["custom_id"], result=reply(j, text, i)))
            if j == 0:
                cls.keys.append(dict(case_id=cid, planted=planted,
                                     program_flag=planted and (family < 8 or family in (9, 11, 19))))
                cls.groups.append(dict(case_id=cid, family=family, desk=slot//10, cell=slot%10,
                                       style=slot%3, planted=planted))
        cls.bodies = [lines(group[::-1] if j % 2 else group[5:]+group[:5])
                      for j, group in enumerate(requests)]
        cls.bound = a._bind(cls.cases, cls.nonce, cls.bodies)

    def test_unordered_join_and_diagnostics(self):
        rows, flags = a._join(self.bound, lines(self.keys[::-1]), lines(self.groups))
        report = a._describe(rows, flags)
        self.assertEqual(report["recorded"], dict(n=(200, 400), panel=(200, 0), third=(200, 0)))
        self.assertEqual(report["single"], [(200, 0)] * 3)
        self.assertEqual(report["sensitivity"]["scenarios"], [(200, 0)] * 4)
        self.assertEqual(report["action_claims"]["n"], (60, 120))
        self.assertEqual(report["other_claims"]["n"], (140, 280))
        self.assertEqual(report["split_votes"], 0)
        self.assertEqual(report["program_or_panel"], (200, 0))
        self.assertEqual(report["disposition"], "qualify_amended_2a")
        self.assertAlmostEqual(report["nominal_95"]["panel"][0][0], 0.98115, places=5)
        self.assertNotIn(self.cases[0].case_id, str(report))

    def test_mixed_stop_and_diagnostics(self):
        for missed, flags, decision in [(13, 3, "hold"), (15, 0, "stop"), (0, 5, "stop")]:
            samples = invented(missed, flags, defects=(570, 571))
            result = a._describe(samples, {r.index for r in samples
                                           if r.family in a.NUMERIC and r.planted})
            self.assertEqual(result["disposition"], decision)
            self.assertEqual(result["first_pair_errors"], (missed, flags))
            self.assertEqual(result["unanimous_errors"], (0, 0))
            self.assertEqual(result["program_or_panel"], (200, flags))
            self.assertEqual(result["first_pair_disagreements"], 2)
            self.assertEqual(result["split_votes"], missed + flags + 2)

    def test_other_defects_rejected(self):
        for before, after in [('"A"', '" "'), ('"2"', '""'), ('"9"', '" "'),
                              ('"A"', 'null'), ('false', '1'),
                              ('"A"', '"","extra":""'), ('"A"', '"","basis":"X"')]:
            self.assertRaises(ValueError, a._read_vote, reply(1, STRUCTURED.replace(before, after)), 1)
        empty = STRUCTURED.replace('"A"', '""')
        self.assertRaises(ValueError, a._read_vote, reply(0, empty), 0)
        self.assertRaises(ValueError, a._read_vote, reply(1, empty, stop="max_tokens"), 1)
        self.assertRaises(ValueError, a._read_vote, reply(1, empty.replace('"2"', '" "')), 1)

    def test_wrong_role_count_or_nonce(self):
        for bad in [self.bodies[:2], self.bodies[::-1], [b"", *self.bodies[1:]]]:
            self.assertRaises(ValueError, a._bind, self.cases, self.nonce, bad)
        self.assertRaises(ValueError, a._bind, self.cases, "9" * 32, self.bodies)

    def test_duplicate_request_message_or_extra_blank(self):
        for failure in ("request", "message", "blank"):
            data = list(map(_decode, self.bodies[1].splitlines()))
            if failure == "request":
                data[0] = data[1]
            if failure == "message":
                data[0]["result"]["message"]["id"] = data[1]["result"]["message"]["id"]
            if failure == "blank":
                data[0]["result"]["message"]["content"][0]["text"] = STRUCTURED.replace('"A"', '""')
            self.assertRaises(ValueError, a._bind, self.cases, self.nonce,
                              [self.bodies[0], lines(data), self.bodies[2]])

    def test_reference_corruption(self):
        for key in [dict(planted=1), dict(program_flag=False), dict(case_id=self.keys[1]["case_id"])]:
            bad = [dict(self.keys[0], **key), *self.keys[1:]]
            self.assertRaises(ValueError, a._join, self.bound, lines(bad), lines(self.groups))
        for change in [dict(desk=1), dict(family=True), dict(cell=1), dict(planted=False)]:
            bad = [dict(self.groups[0], **change), *self.groups[1:]]
            self.assertRaises(ValueError, a._join, self.bound, lines(self.keys), lines(bad))

    def test_preflight_failure_never_loads_key(self):
        with TemporaryDirectory() as folder, patch.object(a, "_references") as loader:
            self.assertRaises(ValueError, a.readback, Path(folder).resolve())
            loader.assert_not_called()

    def test_untrusted_reference_never_scores(self):
        with patch.object(a, "_preflight", return_value=self.bound), patch.object(a, "_describe") as score:
            with patch.object(a, "_references", return_value=(lines(self.keys[:-1]), lines(self.groups))):
                self.assertRaises(ValueError, a.readback, None)
                score.assert_not_called()

    def test_commitments_and_fixed_paths(self):
        checkout = Path(a.__file__).resolve().parents[2]
        a._fixed(checkout / "plan", "ELIGIBILITY-20270101.md", a.RULE)
        source = (checkout / "work/calibration/ATTEMPT-02.md").read_text()
        for digest in [a.CHECKED, a.FAMILIES, a.EVIDENCE, a.DRAW, a.SETUP, a.SETUP_INDEX, *a.BODIES]:
            self.assertIn(digest, source)
        with TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            (root / "source").write_bytes(b"ok")
            (root / "link").symlink_to(root / "source")
            self.assertRaises(ValueError, a._fixed, root, "source", _hash(b"bad"))
            self.assertRaises(ValueError, a._fixed, root, "link", _hash(b"ok"))
