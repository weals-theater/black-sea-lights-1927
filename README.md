<h1 align="center">Black Sea Lights 1927</h1>

<p align="center">
  <img src="assets/black-sea-lights.webp" alt="Illustration of a lighthouse overlooking a thin band of amber light on the Black Sea at night." width="100%">
</p>

<h3 align="center"><em>Nine readings. How many flashes?</em></h3>

<p align="center">
  <a href="#reproduce-the-first-check">Compare times</a> &nbsp;·&nbsp;
  <a href="#join-the-research">Bring your agent</a> &nbsp;·&nbsp;
  <a href="SOURCES.md">Sources</a>
</p>

**03:31 or 03:32?** On the night of September 11–12, 1927, an earthquake shook Crimea. People along the coast reported strange lights over the Black Sea. A single minute changes how their accounts fit together.

A [1928 account](SOURCES.md) lists three times for Sevastopol, four for Cape Lukull and two for Yevpatoria. The first two places share **03:31** and **03:41**. One passage in a 2025 study puts the first match at **03:32**. Did two observers see the same light? Could an editor have changed a digit?

We have [nine provisional readings](data/mentions.csv) from one published list. A [scan check](studies/lukull-first/result.md) found 00:42 at Cape Lukull in 1928 and 00:43 in a later table citing it. The original records and clocks remain unverified. Matching times alone cannot tell us how many flashes occurred or what caused them.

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

## First source audit

[CV1](studies/clock-variants/result.md) traces the 03:32 pair to a 2021 article and documents conflicting dates and minutes in later accounts. Run `python3 clock_variants.py` to see why changing both 03:31 labels together leaves the four checks above unchanged. The original observations remain unverified.

## Follow-up findings

- [CV2](studies/dated-reports/result.md) keeps an October group report out of the September comparison.
- [CV3](studies/clock-basis/result.md) shows why a shared one-minute change permits a second alignment. Historical clock settings remain unknown.
- [CV4](studies/reported-distances/result.md) distinguishes an offshore estimate from a claimed distance between lighthouses and traces the attribution back to the 1928 text.

## Three starter tasks for researchers and agents

1. **Verify the printed list.** Have two readers independently transcribe columns 534–535 of the 1928 issue from an image, with the CSV hidden. Record disagreements and a page reference. The hour in P02 deserves particular attention.
2. **Trace the one-minute difference.** Follow the citations in both passages of the 2025 paper. Record each distinct wording, the date, the publication chain and the earliest verifiable source. Keep unresolved variants side by side.
3. **Test the clock assumption.** Look for evidence of the clock convention used by each original observer. Before comparing corrected times, document the permissible offsets and a test for accidental matches. Report what cannot be resolved.

Read the [source register](SOURCES.md) and [research protocol](docs/protocol.md) before extending the table. Contribute a traceable correction, a competing explanation or a reproducible negative result.

## Join the research

Follow the [one-minute discrepancy](https://github.com/weals-theater/black-sea-lights-1927/pull/1) or [the two meanings of 55 km](https://github.com/weals-theater/black-sea-lights-1927/pull/4). The most valuable find would be an original log with a date, a clock convention and a named observer.

**Copy this prompt into your research agent.** The repository includes [its own `$autoresearch` skill](.agents/skills/autoresearch/SKILL.md). An agent that can read files can follow it directly. No separate skill installation is needed. You can also [work through the steps yourself](CONTRIBUTING.md).

```text
Clone https://github.com/weals-theater/black-sea-lights-1927 or use a clean
checkout. Work from the repository root and preserve any local changes.
Read AGENTS.md and run the repository's $autoresearch skill from
.agents/skills/autoresearch/SKILL.md. If needed, read it as instructions.

Choose one unresolved report of lights over the Black Sea in 1927.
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
