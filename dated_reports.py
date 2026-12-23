"""CV2. Demonstrate what the baseline does and does not detect about a range."""
import csv
from itertools import combinations
from pathlib import Path

from compare import compare, minute, read_mentions

LEDGER = Path(__file__).parent / "studies" / "dated-reports" / "passages.csv"
LIMITS = (0, 1, 5, 10)


def ledger(path=LEDGER):
    with path.open(encoding="utf-8", newline="") as handle:
        records = list(csv.DictReader(handle))
    if not records or any(None in row or not all(row.values()) for row in records):
        raise ValueError("Invalid source record")
    by_id = {row["id"]: row for row in records}
    if len(by_id) != len(records):
        raise ValueError("Duplicate source record")
    return by_id


def window_hits(rows, place, start, end):
    a, b = minute(start), minute(end)
    if b < a:
        raise ValueError("Only same-day intervals are eligible")
    return [r["mention_id"] for r in rows if r["place"] == place
            and a <= minute(r["clock_hm"]) <= b]


def endpoint_stress(rows):
    """Deliberately misuse October bounds as points. Never write them to the seed."""
    if any(r["mention_id"] in ("X01", "X03") for r in rows):
        raise ValueError("Reserved stress-test label")
    fake = [dict(mention_id=key, place="Yevpatoria", clock_hm=hm,
                 source_id="synthetic", source_family="synthetic")
            for key, hm in (("X01", "01:00"), ("X03", "03:00"))]
    return list(rows) + fake


def eligible(rows):
    return sum(a["place"] != b["place"] for a, b in combinations(rows, 2))


def main():
    records = ledger()
    print("CV2 | %d passages | no added historical events" % len(records))
    print("Y02:", records["Y02"]["date_in_text"], records["Y02"]["printed_time_or_phrase"])
    seed = read_mentions()
    stress = endpoint_stress(seed)
    print("Clock-only overlap in Yevpatoria:", window_hits(seed, "Yevpatoria", "01:00", "03:00"))
    print("Eligible cross-place pairs (seed, invalid stress):", eligible(seed), eligible(stress))
    for t in LIMITS:
        old, new = set(compare(seed, t)), set(compare(stress, t))
        print(f"t={t:2} | seed {len(old)} | invalid stress {len(new)} | changed {sorted(old ^ new)}")
    first = min((gap, a, b) for a, b, gap, _ in compare(stress, 1439) if b in ("X01", "X03"))
    print("First extra pair in invalid stress (gap in minutes, IDs):", first)
    print("S07 nominal change in displayed minutes:", minute("22:40") - minute("23:00"))
    print("No correction to the underlying accounts has been applied.")


if __name__ == "__main__":
    main()
