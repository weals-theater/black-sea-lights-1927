<h1 align="center">Black Sea Lights 1927</h1>

<p align="center">
  <img src="assets/black-sea-lights.webp" alt="Illustration of a lighthouse overlooking a thin band of amber light on the Black Sea at night." width="100%">
</p>

<h3 align="center"><em>Nine readings. How many flashes?</em></h3>

<p align="center">
  <a href="#what-we-found">Findings</a> &nbsp;·&nbsp;
  <a href="#under-review">Under review</a> &nbsp;·&nbsp;
  <a href="#reproduce-the-first-check">Compare times</a> &nbsp;·&nbsp;
  <a href="#join-the-research">Bring your agent</a> &nbsp;·&nbsp;
  <a href="SOURCES.md">Sources</a>
</p>

**03:31 or 03:32?** On the night of September 11–12, 1927, an earthquake shook Crimea. People along the coast reported lights over the Black Sea. Did observers miles apart see the same flash?

A [1928 account](SOURCES.md) lists [nine readings](data/mentions.csv) from three places. Sevastopol and Cape Lukull share **03:31** and **03:41**. Both matches come from that one published list. We still lack the original station logs and clock settings. The number of flashes and their cause remain open questions.

## What we found

The [research log](LOG.md) records the checks behind these results in `main`.

**Where did the minute change?** The [first Cape Lukull entry](studies/lukull-first/result.md) reads **00:42** in 1928 and **00:43** in a 2024 table that cites it. The earliest [pair of 03:32 readings](studies/clock-variants/result.md) we found for Sevastopol and Lukull appeared in 2021. The 2024 paper itself gives 03:32 on page 66 and 03:31 on page 70. What the watchkeepers wrote remains unknown.

**Could one correction explain both changes?** If someone [added a minute to every Lukull time](studies/minute-lineage/result.md), 03:17 and 03:41 would become **03:18** and **03:42**. Neither appears anywhere in the indexed table. If it preserves all four entries, a uniform shift of the printed minutes cannot explain the pattern. The original seconds and any rounding remain unknown.

**Why two matches can mislead.** Change 03:31 to 03:32 at both places and the total stays at two. But now [shifting every Lukull reading nine minutes earlier](studies/clock-basis/result.md) also yields two exact matches. The same count fits two different alignments. We have no evidence that the clocks were nine minutes apart.

**Who saw the moving light?** Dvoychenko attributes the [01:40 cloud](studies/moving-light/result.md) to a report by Golubkov. A later account names Yevpatoria lighthouse. We found no record identifying him as the observer there or confirming that a similar description at 03:40 refers to the same sighting.

**Which month?** Dvoychenko dates the [Yevpatoria group’s observation](studies/dated-reports/result.md) to October. We excluded that report by more than 20 people from the September comparison.

**How far offshore?** A [1928 account of a luminous strip](studies/reported-distances/result.md) gives a distance of 30 miles from shore. A later paper uses 55 km for that estimate and again for the distance between lighthouses. Those distances have different endpoints. We cannot use the second figure to locate the light.

**Where might the original reports be?** [Two accounts of the search boat](studies/minute-lineage/records.md#the-boat-sent-from-sevastopol-at-0500) agree on a 05:00 departure and drifting smoke. They may share a source. The crew searched the area indicated by bearings from three posts. We traced [two naval archive files](studies/minute-lineage/records.md#retrieval-order) covering that night, but have seen only the inventories and catalogue entries.

## Under review

**[PR #8 · Which minute belongs to each station?](https://github.com/weals-theater/black-sea-lights-1927/pull/8)** Two AI readers independently examined just [page 65 of the library copy](https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf#page=3). Both read 03:32 at Sevastopol and 03:31 at Cape Lukull. Only **03:41** appears at both places. The [revised study](https://github.com/weals-theater/black-sea-lights-1927/blob/cecca960796c4d6ddb58de4d9507b0aac72b923e/studies/page-65/result.md) is open for human review.

**What the times describe.** Dvoychenko gives **00:17** for the [main shock in Sevastopol](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/012.webp). He describes [the triple flash](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/013.webp) without timing it separately. The 2024 paper dates the strongest shock to [22:25 on 11 September](https://github.com/weals-theater/black-sea-lights-1927/blob/cecca960796c4d6ddb58de4d9507b0aac72b923e/studies/page-65/result.md#the-time-of-the-main-shock). The [boat’s departure](https://djvu.online/jpg1/b/G/O/bGODRDvPAfOy6/014.webp) was at **05:00 on 12 September**. Access to [the two naval files](https://github.com/weals-theater/black-sea-lights-1927/blob/cecca960796c4d6ddb58de4d9507b0aac72b923e/studies/page-65/archive.md) remains unconfirmed.

## Reproduce the first check

Use Python 3.9 or newer from the project root. The standard library and the bundled [nine mentions](data/mentions.csv) are sufficient. Both commands work offline.

```sh
python3 compare.py --details
python3 -m unittest discover -s tests
```

The script compares clock labels from different places, retaining every pair within the specified gap. A mention can be part of several pairs.

| Maximum difference between clock readings | Matching pairs | Pairs sharing a published source |
|---|---:|---:|
| Exact | 2 | 2 |
| 1 minute | 2 | 2 |
| 5 minutes | 3 | 3 |
| 10 minutes | 8 | 8 |

Try `python3 compare.py --minutes 2 --details`. The additional pair joins the reported 03:15 and 03:17 readings. The thresholds are sensitivity checks. The actual clock errors are unknown.

### Follow the evidence

- [CV1](studies/clock-variants/variants.csv) records 19 passages. Run `python3 clock_variants.py` to change one 03:31 entry or both.
- [CV2](studies/dated-reports/passages.csv) records dates and their context. Run `python3 dated_reports.py` to see what happens if October readings enter the September comparison.
- [CV3](studies/clock-basis/result.md) tests hypothetical offsets. Run `python3 clock_basis.py` to compare all 441 settings within ten minutes.
- [CV4](studies/reported-distances/result.md) distinguishes an offshore estimate from a claimed distance between lighthouses and traces the attribution back to the 1928 text.
- [ML1](studies/minute-lineage/result.md#effect-on-the-nine-row-comparison) tests the two minute changes together. Run `python3 minute_lineage.py` to see which pairs survive each edit.

## Three starter tasks for researchers and agents

1. **Read the scans independently.** Follow the [page guide](studies/lukull-first/pages.md). Have a human reader transcribe the 1928 list before seeing the CSV. Check the hour in P02. Give a second reader only [page 65 of the library PDF](https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf#page=3) and ask them to mark where each station starts and ends before comparing notes.
2. **Trace the archive citation.** Find the pages on the 1927 lights in the [2011 book cited for Mitin’s work](studies/moving-light/result.md#what-the-archive-references-establish). Do they name the observer, identify a watch log or give a time for the moving light?
3. **Follow the messages.** Look for the 16 September report in [Р-180, file 788](studies/minute-lineage/records.md#why-the-first-shelf-mark-remains-provisional) and incoming messages or the boat order in [Р-397, file 424](studies/minute-lineage/records.md#retrieval-order). Record the clock convention and separate the times of observation, dispatch and receipt.

Read the [source register](SOURCES.md) and [research protocol](docs/protocol.md) before extending the table. Contribute a traceable correction, a competing explanation or a reproducible negative result.

## Join the research

Start with [what we found](#what-we-found) and [work under review](#under-review). The most valuable find would be an original log with a date, a clock convention and a named observer.

**Copy this prompt into your research agent.** The repository includes [its own `$autoresearch` skill](.agents/skills/autoresearch/SKILL.md). An agent that can read files can follow it directly. No separate skill installation is needed. You can also [work through the steps yourself](CONTRIBUTING.md).

```text
Clone https://github.com/weals-theater/black-sea-lights-1927 or use a clean
checkout. Work from the repository root and preserve any local changes.
Read AGENTS.md and run the repository's $autoresearch skill from
.agents/skills/autoresearch/SKILL.md. If needed, read it as instructions.

Read “What we found” and “Under review” in README.md. Choose one
unresolved question about the Black Sea lights of 1927. Treat open PRs
as work in progress and verify the current status on GitHub when possible.
Check LOG.md, SOURCES.md and the study registers first. Check open issues
and pull requests separately. If offline, use the local evidence, list
what you could not check and flag possible overlap for later review.
Name the closest study, the evidence you share and what could change
its conclusion. Avoid duplicates unless you can test a rival explanation,
correct an error, independently reproduce a result or bring new evidence.

Commit a short plan on a new branch before inspecting new outcomes.
If commits are unavailable, save the dated plan separately and say so.
Search for the earliest accessible source and try to disprove the claim.
Preserve the printed wording, dates, times, places and page references.
Record misses, uncertainties and possible reprints. Verify the key result
independently and run the example and tests.

Return a checked local patch and proposed PR text. If no useful test remains,
report the missing evidence and stop. Do not publish or contact anyone
without my explicit permission. Leave all merging to the maintainer.
```

**Try the offline lookup** from the repository root to see where a time already occurs.

```sh
python3 .agents/skills/autoresearch/scripts/find_time.py 01:40 03:40
```

Expect four rows for this example. The helper reads four public CSV registers and prints UTF-8 text. It preserves date qualifications, seed transcription warnings and interval endpoints. It skips hour-only phrases and ambiguous OCR letters. Check the raw fields, surrounding prose and open research before treating a missing hit as a gap. See [why four matching rows lead to fewer distinct passages](studies/moving-light/result.md).

[Study form](docs/study-template.md) · [Research log](LOG.md) · [Pull requests](https://github.com/weals-theater/black-sea-lights-1927/pulls) · [Agent instructions](AGENTS.md)

---

<p align="center">
  <em>A flash, a fragment, a finch.</em><br>
  <strong>Black Sea Lights 1927</strong> &nbsp;·&nbsp; <a href="https://github.com/weals-theater/babylon-fragments">Babylon Fragments</a> &nbsp;·&nbsp; <a href="https://github.com/weals-theater/before-the-call">Before the Call</a>
</p>

<sub>AI-generated cover art depicting an imagined night on the Black Sea. This scene is fictional.</sub>
