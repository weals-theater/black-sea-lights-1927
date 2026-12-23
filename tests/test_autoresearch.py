"""Check the bundled lookup against the public registers and ambiguous cases."""
from pathlib import Path
import runpy
import subprocess
import sys
import unittest

SCRIPT = (Path(__file__).resolve().parents[1] / ".agents" / "skills"
          / "autoresearch" / "scripts" / "find_time.py")
lookup = runpy.run_path(str(SCRIPT))


class PriorMentions(unittest.TestCase):
    def test_multilingual_and_meridiem(self):
        read = lookup["labels"]
        self.assertEqual(list(read("1 ч. 40 м. / 1 год 40 хв / 01:40")), ["01:40"] * 3)
        self.assertEqual(list(read("3.31 p.m. / 12:05 a.m. / 12:10 pm")),
                         ["15:31", "00:05", "12:10"])
        self.assertEqual(list(read("2ч48мин, 3 часа 31 мин")), ["02:48", "03:31"])

    def test_no_guess_for_ocr_date_or_incomplete_hour(self):
        self.assertEqual(list(lookup["labels"]("Зч. 31 м. / 5 ч. утра / 12.09.1927")), [])

    def test_keep_interval_and_point_as_distinct_candidates(self):
        rows = {row[1]: row for row in lookup["search"]({"03:40"})}
        self.assertEqual(rows["V18"][-1], "3:40 am")
        self.assertEqual(rows["V16"][-2], "interval")
        self.assertEqual(rows["M02"][-2], "window")
        self.assertEqual(rows["M02"][-1], "3 год 30 хв — 3 год 40 хв")
        self.assertNotIn("V16", {row[1] for row in lookup["search"]({"03:35"})})

    def test_show_date_context_and_keep_only_one_row_per_interval(self):
        search = lookup["search"]
        self.assertIn("October", next(row for row in search({"03:00"}) if row[1] == "Y05"))
        matches = [row for row in search({"03:30", "03:40"}) if row[1] == "V16"]
        self.assertEqual(len(matches), 1)
        self.assertIn("12 September", matches[0])

    def test_cli_from_another_directory(self):
        def run(*args):
            return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=SCRIPT.parent,
                                  capture_output=True, text=True)
        result = run("01:40", "01:40")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count("P1928-C"), 1)
        self.assertIn("1 ч. 40 м.", result.stdout)
        self.assertIn("No explicit match", run("09:59").stdout)
        self.assertNotEqual(run("24:10").returncode, 0)
