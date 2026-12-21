# Two different minutes for the same comparison

CV1 · 21 December 2026 · [Original plan](plan.md) · [Evidence and links](sources.md) · [Passages](variants.csv) · [1928 context](witnesses.csv)

**The paired 03:32 reading was already in print by the 2021 issue.** It cannot be attributed solely to the 2025 English rendering. An earlier publication contains a 03:31 pair in its extracted text. Which minute the observers actually recorded remains unknown.

## Source reconstruction

| Source | First reading | Later reading | What the text actually assigns |
|---|---|---|---|
| P1928, cols. 534–535 | 03:31 | 03:41 | Both readings in each of two lists. The hour in one label is provisional. No date repeated locally. |
| B1994, p. 12 | 03:31 | 03:41 | Sevastopol gets the first, Lukull the second. This excerpt cannot confirm two matches. |
| S2021, p. 9 | 03:32 | 03:41 | Both sites, 12 September. Earliest explicit paired 03:32 found here. |
| R2024, p. 65 | 03:32 and 03:31 | 03:41 twice | Both minutes in a flattened table headed 12 September 1927. Site alignment remains open. |
| R2024, pp. 66 and 70 | 03:32 on p. 66, 03:31 on p. 70 | 03:41 | Both sites, 12 September in both passages. |
| K2025, pp. 36 and 39 | 03:32 on p. 36, 03:31 on p. 39 | 03:41 | Both sites. The printed date also changes from 12 September to 2 September. Images confirm both. |

The [register](variants.csv) retains 19 passages from 14 source labels. Six passages explicitly give both minutes to both places, including one with a conflicting date and one undated local list. The other 13 are partial accounts, an afternoon rendering, an unresolved table, a range or a separate description. The overlap in wording and authors makes a vote across passages unjustified. Zero original station logs were authenticated.

- **First comparison.** S2021 and K2025 share an author. Both discuss Mitin via B1994, then Dvoychenko, then a comparison of the stations. The shorter B1994 summary could omit other records. Its silence on the double match cannot disprove the longer list. The footnote for the quoted Skvortsov report follows the summary. Its archive locator alone cannot authenticate the minute labels.
- **A possible transmission path.** R2024 reproduces the 03:32 comparison and already gives the alternative 03:31 in its explanatory discussion. K2025 cites R2024 in that discussion and changes the day as well. These parallels support shared reporting. Direct copying and the first introduction of either difference remain unproven. R2024 also cites a different 2011 book for Mitin's research. Its contents could move the 03:32 date earlier.
- **A date check beyond the plan.** P1928 explicitly places the Yevpatoria group of over 20 observers watching from 01:00 to 03:00 in October. R2024 pp. 65–66 include the same duration, place and group size in and around a table headed 12 September. The month may have been lost in compilation. A distinct group remains possible. Keep this account separate. K2025 p. 37 also describes an October display from Yevpatoria.
- **Other counterexamples.** A2012 gives 03:30 at Sevastopol alone. R2024 Fig. 7 gives a 03:30–03:40 range. A Russian and a Bulgarian retelling give Lukull 03:11. None supplies an earlier 03:32 pair. These follow-up comparisons were exploratory. No extra records entered the baseline.

## Reproduction and sensitivity

Python 3.12.16, standard library only. Run from the repository root.

~~~sh
python compare.py --details
python clock_variants.py
python -m unittest discover -s tests -v
~~~

[Seventeen context rows](witnesses.csv) cover the optical narrative across the two columns in the available text layer. Nine belong to the list. Eight remain outside the computation, covering a relative-time triple flash, a cloud, a cutter and five October narrative entries. Segments of a single narrative can occupy several rows. Only the original nine seed rows were used, forming 26 eligible cross-place pairs from one publication family. No time zones or dates were imputed.

Each scenario changes just the specified first 03:31 labels to 03:32 in memory. The experiment tests one minute in isolation. It does not recreate every difference in R2024.

| Edited ID | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| None | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 6 | 6 | 8 |
| P02, Sevastopol | 1 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 6 | 7 | 8 |
| P06, Lukull | 1 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 5 | 7 | 8 |
| Both | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 5 | 8 | 8 |

Columns are inclusive tolerances in minutes. Each value counts pairs. A single change drops P02–P06 at zero tolerance. A joint change preserves both exact matches and every pair identity at all four README tolerances of 0, 1, 5 and 10 minutes. It removes P01–P06 at 8 minutes and adds P02–P07 and P03–P06 at 9. These differences diagnose sensitivity and give no reason to prefer one reading.

For a changed site the displayed interval shrinks from ten to nine minutes. A uniform shift of whole-minute labels preserves intervals. Unknown seconds weaken this argument. For example, truncate 03:31:50 and 03:41:10 to minutes, then repeat after adding 20 seconds to each original time. Only the first displayed minute changes. This synthetic counterexample shows why the test cannot exclude a timing convention. The real seconds, rounding, clock settings and observation windows are unknown. A chance probability is therefore unreported.

## Review and next test

AI assistants traced references, checked the two K2025 pages separately and replicated counts by independent enumeration of the same CSV. They had prior exposure to the target values. No human or blind transcription review has taken place. The 1928 text layer and the layout of R2024 p. 65 remain provisional. The evidence supports no estimate of the physical event count, chemical composition or cause.

Obtain P1928 cols. 534–535 and R2024 p. 65 as page images. Give two readers only the images, without the CSV or proposed times. Compare every place, date, duration and row boundary. In parallel check the 2011 volume, the earlier newspaper leads, Skvortsov's chart on p. 52 and the actual station log references. An earlier traceable paired 03:32 changes the current publication boundary. A new scan may also change the P1928 transcription. Preserve the originals in either case.
