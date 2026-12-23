import csv
from pathlib import Path
import unittest

from compare import read_mentions

FOLDER = Path(__file__).resolve().parents[1] / "studies" / "clock-variants"


def register(name):
    with (FOLDER / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class Registers(unittest.TestCase):
    def test_p1928_crosswalk(self):
        records = register("witnesses.csv")
        index = {r["source_id"]: r for r in records}
        self.assertEqual(len(index), len(records))
        self.assertEqual(len(records), 17)
        for row in read_mentions():
            source = index["P1928-" + row["mention_id"]]
            self.assertEqual(row["place"], source["location_historical"])
            self.assertEqual(source["time_system"], "unknown")
            self.assertEqual(source["scan_checked"], "no")
            self.assertTrue(source["page"].startswith("col. 534"))
        self.assertIn("October", index["P1928-O5"]["observation_date_raw"])
        self.assertIn("З", index["P1928-P02"]["time_raw"])

    def test_no_silent_table_or_date_resolution(self):
        records = register("variants.csv")
        index = {r["id"]: r for r in records}
        self.assertEqual(len(index), len(records))
        self.assertEqual(len(records), 19)
        self.assertEqual(len({r["publication"] for r in records}), 14)
        for field in ("sevastopol_hm", "lukull_hm"):
            self.assertEqual(index["V13"][field], "unknown")
        self.assertEqual(index["V19"]["date_as_given_english"], "September 2, 1927")
        self.assertEqual(index["V17"]["date_as_given_english"], "September 12")
        self.assertEqual({r["publication"] for r in records if r["scan_checked"] == "yes"},
                         {"K2025"})
