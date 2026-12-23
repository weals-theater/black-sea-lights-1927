# CV4 · The two meanings of 55 km

21 December 2026 · [Prior plan](plan.md) · [Sources and reproduction notes](sources.md) · [Code](../../distance_references.py)

**Do not use 55 km as a measured distance between the reporting stations.** The 1928 text by S. P. Popov describes a luminous strip **30 miles from shore**. One page of a 2024 paper assigns **55 km** to that offshore estimate and also to the spacing of the lighthouses. These quantities have different endpoints. The second one is hard to reconcile with the geography of the two places named immediately beforehand.

## What the publications say

The table preserves the units in the relevant passages using English labels. The dates below are publication years. Repetition in this table is evidence about the transmission of a claim. There are no independently authenticated station measurements in it.

| Passage | Distance from shore | Distance between observers | Attribution in the passage |
| --- | --- | --- | --- |
| Dvoychenko 1928, cols. 534–535 | Neither distance given in the list | None | Dimensions estimated visually are a different quantity |
| S. P. Popov 1928, near col. 552 | 30 miles | None | Three lighthouses, no individual observers or measurement method |
| B1994, p. 12 | 30 miles (55 km) | None in the quotation | S. P. Popov |
| S2021, p. 9 | 30 miles (55 km) | 50–60 km | S. P. Popov, 1928, for the strip |
| R2024, p. 66 | 30 miles (55 km) | 55 km | I. I. Popov, ref. 12, 1969, for the strip |
| K2025, p. 36 | 30 miles (55 km) | 50–60 km | G. I. Popov, 1969, for the strip |

The station sentence in each of the last three works follows the comparison of Cape Lukull and Sevastopol at 03:32 and 03:41. That makes this the most natural pair to test. The larger discussion mentions a third station, Yevpatoria. A general description of station spacing is possible. The sources supply no surveyed endpoints for the 55 km sentence. **The 50–60 km range already appears in 2021. Its midpoint is 55 km.** This provides an alternative to a direct transposition of the offshore number. No copying pathway is established.

### A citation test

S. P. Popov's signed 1928 article and Dvoychenko's list are different texts in the same issue. The former gives the distance. The latter supplies the clock labels. Neither passage establishes that the strip corresponds to a particular minute.

The 1969 volume credits chapter VII to **I. I. Popov** in its contents. Its subject and page range agree with the citation despite the initials in K2025. The OCR search recovered 16 instances of 1927 and none of ten terms or stems for the cape, lighthouses, miles, strip, fire and light. We could not verify the attribution to this chapter. OCR omissions, figures or another edition remain possible. The positive passage in the 1928 text is stronger evidence of the wording than a negative keyword test.

### Other distances that must stay separate

- A Ukrainian EMBLAS chapter gives 30 miles (55 km) from shore. The indexed English edition of the same outreach series gives **5.5 km** in the parallel sentence. The surrounding details track each other. Keep these as two renderings in one family. The factor of ten warrants checking the printed English page before diagnosing a decimal error.
- A 2013 review attributes a width up to **30 metres** and height up to 500 m to an account associated with Popov. Width is a different variable. The passage in his 1928 article does not establish personal observation or those dimensions.
- Nikonov's **60–70 km** concerns an inferred visibility distance from an inland report. Neither the offshore range nor the separation of two coastal observers follows from it.

## Numerical challenge

Using modern units for comparison, 30 nautical miles are **55.56 km**, while 30 international land miles are **48.28032 km**. The first is closer to 55. It would round to 56 at the nearest kilometre. The printed unit is unspecified, and no conversion establishes the historical accuracy of the estimate.

For a deliberately coarse geography check, measure a spherical arc from a published cape point to two alternative city points. The results are **26.76 km** using UNGEGN and **26.23 km** using Mapcarta for the city. These are modern geographic proxies. They are not historical observer locations or a reconstruction of the lights.

By the triangle inequality, the sum of the two displacements from the chosen proxies to the actual endpoints would have to be at least the absolute difference between the proposed separation and the proxy distance. With the UNGEGN city point this requires **at least 28.24 km** in total for a 55 km separation, or **23.24 km** even for 50 km. Values are rounded. Changing the city reference moves the calculation by about half a kilometre. The two proxies give a sensitivity check, not an uncertainty interval.

A dated station list or original chart naming different endpoints could change this assessment. The passage alone cannot distinguish an alternate station pair, generalization across three sites, an approximate estimate or an editorial error. None of these checks shows that the observations describe the same event, identifies a cause, or relocates any historical observation.

## Reproduction and review

From the repository root, use CPython 3.12.16 with the standard library.

```sh
python compare.py --details
python distance_references.py
python -m unittest discover -s tests -v
```

The optional text search is described in the [source notes](sources.md). All five planned publication groups were checked, retaining the negative comparison in the Dvoychenko list and adding Popov from the same issue. The 1969 attribution check, parallel editions, 2013 account and visibility example are exploratory extensions. Multiple AI readers located the same published wording. The numerical arc was also checked with the spherical law of cosines. There is no independent survey or image-level verification of the early OCR in this study. All nine seed rows are unchanged.
