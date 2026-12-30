"""Offline safeguards for the cost memo. The earlier model is kept intact."""

from contextlib import redirect_stdout
import io
from pathlib import Path
import runpy
import unittest

from .route_prices import SCENARIOS, D, explorer, gpu_costs, show, two_readers


class CostArithmetic(unittest.TestCase):
    def test_prior_workload_is_reproduced(self):
        with redirect_stdout(io.StringIO()):
            legacy = runpy.run_path(str(Path(__file__).with_name("checkpoints_cost.py")))
        old = SCENARIOS[0].costs()
        early, main, extra = gpu_costs()
        for value, previous in (
            (old["early"], legacy["T"][0][1]),
            (old["main"], legacy["T"][1][1]),
            (old["with_mix"] - old["early"], legacy["ph"]),
            (old["with_repair"] - old["early"], legacy["two"](600)),
            (early, legacy["T"][0][0]),
            (main, legacy["T"][1][0]),
            (extra, legacy["gh"]),
        ):
            self.assertAlmostEqual(float(value), previous, places=10)

    def test_separate_caps_before_rounding(self):
        direct = SCENARIOS[1].costs()
        self.assertGreater(direct["early"], D(9))
        self.assertLess(direct["early"] + gpu_costs()[0], D(20))
        self.assertGreater(direct["main"], D(14))

    def test_repeating_calibration_a_needs_all_three_judges(self):
        batch = SCENARIOS[3].costs()
        self.assertEqual(batch["with_a_repeat"] - batch["with_repair"], D(".936"))
        self.assertEqual(show(batch["with_a_repeat"]), "9.11")
        self.assertEqual(show(batch["with_mix_a"]), "10.06")
        self.assertGreater(batch["with_a_repeat"], D(9))

    def test_reader_allowance_is_replaced(self):
        self.assertEqual(two_readers(0, 0, 0)[1], D("5.020208"))
        self.assertEqual(show(two_readers(1904, 8500, 300)[1]), "7.73")
        self.assertEqual(show(two_readers(1904, 15000, 300)[1]), "9.56")

    def test_main_scope(self):
        batch = SCENARIOS[3].costs()
        self.assertEqual(show(batch["with_extra_panel"]), "23.37")
        self.assertEqual(show(batch["main"] + min(explorer(0).values())), "16.51")
        self.assertGreater(batch["main"] + min(explorer(0).values()), D(14))

    def test_no_negative_costs(self):
        for f, args in ((two_readers, (-1, 0, 0)), (explorer, (-1,)), (gpu_costs, (0,))):
            with self.assertRaises(ValueError):
                f(*args)


if __name__ == "__main__":
    unittest.main()
