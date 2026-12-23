from math import pi
import unittest

from distance_references import CAPE, CITY, EARTH_KM, arc_km, chapter_counts


class DistanceReferences(unittest.TestCase):
    def test_arc_units_and_symmetry(self):
        self.assertAlmostEqual(arc_km((0, 0), (0, 90)), pi * EARTH_KM / 2)
        self.assertEqual(arc_km(CAPE, CAPE), 0)
        for city in CITY.values():
            self.assertAlmostEqual(arc_km(city, CAPE), arc_km(CAPE, city))
            self.assertTrue(26 < arc_km(city, CAPE) < 27)

    def test_join_hyphenated_words(self):
        counts = chapter_counts("Глава VII 1927 МА-\nЯК лу¬\nкул")
        self.assertEqual((counts["маяк"], counts["лукул"]), (1, 1))

    def test_reject_wrong_chapter(self):
        for text in ("1927", "Глава VII 1927 Глава VIII", ""):
            with self.assertRaises(ValueError):
                chapter_counts(text)
