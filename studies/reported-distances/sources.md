# CV4 · Distance passages and checks

[Report](result.md) · [Initial plan](plan.md) · [Earlier register](../clock-variants/sources.md)

Accessed 21 December 2026. Original rights remain with the respective owners. No articles, chapter files, images or original logs are redistributed.

## Main chain

1. [Priroda, 1928, no. 6](https://djvu.online/file/lyL8YWrd7EEmr), Russian OCR. Dvoychenko, cols. 534–535, list of three places. Separately, S. P. Popov, *Mud Volcanoes*, cols. 541–554. Find the signed heading and the paragraph immediately before the reference to Skvortsov's expedition, near the 551–552 spread. The strip is described in miles from shore. Popov reports an explanation proposed by local geologists and expresses reservations. The [HIGEO bibliography](https://dev.higeo.ru/view?id=1434&type=person) confirms the article and column range. The exact column requires an image check.
2. B1994, Shnyukov, Mitin and Tsemko, [Catastrophes in the Black Sea](https://djvu.online/file/bGODRDvPAfOy6), Russian OCR, p. 12, immediately before the five-second Lukull report. The kilometre gloss is present by this edition.
3. S2021, Shnyukov and Kobolev, [Ukrainian text](https://www.researchgate.net/publication/359830266_FIRE_GAS_PLUMES_DURING_THE_1927_YALTA_EARTHQUAKES), [DOI](https://doi.org/10.15407/gpimo2021.04.003), pp. 9–10, refs. 29–30. The earlier and later Popov works are listed separately. The authors note poor reliability of distances.
4. R2024, Rybak et al., [Ukrainian text, pp. 65–66](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=4), [DOI](https://doi.org/10.15407/gpimo2024.01.063), ref. 12. On p. 66 compare the first paragraph with the sentence after the clock pair. These prose passages do not depend on reconstructing the flattened table.
5. K2025, Kobolev and Yanko, [English text, p. 36](https://journals.uran.ua/geofizicheskiy/article/download/320991/313534#page=6) and [p. 47](https://journals.uran.ua/geofizicheskiy/article/download/320991/313534#page=17). The paper lists both 1969 and 1928, uses the 1969 attribution in this passage and cautions about distances immediately after the comparison.

## Citation check and controls

- [Geology of the USSR, vol. VIII, Crimea, part I](https://djvu.online/file/tvpkjAoDGmYKf), Moscow, 1969. Contents entry for chapter VII, pp. 447–459, credits I. I. Popov. The following chapter starts at 460. The indexed Russian text from the chapter VII heading to just before chapter VIII covered 604 numbered lines in the reader (22841–23444). For a local repeat, save only that text as UTF-8 outside Git, keeping line breaks without reader line numbers. Run `python distance_references.py --chapter /path/to/chapter.txt`. The script folds case, joins hyphenated line breaks and counts literal search stems. The heading and year check only screens input. OCR versions can vary. This was a lexical search followed by inspection of the earthquake discussion, not a proof of absence.
- [Nikonov, Priroda 9, 2002, p. 16](https://priroda.ras.ru/pdf/2002-09.pdf#page=18), Russian, conclusion after the Lower Kermenchik account. R2024 p. 65 and K2025 p. 36 carry the visibility estimate forward.
- [Shnyukov and Kobolev, 2013, p. 134](https://gpimo.nas.gov.ua/sites/default/files/134-140.pdf#page=1), Russian review, opening paragraph. The dimensions in this retelling are not used to convert the offshore distance.
- EMBLAS, *Secrets of the Black Sea*, question 5 on the possibility of setting the sea on fire. Compare the [Ukrainian web chapter](https://emblasproject.org/secrets-of-the-black-sea-ukr) with the [English book, Kyiv 2020, PDF p. 14](https://emblasproject.org/wp-content/uploads/2020/08/Secrets-of-the-Black-Sea.pdf#page=14). Same three lights, Popov attribution and stranded vessel narrative. English indexed text only, page image not verified.

## Unit and geographic references

[NIST SP 811, appendix B.8](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8) gives the two modern mile factors. The spherical model uses 6,371 km from the [NASA Earth Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html), volumetric mean radius. The city points are the [UNGEGN city record](https://ungegn.un.org/dashboard/cities/details?id=1188) and [Mapcarta city entry](https://mapcarta.com/Sevastopol). The shared cape point uses the [Mapcarta cape entry](https://mapcarta.com/13750888). Mapcarta aggregates OpenStreetMap, GeoNames, Wikidata and other sources. The two distances share an endpoint and are not independent estimates. See [the script](../../distance_references.py) for the inputs and haversine calculation.

## Related correction to the earlier register

The CV1 G2009 note called the Lukull flash time missing. More precisely, the sentence contains 22:15 and describes a light immediately after the earthquake, without separately identifying the time standard or a distinct flash clock reading. The [CV3 source record](../clock-basis/sources.md) supersedes that shorthand. No silent edit to the original transcription was made.
