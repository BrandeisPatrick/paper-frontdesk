"""Only invented Boolean fixtures. No private inputs or providers."""
from dataclasses import replace
from itertools import product
from unittest import TestCase

from .sensitivity import Row, compare


def invented(misses=0, flags=0, defects=(0, 10), pivotal=True):
    # The third is initially flawless. The other two make the same errors
    # except on the two designated rows, where they can disagree.
    result = []
    for i in range(600):
        family, slot = divmod(i, 30)
        truth = slot < 10
        wrong = (family * 10 + slot < misses if truth else
                 family * 20 + slot - 10 < flags)
        vote = truth != wrong
        result.append(Row(i, family, truth, (vote, vote, truth)))
    for i, defect in zip(defects, ("basis", "correct")):
        r = result[i]
        a = r.planted != pivotal
        result[i] = replace(r, votes=(a, r.votes[1], r.planted), second_blank=defect)
    return result


class Proposal(TestCase):
    def test_best_exactly_on_limits(self):
        rows = invented(14, 4, defects=(34, 14))
        before = tuple(rows)
        out = compare(reversed(rows))
        self.assertEqual(tuple(rows), before)
        self.assertEqual(out["recorded"], (186, 4))
        self.assertEqual(out["scenarios"], [(185, 4), (185, 5), (186, 4), (186, 5)])
        self.assertEqual(out["combinations_meeting_all_four_limits"], 1)

    def test_worst_exactly_on_limits(self):
        out = compare(invented(13, 3, defects=(33, 13)))
        self.assertEqual(out["combinations_meeting_all_four_limits"], 4)
        self.assertIn((186, 4), out["scenarios"])

    def test_three_of_four_is_still_mixed(self):
        # Both disputed votes can move the same metric. Even a passing
        # recorded tally and three qualifying combinations are insufficient.
        for defects, counts in (
            ((570, 571), [(185, 3), (186, 3), (186, 3), (187, 3)]),
            ((590, 591), [(187, 3), (187, 4), (187, 4), (187, 5)]),
        ):
            with self.subTest(defects=defects):
                out = compare(invented(13, 3, defects=defects))
                self.assertEqual(out["recorded"], (187, 3))
                self.assertEqual(out["third"], (200, 0))
                self.assertEqual(out["scenarios"], counts)
                self.assertEqual(out["combinations_meeting_all_four_limits"], 3)

    def test_majority_failure_each_metric(self):
        for misses, flags in ((15, 0), (0, 5)):
            out = compare(invented(misses, flags, defects=(570, 599)))
            self.assertEqual(out["third"], (200, 0))
            self.assertEqual(out["combinations_meeting_all_four_limits"], 0)

    def test_third_cannot_be_rescued(self):
        for failures in (range(0, 15), range(200, 205), range(14)):
            rows = invented(pivotal=False)
            ordered = sorted(range(600), key=lambda i: not rows[i].planted)
            for j in failures:
                i = ordered[j]
                row = rows[i]
                rows[i] = replace(row, votes=(*row.votes[:2], not row.planted))
            out = compare(rows)
            self.assertEqual(out["recorded"], (200, 0))
            self.assertEqual(out["combinations_meeting_all_four_limits"],
                             4 if len(failures) == 14 else 0)

    def test_two_pivots_same_class(self):
        for pair, expected in [((570, 571), [(198, 0), (199, 0), (199, 0), (200, 0)]),
                               ((590, 591), [(200, 0), (200, 1), (200, 1), (200, 2)])]:
            self.assertEqual(compare(invented(defects=pair))["scenarios"], expected)

    def test_no_pivot(self):
        out = compare(invented(pivotal=False))
        self.assertEqual(out["scenarios"], [(200, 0)] * 4)

    def test_all_local_vote_patterns(self):
        # A separate oracle counts errors via the middle element of sorted votes.
        for bits in product((False, True), repeat=6):
            rows = invented(14, 4, defects=(34, 14))
            first, second = (34, 14)
            for i, v in [(first, bits[:3]), (second, bits[3:])]:
                rows[i] = replace(rows[i], votes=v)
            out = compare(rows)
            scenarios = []
            for b, c in product((True, False), repeat=2):
                missed = not sorted((bits[0], b, bits[2]))[1]
                flag = sorted((bits[3], c, bits[5]))[1]
                scenarios.append((186 - missed, 4 + flag))
            self.assertEqual(out["scenarios"], sorted(scenarios))
            self.assertEqual(out["third"], (199 + bits[2], int(bits[5])))
            recorded = (186 - (not sorted(bits[:3])[1]), 4 + sorted(bits[3:])[1])
            self.assertEqual(out["recorded"], recorded)
            self.assertEqual(out["combinations_meeting_all_four_limits"],
                             sum(f >= 186 and p <= 4 for f, p in scenarios))

    def test_third_exactly_on_both_limits(self):
        rows = invented(pivotal=False, defects=(570, 599))
        for i in (*range(10), *range(30, 34), *range(10, 14)):
            row = rows[i]
            rows[i] = replace(row, votes=(*row.votes[:2], not row.planted))
        out = compare(rows)
        self.assertEqual(out["recorded"], (200, 0))
        self.assertEqual(out["third"], (186, 4))
        self.assertEqual(out["combinations_meeting_all_four_limits"], 4)

    def test_corruption(self):
        rows = invented()
        for invalid in (rows[:-1], rows + rows[:1], [rows[1], *rows[1:]]):
            self.assertRaises(ValueError, compare, invalid)
        for changes in (dict(votes=(1, True, True)), dict(votes=(True, True)),
                        dict(votes=[True]*3), dict(planted=1), dict(family=True),
                        dict(family=1), dict(planted=False), dict(index=False),
                        dict(second_blank=None), dict(second_blank="correct"),
                        dict(second_blank="declared")):
            self.assertRaises(ValueError, compare, [replace(rows[0], **changes), *rows[1:]])
