"""Planning identities only. No study input, judge, labels, sampling or scorer."""
from fractions import Fraction as F
from itertools import product


def check():
    # A veto added with OR can only increase the set of flags. Count the
    # union explicitly, including enough overlap to exercise both boundaries.
    for panel, program in product(range(6), repeat=2):
        for common in range(min(panel, program) + 1):
            total = panel + program - common
            if not max(panel, program) <= total <= panel + program:
                raise ArithmeticError("inconsistent union")
    # Illustration only, conditional on all ten replies really being correct.
    # For equal marginal risks, nesting attains p and disjoint errors attain
    # min(1, n*p) here. Independence lies between them.
    risk = F(1, 100)
    repeats = 10
    lower, upper = risk, min(F(1), repeats * risk)
    independent = 1 - (1 - risk)**repeats
    if not lower < independent < upper:
        raise ArithmeticError("inconsistent dependence example")
    arms, groups, readers = 5 + 2, 150, 2
    per_arm = 640 + groups * (repeats - 1)
    calibration_reads = readers * (200 + 400)
    all_groups_reads = readers * arms * groups * repeats
    if (per_arm, calibration_reads, all_groups_reads) != (1990, 1200, 21000):
        raise ArithmeticError("unexpected scope")
    return dict(group_percent_bounds=(float(100*lower), float(100*upper)),
                independent_percent=round(float(100*independent), 4),
                fresh_reference_reads=calibration_reads,
                calibration_reader_hours_at_one_minute=calibration_reads // 60,
                scheduled_replies_all_seven_arms=per_arm * arms,
                full_group_review_reads=all_groups_reads,
                full_group_reader_hours_at_one_minute=all_groups_reads // 60)


if __name__ == "__main__":
    print(check())
