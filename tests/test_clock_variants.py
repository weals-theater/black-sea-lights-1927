import unittest
from copy import deepcopy

from compare import read_mentions
from clock_variants import SCENARIOS, intervals, profiles, substitute


class ClockVariants(unittest.TestCase):
    def setUp(self):
        self.seed = read_mentions()

    def test_readme_cannot_distinguish_joint_change(self):
        before = profiles(self.seed)
        after = profiles(substitute(self.seed, "both"))
        self.assertEqual([i for i in range(11) if before[i] != after[i]], [8, 9])
        self.assertEqual(before[8] - after[8], {("P01", "P06")})
        self.assertEqual(after[9] - before[9], {("P02", "P07"), ("P03", "P06")})

    def test_one_site_breaks_first_match(self):
        for scenario in ("P02", "P06"):
            curve = profiles(substitute(self.seed, scenario))
            self.assertEqual(curve[0], {("P03", "P07")})
            self.assertEqual(curve[1], profiles(self.seed)[1])
        self.assertEqual(intervals(substitute(self.seed, "P02")), (9, 10))
        self.assertEqual(intervals(substitute(self.seed, "P06")), (10, 9))

    def test_intervals_and_isolation(self):
        original = deepcopy(self.seed)
        for scenario, edits in SCENARIOS.items():
            revised = substitute(self.seed, scenario)
            self.assertEqual({a["mention_id"] for a, b in zip(revised, original)
                              if a != b}, set(edits))
            revised[0]["place"] = "Changed"
            self.assertEqual(self.seed, original)
        self.assertEqual(intervals(self.seed), (10, 10))
        self.assertEqual(intervals(substitute(self.seed, "both")), (9, 9))

    def test_reject_wrong_input(self):
        with self.assertRaises(ValueError):
            substitute(self.seed, "unexpected")
        with self.assertRaises(ValueError):
            substitute(self.seed[:-1], "seed")
        with self.assertRaises(ValueError):
            substitute(self.seed + self.seed[:1], "both")
        self.seed[1]["clock_hm"] = "03:32"
        with self.assertRaises(ValueError):
            substitute(self.seed, "both")

    def test_synthetic_seconds_counterexample(self):
        # Seconds within hour 03, with truncation to the preceding minute.
        times = (31 * 60 + 50, 41 * 60 + 10)
        self.assertEqual([s // 60 for s in times], [31, 41])
        self.assertEqual([(s + 20) // 60 for s in times], [32, 41])
