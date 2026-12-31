"""In-memory checks of public control totals and rejection of invalid input roots."""
from decimal import Decimal as D
from io import BytesIO
from hashlib import sha256
from pathlib import Path
import tarfile
from tempfile import TemporaryDirectory
from unittest import TestCase

from .price import MODELS
from .verify_hold import RAW, _archive_members, _private_index, _verify_reports


class Verification(TestCase):
    def setUp(self):
        self.reports = [
            (MODELS[0], {}, 1982294, 79578, D("0.11900920"), RAW[0]),
            (MODELS[1], {("basis",): 1, ("correct",): 1},
             1420975, 75391, D("0.89896500"), RAW[1]),
            (MODELS[2], {}, 1782494, 33421, D("1.94959900"), RAW[2]),
        ]

    def test_expected_audit_is_side_effect_free(self):
        self.assertIsNone(_verify_reports(tuple(self.reports)))

    def test_incomplete_or_reordered(self):
        for bad in (self.reports[:2], self.reports + self.reports[:1],
                    self.reports[::-1], self.reports[:1] * 3):
            self.assertRaises(ValueError, _verify_reports, bad)

    def test_exact_anomalies_only(self):
        for defects in ({}, {("basis",): 2}, {("basis", "correct"): 1},
                        {("basis",): 1, ("declared",): 1},
                        {("basis",): 1, ("correct",): 2}):
            rows = [list(row) for row in self.reports]
            rows[1][1] = defects
            self.assertRaises(ValueError, _verify_reports, rows)

    def test_wrong_digest_usage_or_role(self):
        for i in range(3):
            for field, replacement in ((0, "other"), (2, 1), (3, 1),
                                       (4, self.reports[i][4] + D("0.00000001")),
                                       (5, "0" * 64)):
                rows = [list(row) for row in self.reports]
                rows[i][field] = replacement
                self.assertRaises(ValueError, _verify_reports, rows)

    def test_archive_must_match_index_exactly(self):
        def make(names):
            buf = BytesIO()
            with tarfile.open(fileobj=buf, mode="w:gz") as archive:
                for name in names:
                    info = tarfile.TarInfo(name)
                    info.size = 1
                    archive.addfile(info, BytesIO(b"x"))
            return buf.getvalue()
        members = {name: sha256(b"x").hexdigest() for name in ("a", "b")}
        self.assertIsNone(_archive_members(make(["b", "a"]), members))
        for names in (["a"], ["a", "b", "b"], ["a", "b", "c"], ["a", "../b"]):
            self.assertRaises(ValueError, _archive_members, make(names), members)
        self.assertRaises(ValueError, _archive_members, make(["a", "b"]),
                          {**members, "b": "0"*64})

    def test_invented_index_rejected_before_paths_are_used(self):
        with TemporaryDirectory() as d:
            p = Path(d).resolve()
            archive = p / "r02-hold"
            archive.mkdir()
            index = archive / "index.sha256"
            index.write_text("not a trusted index")
            (archive / "private.tar.gz").write_bytes(b"fixture")
            with self.assertRaisesRegex(ValueError, "record changed"):
                _private_index(p)
            p.chmod(0o755)
            with self.assertRaisesRegex(ValueError, "private directory"):
                _private_index(p)
