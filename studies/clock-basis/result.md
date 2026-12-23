# CV3 · One minute changes whether an alignment is unique

21 December 2026 · [Prior plan](plan.md) · [Source audit](sources.md) · [Code](../../clock_basis.py)

For **Sevastopol and Cape Lukull alone**, two exact matches in the original list require a relative shift of zero within the tested ±10 minutes. With the published 03:32 variant at both places, two shifts work equally well. This result concerns the structure of nine printed times. It cannot calibrate a clock.

| Sevastopol | Late Lukull pair | Shift added to Lukull | Exact matches in Sevastopol |
| --- | --- | ---: | --- |
| 03:23, 03:31, 03:41 | 03:31, 03:41 | 0 | 03:31, 03:41 |
| 03:23, 03:32, 03:41 | 03:32, 03:41 | 0 | 03:32, 03:41 |
| 03:23, 03:32, 03:41 | 03:32, 03:41 | −9 | 03:23, 03:32 |

The first Sevastopol list has gaps of 8 and 10 minutes. In the second they are both 9. The repeated interval lets the same Lukull pair slide onto either gap. The enumeration includes **all** Lukull readings, even though only the late pair supplies these double matches. The second and third rows are two fits to one hypothetical transcription. Neither is an estimate of actual drift.

## Historical check

The regional civil reference was two hours ahead of Greenwich. The [evidence register](sources.md) documents both zone time on stopped clocks and local mean solar time on tide charts. Neither convention can be transferred to the observers from the wording available. All nine clock bases and errors remain unknown.

An additional discrepancy concerns a five-second light at Lukull. B1994 gives **22:15** for the earthquake and separately **00:42** for the light. G2009 places **22:15** in the sentence reporting the light. If 00:42 means 12 September in zone 2, it converts to 22:42 on 11 September at Greenwich. Even if 22:15 is already Greenwich time, the two printed minutes still differ by **27 minutes**. This arithmetic uses minute labels, not the precise seismic origin. A time-zone shift alone cannot equate them. Compression of a narrative, a transcription error and different observations remain possible. Preserve both passages without adding a second light to the data.

## How often can totals hide replacement?

Keep Sevastopol fixed. Add offsets B and C independently to all Cape Lukull and Yevpatoria labels respectively. Test integer settings from −radius to +radius, including endpoints. The units are the 26 cross-place comparisons from one source family. Settings are deliberately constructed. Their counts have no probability interpretation. A mention may be reused.

"Kept" allows extra pairs. "Two" counts exactly two qualifying pairs. "Replaced" is the subset of "Two" containing neither original pair P02–P06 nor P03–P07. The tolerance is applied once to each pair.

| Gap allowed | Radius | Settings | Seed kept | Two | Replaced | 03:32 kept | Two | Replaced |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 9 | 3 | 3 | 0 | 3 | 3 | 0 |
| 0 | 5 | 121 | 11 | 10 | 0 | 11 | 10 | 0 |
| 0 | 10 | 441 | 21 | 24 | 5 | 21 | 39 | 20 |
| 1 | 1 | 9 | 9 | 6 | 0 | 9 | 6 | 0 |
| 1 | 5 | 121 | 33 | 24 | 0 | 33 | 24 | 0 |
| 1 | 10 | 441 | 63 | 88 | 43 | 63 | 104 | 59 |

- The smallest exact replacement for the seed has radius 8. With B = −8 and C = −6, P01–P06 match at 03:23 and P05–P09 at 03:09. Only one of these pairs links Sevastopol to Lukull.
- For the joint 03:32 version the smallest radius is 9. B = −9 and C = 0 give P01–P06 and P02–P07. The code prints the first tied offset in ascending order.
- Allow one minute and both versions first permit complete replacement at radius 6. B = +5 and C = +6 give P01–P05 and P05–P09. One Lukull mention supplies both pairs. There is no third independent confirmation.
- A common shift leaves every difference unchanged, even when a date boundary is crossed. No tested setting establishes the historical size of a possible error.

## Reproduction and decision

Run from the repository root with CPython 3.12.16 and the standard library.

```sh
python compare.py --details
python clock_variants.py
python clock_basis.py
python -m unittest discover -s tests -v
```

A second implementation by another AI agent starting from the same CSV reproduced the grid counts, minimum radii and relative shifts. It is a computational check only. All nine seed rows were retained. The joint edit is confined to copies. The Lukull source discrepancy was found during the source search and is exploratory. The grid and identity tests followed the plan.

**No chance probability is reported.** First obtain original windows, patrol gaps, clock references and evidence of independent reports. A future null could hold site A fixed and independently translate each other complete series among minutes allowed by its documented coverage, preserving internal gaps. Uniform translation would require a defensible constant reporting opportunity. With uneven coverage specify weights or stratify before testing. Fix the statistic in advance, such as the number of distinct exact A–B matches, and repeat any search over offsets or transcriptions in every null replicate. Otherwise the search itself could inflate agreement. If stations relayed one message, that independent-shift null would be inappropriate.
