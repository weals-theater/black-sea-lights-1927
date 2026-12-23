"""Find prior mentions of clock labels in published Black Sea Lights CSVs."""
import argparse
import csv
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[4]

# Search only public, reviewed paths. Leave private and withheld material alone.
# Path, row ID, source, page, date, scope or context, original time field.
REGISTERS = (
    ("data/mentions.csv", "mention_id", "source_id", "locator", None,
     "place", "clock_hm"),
    ("studies/clock-variants/witnesses.csv", "source_id", None, "page",
     "observation_date_raw", "description_summary", "time_raw"),
    ("studies/clock-variants/variants.csv", "id", "publication", "locator",
     "date_as_given_english", "scope", "reading_as_given"),
    ("studies/dated-reports/passages.csv", "id", "source", "locator",
     "date_in_text", "type", "printed_time_or_phrase"),
)
LABEL = re.compile(
    r"(?<![\d.:])([01]?\d|2[0-3])\s*(?:[.:]|ч(?:аса|асов)?\.?(?:\s+и)?|год\.?)\s*"
    r"([0-5]\d)(?!\d|[.:]\d)(?:\s*([ap])\.?m\.?)?", re.IGNORECASE
)


def labels(text):
    """Read explicit hours and minutes, including endpoints. Preserve the input."""
    for hour, minute, suffix in LABEL.findall(text):
        h = int(hour)
        if suffix:
            if not 1 <= h <= 12:
                continue
            h = h % 12 + (12 if suffix.lower() == "p" else 0)
        yield f"{h:02}:{minute}"


def search(wanted):
    for path, key, source, locator, date, context, raw in REGISTERS:
        with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                if wanted.intersection(labels(row[raw])):
                    notes = [row[field] for field in ("date_scope", "status", "reading_note")
                             if row.get(field)]
                    yield (path, row[key], row.get(source, ""), row[locator],
                           row.get(date, "date not recorded in register"), *notes,
                           row[context], row[raw])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("times", nargs="+", help="One or more HH:MM labels")
    args = parser.parse_args()
    for value in args.times:
        if not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", value):
            parser.error(f"Expected HH:MM, received {value!r}")
    print("Candidate rows only. Check dates, intervals, OCR and shared sources.")
    hits = list(search(set(args.times)))
    for hit in hits:
        print(" | ".join(field for field in hit if field))
    if not hits:
        print("No explicit match in the four registers. Check prose and open work.")


if __name__ == "__main__":
    # Keep multilingual labels intact when piped to a file on older systems.
    sys.stdout.reconfigure(encoding="utf-8")
    main()
