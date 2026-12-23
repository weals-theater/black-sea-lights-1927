# Does the 01:40 cloud identify a lighthouse observer?

AR1 · 23 December 2026 · [Exploratory plan](plan.md) · [Search procedure](../../.agents/skills/autoresearch/SKILL.md)

**Unresolved.** Dvoychenko names Golubkov of the Omega estate. A later article explicitly names Yevpatoria lighthouse. None of the inspected passages identifies Golubkov as the observer there. The 03:40 description has a similar direction of motion, but no document checked joins it to the 01:40 account.

## What the search returned

The [witness register](../clock-variants/witnesses.csv) already includes the cloud as P1928-C. [CV1](../clock-variants/variants.csv) records the later moving fire as V18. The new check asks whether an intervening attribution connects the two. It also tests how easily an interval can be mistaken for a sighting.

| Step | Search or change | Result and decision |
|---|---|---|
| Local baseline | Search four registers for 01:40 and 03:40 | Four rows. P1928-C and V18 describe motion. V16 and [M02](../dated-reports/passages.csv) index the same figure caption. Count it once and exclude it from the point readings. |
| Follow references | Inspect named passages and the sources behind R2024 references 5 and 10 | N2002 puts the cloud in a Yevpatoria context. R2024 p. 70 explicitly names the lighthouse. Neither supplies the observer link. |
| Check a competing reading | Compare the moving object with the interval on R2024 p. 73 | The interval belongs to a different description. Matching its endpoint to 03:40 cannot identify a witness. |
| Countersearch | Search for `"Голубков" "Омега" "землетрясение" 1927 Евпатория` and `"Голубков" "Євпаторійського маяка" 1927` | No explicit station attribution to Golubkov surfaced. The [other digital chapter by Dvoychenko](https://krimoved-library.ru/books/chernomorskie-zemletryaseniya-1927-goda-i-sudbi-krima8.html) yielded no matches for the surname or estate in the text searched. Unindexed records remain open. |

## Five passages about motion and one negative control

| ID and source | Local date and clock label | What the passage supports |
|---|---|---|
| AR1-P · [P1928, col. 535](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/014.webp) | No date beside the cloud. `1 ч. 40 м.` | Golubkov of the Omega estate describes a luminous cloud moving quickly from the north, brighter on its western side. The affiliation does not fix his viewing position. The [preceding column](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/013.webp) lists Yevpatoria at 02:48 and 03:15. |
| AR1-N · [Nikonov, 2002, p. 17](https://priroda.ras.ru/pdf/2002-09.pdf#page=18) | Main-shock context. `01 ч 40 мин` | A luminous cloud moves north to south in a passage about flashes near Yevpatoria. The earlier four-time quotation ends before this passage. No named observer or explicit lighthouse here. |
| AR1-R1 · [Rybak et al., 2024, p. 66](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=4) | No date repeated in the cloud sentence. `1 год 40 хв` | Rapid movement from the north and the brighter western part recur. The next sentence concerns a group at Yevpatoria. Keep the [October group](../dated-reports/result.md) separate. |
| AR1-R2 · [Same article, p. 70](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=8) | `12 вересня 1927 р.`, `1 год 40 хв` | The authors describe a flame moving north to south as seen from Yevpatoria lighthouse. They do not identify Golubkov. |
| AR1-K · [Kobolev and Yanko, 2025, p. 39](https://journals.uran.ua/geofizicheskiy/article/download/320991/313534#page=9) | `September 12, 1927`, `3:40 am` | A possible explanation for a north-to-south fire phenomenon. No named witness or explicit observing post in this sentence. |
| AR1-C · [R2024, p. 73, Fig. 7](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=11) | `12 вересня`, `3 год 30 хв — 3 год 40 хв` | Control. A window describing the largest phenomenon in a caption about Lukull and Sevastopol. The closing minute is not a second point observation. |

The [R2024 table, p. 65](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=3) credits Dvoychenko. Its footnote mentions two-kilometre flashes and cites Nikonov. [References 5 and 10](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=12) identify those publications. We used the prose for the station attribution because the indexed table loses row alignment. One article supplies both AR1-R1 and AR1-R2. The two passages cannot establish independent testimony.

Two hours separate the written labels. The texts do not establish a common clock basis, a conversion, an editorial error or two distinct physical events. No original log was checked. A signed, dated report identifying Golubkov's observing location or matching message numbers could change the conclusion. The boat dispatch, interval, October group and nine seed mentions stay outside the five passages. No seed data changed.

## Reproduce the check

Python 3.14.6, standard library, from the repository root.

~~~sh
python3 .agents/skills/autoresearch/scripts/find_time.py 01:40 03:40
python3 compare.py --details
python3 -m unittest discover -s tests -v
~~~

The lookup returns candidate rows for explicit hours and minutes in the seed, CV1 witnesses, CV1 variants and CV2 passages. It can find interval endpoints. It skips uncertain OCR letters and hour-only fields. It does not query the web or search Markdown. Check the linked passages separately, including the surrounding date and note boundaries.

The lead AI reader had seen the source texts and labels before planning. P1928 was also checked on the page image. A second AI reader used the online texts without this result and agreed on the observer gap. N2002 and R2024 were checked in indexed text and K2025 in extracted PDF text. No human transcription or new eyewitness was obtained.
