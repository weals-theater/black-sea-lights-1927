# The Yevpatoria account and the missing month

CV2 · 21 December 2026 · [Plan](plan.md) · [Evidence ledger](passages.csv) · [Source notes](sources.md)

**Keep the group of over 20 observers out of the September calculation.** Dvoychenko's 1928 journal text places their observation from 01:00 to 03:00 in October. Rybak and colleagues in 2024 present the same combination of place, hours and group size in a sentence without a date next to a table headed 12 September. The most direct date available is October. Which day, whether the later account refers to the same group, and how the table was assembled remain unresolved.

## What the comparison supports

The ledger separates 21 passages from ten publications into 12 entries about Yevpatoria, seven about a nearby regional comparison at Sudak and two about map attribution. These are text units. They cannot be counted as sightings. Clock conventions and uncertainties remain unknown. The wording in time fields preserves short original labels or gives an English gloss when a phrase spans several lines.

| Evidence | Printed or reported detail | Decision |
|---|---|---|
| Y01, Y03, Y04 | A September context with two Yevpatoria points at 02:48 and 03:15 in the working list. Early reports arrived on 12 September. The 1994 summary retains 02:48. | Supports the presence of September reports from this place. No explicit link to the group. |
| Y02 | The 1928 journal specifies October 1927, 01:00–03:00 and over 20 people. | Preserve the month. The immediately preceding date of 4 October belongs to a different account at Sudak. |
| Y05–Y07 | A second line of reporting gives about 03:00 for one hour in October. No group size. | Keep separate. The 2009 and 2017 passages both cite Nikonov in the surrounding text and share wording. |
| Y08, Y11, Y12 | In 2021 and on p. 37 of the 2025 article the duration exceeds two hours. Page 40 of the latter gives two hours south of Yevpatoria. All specify October. | Too little detail to identify the group. Rounded durations, different episodes and retelling remain plausible. |
| Y09, Y10 | The 2024 table cites the 1928 journal. The text layer includes the time range and group size. The next page links both directly to Yevpatoria without restating a date. | Flag a possible transfer of September's date from the caption. Do not attribute it categorically to the row without the original layout. |

The strongest counterargument is that the same place saw lights on multiple nights. Two groups of a similar size could have watched for the same hours. The narrower claim under test would be weakened by an independent September report explicitly stating the group size and both bounds. None was verified in this pass.

## A map citation can establish less than the caption suggests

R2024 p. 72 attributes a slightly more northerly position to Skvortsov. The composite figure on p. 73 gives 03:30–03:40 on 12 September, with a reference to his chapter. The 1928 chapter describes an expedition survey plan and says that the sighting location was approximate. The prose reviewed does not attach these minutes to the point. The original chart on printed p. 52 could still contain them. Record the interval as a claim in R2024. Leave the time in SK1928 unknown pending that image.

## Additional observation outside the plan

The Sudak sequence provides a second test of how paraphrases affect chronology. The 1928 text layer, Nikonov in 2002 and the Ukrainian article in 2021 retain a relative onset early in the 23rd hour on 4 October, followed by darkening around 22:40 and a flare at 23:15. No exact onset minute follows from the relative phrase.

The English page image in K2025, p. 38, gives 11 p.m., then about 10:40 p.m., then 11:15 p.m. Taken literally the middle clock label is 20 minutes earlier than the first. The word “about” leaves the actual precision unknown. This result diagnoses an ordering problem in the text. It does not date an event to the minute or establish who introduced the difference. K2025 cites the Simferopol chapter, which is a separate publication from the Priroda article. Two Russian summaries in 2009 and 2017 give yet another onset of 23:30, without a corresponding three-part timeline. Preserve those separately.

A 2014 conference abstract links a similar white-to-red change and a display lasting over an hour to the September night at Sudak and Yalta. The matching description is a lead for further citation tracing. Different named places and missing witness details prevent a firm identification.

## Reproduction

Python 3.12.16, standard library. Run from the repository root.

~~~sh
python compare.py --details
python dated_reports.py
python -m unittest discover -s tests -v
~~~

The production comparison retains all nine seed labels and adds zero rows. For the invalid comparison only, append the endpoints of the October window as two artificial September points at Yevpatoria. This deliberately combines a month error and a point-versus-interval error.

| In-memory input | Eligible cross-place pairs | Exact | Within 1 min | Within 5 min | Within 10 min |
|---|---:|---:|---:|---:|---:|
| Nine seed points | 26 | 2 | 2 | 3 | 8 |
| Deliberately invalid 11 points | 40 | 2 | 2 | 3 | 8 |

All qualifying identities also stay unchanged. Each artificial point gets seven possible partners elsewhere. The closest is 03:00 versus 03:17 at Lukull, a 17-minute gap. Even the fraction of eligible pairs matching exactly therefore changes from 2/26 to 2/40 while the count stays fixed. Neither ratio estimates a probability. At Yevpatoria itself only 02:48 lies inside the 01:00–03:00 clock window. This coincidence does not connect the months.

## Review and next evidence

AI assistants searched separately for the chart and dated group. The main review checked cited passages and the English p. 38 image. All readers had exposure to the working hypotheses. There was no independent human or blind facsimile review. No inference about gas composition, physical event count or exact clock offsets is supported.

Priorities are the images of P1928 col. 535 and R2024 p. 65, the original newspaper item behind Nikonov's October summary, and the actual survey chart on p. 52. Check the full Simferopol chapter for the wording of the Sudak sequence before assigning a translation error. Preserve any new transcription beside this ledger.
