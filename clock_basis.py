"""CV3. Enumerate artificial block shifts on a linear time axis, without wrapping."""
from itertools import combinations, product

from clock_variants import display, substitute
from compare import minute, read_mentions

SITES = ("Sevastopol", "Cape Lukull", "Yevpatoria")


def matches(rows, offsets, tolerance=0):
    """Return identities, allowing a mention to participate more than once."""
    if len(offsets) != 3 or any(type(x) is not int for x in offsets):
        raise ValueError("Supply one integer shift per site")
    if tolerance < 0:
        raise ValueError("Tolerance must be nonnegative")
    shifts = dict(zip(SITES, offsets))
    labels = [(r["mention_id"], r["place"], minute(r["clock_hm"]) + shifts[r["place"]])
              for r in rows]
    return frozenset(tuple(sorted((a, b)))
                     for (a, place, t), (b, other, u) in combinations(labels, 2)
                     if place != other and abs(t - u) <= tolerance)


def grid(rows, radius, tolerance):
    if type(radius) is not int or radius < 0:
        raise ValueError("Radius must be a nonnegative integer")
    original = matches(rows, (0, 0, 0))
    axis = range(-radius, radius + 1)
    kept = two = replaced = 0
    examples = []
    for b, c in product(axis, repeat=2):
        current = matches(rows, (0, b, c), tolerance)
        kept += original <= current
        if len(current) == 2:
            two += 1
            if current.isdisjoint(original):
                replaced += 1
                examples.append((max(abs(b), abs(c)), b, c, current))
    return kept, two, replaced, min(examples, default=None)


def two_site_shifts(rows):
    """Relative shifts giving two or more exact matches between A and B alone."""
    ab = [r for r in rows if r["place"] in SITES[:2]]
    return [b for b in range(-10, 11) if len(matches(ab, (0, b, 0))) >= 2]


def main():
    seed = read_mentions()
    print("CV3 | artificial minute offsets only | grid counts are not probabilities")
    for version in ("seed", "both"):
        rows = substitute(seed, version)
        print(version, "A-B shifts with at least two exact matches:", two_site_shifts(rows))
        print("gap  radius  settings  kept_both  exactly_two  both_replaced")
        for gap in (0, 1):
            for radius in (1, 5, 10):
                kept, two, replaced, witness = grid(rows, radius, gap)
                print(f"{gap:3}  {radius:6}  {(2*radius+1)**2:8}  "
                      f"{kept:9}  {two:11}  {replaced:13}")
                if witness:
                    size, b, c, pairs = witness
                    print(f"  nearest at radius {size}, B={b:+d}, C={c:+d}: {display(pairs)}")


if __name__ == "__main__":
    main()
