"""Unit tests for the shoulder-check measures in corners/11_scanning.py.

python -m unittest discover tests
"""

import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "corners"))
sys.path.insert(0, str(ROOT / "pipeline"))
from steps import load_step

scanning = load_step("11_scanning.py")

IN, OUT = 30.0, 150.0  # chest-to-man angles: in view, out of view


class Scan(unittest.TestCase):
    def test_runs(self):
        self.assertEqual(scanning.runs([0, 1, 1, 0, 1]), [(1, 2), (4, 1)])

    def test_never_looks(self):
        r = scanning.scan([OUT] * 50)
        self.assertEqual((r["seen_share"], r["checks"], r["last_seen_s"]), (0.0, 0, np.inf))

    def test_one_check_then_turns_away(self):
        a = [OUT] * 20 + [IN] * 5 + [OUT] * 25  # in view for frames 20 to 24, strike at frame 49
        r = scanning.scan(a)
        self.assertEqual(r["checks"], 1)
        self.assertAlmostEqual(r["seen_share"], 0.1)
        self.assertAlmostEqual(r["last_seen_s"], 25 / 25)

    def test_glimpse_too_short_is_not_a_check(self):
        self.assertEqual(scanning.scan([OUT] * 20 + [IN] * 2 + [OUT] * 28)["checks"], 0)

    def test_missing_pose_is_skipped(self):
        r = scanning.scan([np.nan] * 25 + [IN] * 25)
        self.assertEqual((r["valid"], r["seen_share"], r["checks"], r["last_seen_s"]), (25, 1.0, 0, 0.0))


if __name__ == "__main__":
    unittest.main()
