import unittest

from clock_basis import grid, matches, two_site_shifts
from clock_variants import substitute
from compare import compare, read_mentions


class BlockOffsets(unittest.TestCase):
    def setUp(self):
        self.seed = read_mentions()

    def test_translation_across_midnight_preserves_pair_ids(self):
        for gap in (0, 1, 5, 10):
            expected = {(a, b) for a, b, _, _ in compare(self.seed, gap)}
            for shift in (-120, 0, 60):
                self.assertEqual(expected, matches(self.seed, (shift,) * 3, gap))

    def test_does_not_wrap_days(self):
        self.assertFalse(matches(self.seed, (0, 1440, 0)))

    def test_identical_total_with_disjoint_pairs(self):
        self.assertEqual(grid(self.seed, 7, 0)[2], 0)
        self.assertEqual(grid(self.seed, 10, 0), (21, 24, 5, (
            8, -8, -6, {("P01", "P06"), ("P05", "P09")})))
        self.assertEqual(grid(self.seed, 10, 1)[:3], (63, 88, 43))

    def test_joint_edit_breaks_uniqueness(self):
        self.assertEqual(two_site_shifts(self.seed), [0])
        variant = substitute(self.seed, "both")
        self.assertEqual(two_site_shifts(variant), [-9, 0])
        self.assertEqual(grid(variant, 10, 0)[:3], (21, 39, 20))

    def test_invalid_settings(self):
        for shifts in ((0, 1), (0, 1.5, 0)):
            with self.assertRaises(ValueError):
                matches(self.seed, shifts)
        with self.assertRaises(ValueError):
            grid(self.seed, -1, 0)
        with self.assertRaises(ValueError):
            matches(self.seed, (0, 0, 0), -1)
