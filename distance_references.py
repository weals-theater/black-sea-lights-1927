"""CV4. Compare published units and city-to-cape proxies. No historical fix."""
from argparse import ArgumentParser
from math import asin, cos, radians, sin, sqrt
from pathlib import Path
import re

EARTH_KM = 6371.0
CAPE = (44.84018, 33.55432)
CITY = {"UNGEGN": (44.6, 33.53333333), "Mapcarta": (44.6054, 33.5221)}
UNITS_KM = {"international nautical mile": 1.852, "international mile": 1.609344}
# Russian search strings for an optional check of the original chapter OCR.
STEMS = ("лукул", "маяк", "вспыш", "полос", "плам", "огнен", "миль", "милях",
         "светя", "огня", "1927")


def arc_km(start, end):
    p, x = map(radians, start)
    q, y = map(radians, end)
    h = sin((p - q) / 2)**2 + cos(p) * cos(q) * sin((x - y) / 2)**2
    return 2 * EARTH_KM * asin(sqrt(min(1, h)))


def chapter_counts(raw):
    text = re.sub(r"[-¬]\s+", "", raw.casefold())
    text = " ".join(text.split())
    if "глава vii" not in text or "глава viii" in text or "1927" not in text:
        raise ValueError("Supply only the chapter VII text, including the heading")
    return {s: text.count(s) for s in STEMS}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--chapter", type=Path, help="Local UTF-8 chapter VII OCR only")
    args = parser.parse_args()
    for name, scale in UNITS_KM.items():
        print(f"30 × {name} = {30 * scale:.5f} km")
    for source, point in CITY.items():
        d = arc_km(point, CAPE)
        print(f"{source} city to cape proxy: {d:.2f} km")
        for target in (50, 55, 60):
            print(f"  To reach {target} km, total displacement >= {abs(target-d):.2f} km"
                  " (rounded)")
    if args.chapter:
        print("Literal occurrences only. Check images even after zero hits.")
        print(chapter_counts(args.chapter.read_text(encoding="utf-8")))


if __name__ == "__main__":
    main()
