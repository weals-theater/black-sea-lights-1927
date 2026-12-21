"""Run CV1 on a copy of the nine P1928 readings. All substitutions are hypothetical."""
from itertools import combinations

from compare import compare, minute, read_mentions

SCENARIOS = {"seed": (), "P02": ("P02",), "P06": ("P06",), "both": ("P02", "P06")}
EXPECTED = {
    "P01": ("Sevastopol", "03:23"), "P02": ("Sevastopol", "03:31"),
    "P03": ("Sevastopol", "03:41"), "P04": ("Cape Lukull", "00:42"),
    "P05": ("Cape Lukull", "03:17"), "P06": ("Cape Lukull", "03:31"),
    "P07": ("Cape Lukull", "03:41"), "P08": ("Yevpatoria", "02:48"),
    "P09": ("Yevpatoria", "03:15"),
}


def substitute(rows, scenario):
    """Refuse to silently apply the historical experiment to a revised baseline."""
    observed = {r["mention_id"]: (r["place"], r["clock_hm"]) for r in rows}
    if len(rows) != len(EXPECTED) or observed != EXPECTED or any(
            r["source_id"] != "P1928" or r["source_family"] != "PRI-1928-06"
            for r in rows):
        raise ValueError("CV1 requires the original P1928 seed. Review revisions first.")
    if scenario not in SCENARIOS:
        raise ValueError("Unknown CV1 scenario")
    return [dict(row, clock_hm="03:32") if row["mention_id"] in SCENARIOS[scenario]
            else row.copy() for row in rows]


def profiles(rows):
    return [frozenset(tuple(sorted((a, b))) for a, b, _, _ in compare(rows, t))
            for t in range(11)]


def intervals(rows):
    values = {r["mention_id"]: minute(r["clock_hm"]) for r in rows}
    return values["P03"] - values["P02"], values["P07"] - values["P06"]


def display(pairs):
    return ", ".join("-".join(pair) for pair in sorted(pairs)) or "none"


def main():
    rows = read_mentions()
    baseline = profiles(substitute(rows, "seed"))
    total = sum(a["place"] != b["place"] for a, b in combinations(rows, 2))
    print("CV1 | printed minute labels only | %d eligible pairs" % total)
    print("Tolerance (min)  " + "".join(f"{n:3}" for n in range(11)))
    for scenario in SCENARIOS:
        sample = substitute(rows, scenario)
        curve = profiles(sample)
        print(f"{scenario:17}" + "".join(f"{len(p):3}" for p in curve))
        print("  Intervals (Sevastopol, Cape Lukull): %d, %d min" % intervals(sample))
        for gap, (original, changed) in enumerate(zip(baseline, curve)):
            if original != changed:
                print(f"  t={gap}: removed {display(original-changed)}"
                      f" | added {display(changed-original)}")


if __name__ == "__main__":
    main()
