# Can one clock correction explain both minute variants?

ML1 · 23 December 2026 · [Exploratory plan](plan.md) · [Archive search](records.md) · [Source register](../../SOURCES.md)

**A fixed one-minute change to the printed labels fails at Cape Lukull.** Only the first of four comparable labels changes between the 1928 list and the 2024 table. The other puzzle, 03:31 versus 03:32, occurs even within the prose of a single article. We can trace the later wording more confidently than we can identify who first changed either digit.

## Follow the two readings separately

[CV1](../clock-variants/result.md) traced the paired 03:32 reading. [L1](../lukull-first/result.md) checked the first cape minute against page images. ML1 tests the two variants together, compares the wording behind 03:32 and identifies [two files covering the night](records.md) where the transmission of reports might be checked. No new watch record has been authenticated.

| Passage | Date in context | What it assigns to each place |
|---|---|---|
| [P1928, col. 534](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/013.webp) | Night of 11–12 September in [col. 527](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/010.webp). No date beside the list. | Sevastopol 03:23, **03:31**, 03:41. Lukull **00:42**, 03:17, **03:31**, 03:41. Yevpatoria 02:48, 03:15. |
| [B1994, p. 12](https://djvu.online/jpg1/b/G/O/bGODRDvPAfOy6/013.webp), [K1998](https://ruskline.ru/monitoring_smi/1998/09/01/katastrofa_chernogo_morya), [N2002, p. 17](https://priroda.ras.ru/pdf/2002-09.pdf#page=18) | B dates the shock to 11 September 1927. K introduces 1927. N gives 12 September 1927. | All three give Lukull **00:42**, Yevpatoria 02:48, Sevastopol **03:31**, Lukull 03:41. The last two times each belong to one site in these excerpts. |
| [S2021, p. 9](https://www.researchgate.net/publication/359830266_FIRE_GAS_PLUMES_DURING_THE_1927_YALTA_EARTHQUAKES) | 12 September | Earliest paired **03:32** and 03:41 found here for Sevastopol and Lukull. Reference 45 on Mitin's work leads to B1994. Its four-entry summary lacks this pair. |
| [R2024, p. 65](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=3) | 12 September 1927 in caption | Earliest **00:43** found here. Lukull continues with 03:17, 03:31, 03:41 per [L1's image check](../lukull-first/pages.md). The extracted table also contains 03:32. Its assignment to Sevastopol is a scenario below. |
| R2024, [p. 66](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=4) and [p. 70](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=8) | 12 September in both passages | Both sites share **03:32** and 03:41 on p. 66, **03:31** and 03:41 on p. 70. This conflict survives any interpretation of the table layout. |
| K2025, [p. 36](https://journals.uran.ua/geofizicheskiy/article/download/320991/313534#page=6) and [p. 39](https://journals.uran.ua/geofizicheskiy/article/download/320991/313534#page=9) | 12 September on p. 36, **2 September 1927** on p. 39 | **03:32** and 03:41, then **03:31** and 03:41. Retain the date conflict. |

The table renders times as HH:MM. See [CV1 entries V01–04, V12–15, V17 and V19](../clock-variants/variants.csv) and [L1's first-minute readings](../lukull-first/result.md) for the original forms. ML1 checked images of P1928 and B1994. For R2024 we could independently read only indexed text and relied on L1 for the cape block. The earlier review status in the registers is preserved.

### Why 00:43 needs a separate source check

R2024 credits P1928 in the table heading. The successive cape differences in minutes are **+1, 0, 0, 0**. The table also contains widths of 1.5 and 1 nautical mile as in B1994 and K1998, where P1928 gives an overall estimate up to 2 km. A group of over 20 at Yevpatoria watching from 01:00 to 03:00 resembles the [October account in col. 535](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/014.webp). The table omits the 03:15 label. These differences suggest compilation. They cannot tell us whether 43 arose in transcription, editing or a different record.

### Why the later 03:32 passages count together

The paragraphs discussing 16 phenomena west of Crimea in S2021 p. 9 and R2024 p. 66 each contain 77 words and numbers. **69 occur in the same order with gaps allowed.** Both give 03:32 and 03:41 and follow the same argument about which observations coincide. The stated separation changes from 50–60 km to 55 km. R2024 [lists S2021 as reference 19](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=12). Treat the passages as potentially dependent. Direct reuse and a shared antecedent both fit. Similar wording cannot date the first change to 32.

A constant adjustment applied before rounding could still change selected minute labels. For example, adding 20 seconds to 03:31:50 and 03:41:10 before truncating changes only the first minute. This [synthetic counterexample](../../tests/test_clock_variants.py) leaves the actual seconds, clock settings and rounding rules unknown. Five seconds of reported duration at Lukull does not locate the start within a minute.

## Effect on the nine-row comparison

All four runs use the [same nine mentions](../../data/mentions.csv), one publication family and 26 eligible cross-place pairs. P04 changes to 00:43, P02 and P06 to 03:32 only where listed. These are hypothetical edits to copies. No run attempts to reconstruct the full R2024 table. The columns count pairs within inclusive gaps in minutes.

| Edited IDs | Exact common labels | 0 | 1 | 5 | 8 | 9 | 10 |
|---|---|---:|---:|---:|---:|---:|---:|
| None | 03:31, 03:41 | 2 | 2 | 3 | 6 | 6 | 8 |
| P04 | 03:31, 03:41 | 2 | 2 | 3 | 6 | 6 | 8 |
| P02 + P04 | 03:41 | 1 | 2 | 3 | 6 | 7 | 8 |
| P02 + P04 + P06 | 03:32, 03:41 | 2 | 2 | 3 | 5 | 8 | 8 |

The nearest other site to P04 is Yevpatoria at 02:48, 126 minutes away originally and 125 after the edit. P04 alone changes no pair at any integer tolerance from 0 to 10. P03–P07 at 03:41 survives every run. P02–P06 loses exact agreement only under the one-site change. Even the joint change affects the 8 and 9 minute checks. None of these counts establishes a common event or an independent witness.

## Reproduction and review

Python 3.14.6, standard library, from the repository root. The comparison and tests work offline.

~~~sh
python3 compare.py --details
python3 minute_lineage.py
python3 -m unittest discover -s tests -v
~~~

For the optional text comparison, obtain the two Ukrainian paragraphs from the linked editions. Copy from “Загалом на захід” through “об’єкти спостереження” inclusive, once per file. Join the broken word “вогняні” across lines, removing the spurious line-end glyph in S2021 and the extracted 9 in R2024. Keep original wording, spellings and numbers. Save as UTF-8 in the ignored raw directory. The script lowercases, normalizes apostrophes, counts digit runs separately and computes a longest common subsequence. The count allows gaps, unlike a continuous quotation.

~~~sh
python3 minute_lineage.py --paragraphs raw/S2021.txt raw/R2024.txt
~~~

The expected final line is `Tokens 77, 77 | longest common subsequence 69`. The excerpts were selected after inspection. No probability of copying is estimated. AI assistants with prior exposure performed the searches and repeated the calculations using the same evidence. No human review, independent station clock or blinded replication was available. The original nine rows remain unchanged. See the [archive checks and falsifiers](records.md) for what would change this assessment.
