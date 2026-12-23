import unittest
from copy import deepcopy

from clock_variants import profiles
from compare import read_mentions
from minute_lineage import common_length, scenarios, tokens


class MinuteLineage(unittest.TestCase):
    def test_hypothetical_edits_leave_the_seed_intact(self):
        rows = read_mentions()
        before = deepcopy(rows)
        cases = dict(scenarios(rows))
        self.assertEqual(rows, before)
        self.assertEqual(list(cases), ["Seed", "P04", "P02+P04", "P02+P04+P06"])
        for label, sample in cases.items():
            expected = deepcopy(before)
            for row in expected:
                key = row["mention_id"]
                if key in label.split("+"):
                    row["clock_hm"] = "00:43" if key == "P04" else "03:32"
            self.assertEqual(sample, expected)

    def test_pair_identities_at_each_tolerance(self):
        curves = {label: profiles(rows) for label, rows in scenarios(read_mentions())}
        base = curves["Seed"]
        self.assertEqual(curves["P04"], base)
        single = curves["P02+P04"]
        joint = curves["P02+P04+P06"]
        self.assertEqual(single[0], {("P03", "P07")})
        self.assertEqual(joint[0], {("P02", "P06"), ("P03", "P07")})
        self.assertEqual([i for i in range(11) if single[i] != base[i]], [0, 9])
        self.assertEqual([i for i in range(11) if joint[i] != base[i]], [8, 9])

    def test_reject_revised_cape_minute(self):
        rows = read_mentions()
        next(r for r in rows if r["mention_id"] == "P04")["clock_hm"] = "00:43"
        with self.assertRaises(ValueError):
            list(scenarios(rows))

    def test_order_repetition_and_punctuation(self):
        a = tokens("Об’єкт 50—60, 50")
        b = tokens("60 об'єкт 50")
        self.assertEqual(a, ["об'єкт", "50", "60", "50"])
        self.assertEqual(common_length(a, b), 2)
        self.assertEqual(common_length(b, a), 2)
        self.assertEqual(common_length(a, []), 0)
