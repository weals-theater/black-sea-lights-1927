"""Reproduce ML1 on copies of the P1928 rows and optional local excerpts."""
import argparse
from pathlib import Path
import re

from clock_variants import display, profiles, substitute
from compare import read_mentions


def scenarios(rows):
    """Use CV1's seed checks and 03:32 scenarios, then vary the first cape label."""
    yield "Seed", substitute(rows, "seed")
    for case in ("seed", "P02", "both"):
        sample = substitute(rows, case)
        for row in sample:
            if row["mention_id"] == "P04":
                row["clock_hm"] = "00:43"
        edited = sorted(r["mention_id"] for r, old in zip(sample, rows) if r != old)
        yield "+".join(edited), sample


def tokens(paragraph):
    """Count words and digit runs after the line-break repairs in the study notes."""
    text = paragraph.lower().replace("’", "'").replace("ʼ", "'")
    return re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*|[0-9]+", text)


def common_length(left, right):
    """Length of the longest common subsequence, allowing gaps on both sides."""
    previous = [0] * (len(right) + 1)
    for word in left:
        current = [0]
        for j, other in enumerate(right):
            if word == other:
                current.append(previous[j] + 1)
            else:
                current.append(max(current[-1], previous[j + 1]))
        previous = current
    return previous[-1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paragraphs", type=Path, nargs=2, metavar=("S2021", "R2024"),
                        help="UTF-8 files with one manually selected paragraph each")
    args = parser.parse_args()
    print("ML1 | hypothetical edits to printed labels | inclusive gaps in minutes")
    print(f"{'Edited IDs':15}" + "".join(f"{t:3}" for t in range(11)) + "  Exact pairs")
    for label, rows in scenarios(read_mentions()):
        pairs = profiles(rows)
        counts = "".join(f"{len(p):3}" for p in pairs)
        print(f"{label:15}{counts}  {display(pairs[0])}")
    if args.paragraphs:
        a, b = [tokens(path.read_text(encoding="utf-8")) for path in args.paragraphs]
        if not a or not b:
            parser.error("Each paragraph must contain words or numbers.")
        print(f"Tokens {len(a)}, {len(b)} | longest common subsequence {common_length(a, b)}")


if __name__ == "__main__":
    main()
