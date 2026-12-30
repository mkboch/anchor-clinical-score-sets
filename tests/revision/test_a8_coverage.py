"""REVISION R1 tests: A8 coverage simulator agrees with the closed form at ICC = 1 (equal family sizes)."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "revision"))
import a8_coverage as A  # noqa: E402


class CoverageTests(unittest.TestCase):
    def test_icc1_matches_closed_form(self):
        sizes, pi, reps = [4] * 40, 0.05, 40000
        sim = A.simulate(sizes, pi, 1.0, reps, np.random.default_rng(1))
        two, up = A.closed_form_rho1(40, pi)
        se = (two * (1 - two) / reps) ** 0.5
        self.assertLess(abs(sim["case_two_sided"] - two), 4 * se + 1e-9)
        self.assertLess(abs(sim["case_upper"] - up), 4 * (up * (1 - up) / reps) ** 0.5 + 1e-9)

    def test_icc0_family_true_value(self):
        self.assertAlmostEqual(A.family_true(0.1, 0.0, [2, 2], False), 1 - 0.9 ** 2)
        self.assertAlmostEqual(A.family_true(0.1, 1.0, [2, 5], False), 0.1)

    def test_cp_known_values(self):
        lo, hi = A.cp_vec([0], 360.0)
        self.assertAlmostEqual(float(hi[0]), 0.0102, places=4)      # protocol: 0 events in 360 families -> 0.0102
        self.assertEqual(float(lo[0]), 0.0)


if __name__ == "__main__":
    unittest.main()
