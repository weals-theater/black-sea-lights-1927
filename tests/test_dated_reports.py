import unittest
from copy import deepcopy

from compare import compare, read_mentions
from dated_reports import LIMITS, eligible, endpoint_stress, ledger, window_hits


class DatesAndRanges(unittest.TestCase):
    def test_distinguish_date_sources(self):
        notes = ledger()
        self.assertEqual(len(notes), 21)
        self.assertEqual(notes["Y02"]["date_in_text"], "October 1927")
        self.assertEqual(notes["Y09"]["date_scope"], "caption only")
        self.assertEqual(notes["Y10"]["date_in_text"], "unknown")
        self.assertEqual(notes["M01"]["printed_time_or_phrase"], "unknown")
        self.assertEqual(notes["M02"]["type"], "window")

    def test_not_an_event_join(self):
        rows = read_mentions()
        self.assertEqual(window_hits(rows, "Yevpatoria", "01:00", "03:00"), ["P08"])
        self.assertEqual(window_hits(rows, "Yevpatoria", "02:48", "02:48"), ["P08"])
        with self.assertRaises(ValueError):
            window_hits(rows, "Yevpatoria", "23:00", "01:00")

    def test_endpoint_contamination(self):
        rows = read_mentions()
        original = deepcopy(rows)
        stress = endpoint_stress(rows)
        self.assertEqual((eligible(rows), eligible(stress)), (26, 40))
        self.assertEqual(rows, original)
        for t in LIMITS + (16,):
            self.assertEqual(set(compare(rows, t)), set(compare(stress, t)))
        changes = set(compare(stress, 17)) - set(compare(rows, 17))
        self.assertEqual({item[:3] for item in changes}, {("P05", "X03", 17)})
        with self.assertRaises(ValueError):
            endpoint_stress(stress)
