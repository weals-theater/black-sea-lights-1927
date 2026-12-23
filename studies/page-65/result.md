# Which times belong to each station on page 65?

ML2 · 23 December 2026 · [Exploratory plan](plan.md) · [Library PDF, p. 65](https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf#page=3) · [Can we inspect the two naval files?](archive.md)

**Sevastopol and Cape Lukull share only 03:41 in the printed table.** The preceding pair reads **03:32 at Sevastopol** and **03:31 at Lukull**. The library copy lets us check the station boundaries that [ML1](../minute-lineage/result.md) had to assume. We still do not know which minutes the watchkeepers recorded.

## Reading the four columns

Rybak and colleagues date the table to `12 вересня 1927 р.` (12 September 1927). Its heading cites [Dvoychenko, reference 5](https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf#page=12). The columns give time, place, description and notes. Below the header, vertical rules separate columns. There are no horizontal rules between observations.

Read down the first two columns together. Each place name starts level with a time. Extra space separates the blocks. These are the printed labels in order. Line positions are measured in PDF points from the top of page 3.

| Place or context | Printed time column | Line tops |
|---|---|---|
| Sevastopol, Konstantinovsky Ravelin, main shock | `0 год 17 хв (?)` | 436.26 |
| Same block, later flashes | `3 год 23 хв`, `3 год 32 хв`, `3 год 41 хв` | 468.66, 479.46, 490.26 |
| Cape Lukull lighthouse | `0 год 43 хв`, `3 год 17 хв`, `3 год 31 хв`, `3 год 41 хв` | 544.26, 555.06, 565.86, 576.66 |
| Yevpatoria lighthouse | `1 год 40 хв*`, `2 год 48 хв` | 598.26, 609.06 |
| No repeated place name, one interval across two lines | `1 год 00 хв — 3 год 00 хв` | 630.66, 641.46 |

The question mark follows 00:17 in the first row. The Lukull place name starts beside 00:43. Three more times follow at 10.8-point intervals. The gap from the second 03:41 to the Yevpatoria heading is twice that spacing.

**Where this method fails.** The Sevastopol descriptions continue for three lines below the first 03:41. The 520 m height and one nautical mile width are above the gap before Lukull. Their position does not tell us which minute to choose. One description of 500 m by 2 km accompanies the four Lukull times. Assigning a separate size to each flash would require more evidence.

## The time of the main shock

The [first row on p. 65](https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf#page=3) puts the triple flash at `0 год 17 хв (?)`. The note says Dvoychenko mentions the main shock without giving a time. That holds for his paragraph about the light. Three passages in his 1928 article show why the distinction matters.

- [Col. 527](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/010.webp) places the earthquake on the night of 11–12 September 1927, `0 часов 15—17 мин.`
- [Col. 531](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/012.webp) gives `0 ч. 17 м.` (**00:17**) for the main shock in Sevastopol. Dvoychenko cautions that the comparison between towns depends on the observers’ clocks.
- [Col. 534](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/013.webp) places the triple flash at the main shock without giving a separate clock reading for the light. The nine later readings form a separate list.

[Rybak et al., p. 66](https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf#page=4) date the strongest shock to `11 вересня о 22 годині 25 хвилин` (**11 September, 22:25**). Their table is headed 12 September. The passages give no basis for converting 22:25 to 00:17 or for applying an offset to the station times. We keep both shock times outside the nine-reading comparison. The 1928 shock time could explain the tentative 00:17 in the table, but the authors do not say how they chose that minute.

## Three readings in one article

| Passage | Sevastopol | Cape Lukull | Exact overlap |
|---|---|---|---|
| [Table, p. 65](https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf#page=3), two late entries per place | 03:32, 03:41 | 03:31, 03:41 | 03:41 |
| [Comparison, p. 66](https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf#page=4), paragraph on 16 phenomena | 03:32, 03:41 | 03:32, 03:41 | Both |
| [Proposed explanation, p. 70](https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf#page=8), final paragraph | 03:31, 03:41 | 03:31, 03:41 | Both |

[CV1 entries V13–V15](../clock-variants/variants.csv) preserve the earlier text-only check. The image resolves the grouping left open in V13. The two prose passages disagree about the shared minute. The paper might be grouping observations a minute apart or drawing on different lists. Its wording cannot establish which reading came first at either post.

## Comparison with the 1928 list

[Dvoychenko, col. 534](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/013.webp) gives nine readings below Fig. 7. [Col. 527](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/010.webp) supplies the night of 11–12 September. No date is printed beside the list. Compare the seven entries from the two places in order, keeping the main shock separate. Times below are HH:MM with no clock correction.

| Seed IDs | P1928 | R2024 table | Change in minutes |
|---|---|---|---|
| P01–P03, Sevastopol | 03:23, **03:31**, 03:41 | 03:23, **03:32**, 03:41 | 0, +1, 0 |
| P04–P07, Cape Lukull | **00:42**, 03:17, 03:31, 03:41 | **00:43**, 03:17, 03:31, 03:41 | +1, 0, 0, 0 |

The two changes are at different places. A uniform addition of one minute to every printed time at either place fails its unchanged entries. Unknown seconds, rounding, editing and different underlying records remain possible. Allowing a one-minute difference gives two pairs. Requiring an exact match leaves one. Neither count establishes how many flashes occurred.

This is the pattern of [ML1's P02+P04 calculation](../minute-lineage/result.md#effect-on-the-nine-row-comparison). That calculation keeps both 1928 Yevpatoria entries and runs on nine mentions. It does not reconstruct the full 2024 table. All seed rows and earlier registers remain unchanged.

## Why Yevpatoria stays separate

- Of the two 1928 list entries, **02:48** appears on p. 65 and **03:15** is missing. The asterisk beside **01:40** points to a note about two-kilometre flashes citing Nikonov, reference 10. The [earlier cloud report](../moving-light/result.md) names Golubkov of Omega. The table supplies no name tying him to the lighthouse.
- The final interval sits under the September caption. Page 66 connects the hours and the group of over 20 people to Yevpatoria without repeating a date. [Dvoychenko, col. 535](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/014.webp) explicitly dates a similar account to **October 1927**, with no day. This supports [CV2's caution](../dated-reports/result.md) about combining the reports. Two groups on different nights remain possible.

## Reproduce the page check

For an independent reading, give a new reader only page 3 of the PDF. Ask them to mark each block's start and end, uncertainties and unmatched descriptions before showing the comparison. The three initial AI readers had seen the proposed readings. In a separate review on 23 December 2026, two new AI readers each received only the page image. Both placed 03:32 at Sevastopol and 03:31 at Lukull. Both declined to assign the 520 m description to a particular minute from alignment alone. This checks the reading of one publication. A blind human reading is still pending.

The [Vernadsky National Library of Ukraine copy](https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf) has 14 pages, printed pp. 63–76, 891,763 bytes. Two downloads with TLS certificate verification gave the [same SHA-256 as L1](../lukull-first/pages.md#retrieval-and-display). This supplies a trusted way to obtain the same file. It adds no independent witness.

~~~sh
mkdir -p scratch/page-65
curl -fLsS https://jnas.nbuv.gov.ua/j-pdf/gikkso_2024_20_1_8.pdf -o scratch/page-65/R.pdf
shasum -a 256 scratch/page-65/R.pdf
~~~

Expected SHA-256 is `e3070efa554a74090f98d4ab29b7ad81d2b71e20c52aea16de1842ceea01e4c0`. If it changes, check the edition and page image again. The original PDF and archive downloads stay outside the repository.

We rendered the page with pypdfium2 5.13.0 at 3.2×. For the optional coordinate check, use Python 3.12.16 with pdfplumber 0.11.9. Inspect the lines beside the rendered page, including the blank space between place groups.

~~~sh
python3 - <<'PY'
import pdfplumber
with pdfplumber.open("scratch/page-65/R.pdf") as pdf:
    for line in pdf.pages[2].extract_text_lines(return_chars=False):
        if 430 < line["top"] < 655:
            print(round(line["top"], 2), line["text"])
PY
~~~

The project checks use Python 3.14.6 and the standard library. In the P02+P04 run, P03–P07 is the only exact pair.

~~~sh
python3 compare.py --details
python3 minute_lineage.py
python3 -m unittest discover -s tests -v
~~~
