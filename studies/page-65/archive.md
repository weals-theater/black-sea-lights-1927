# Are the two naval files available as scans?

ML2 · 23 December 2026 · [Page 65](result.md) · [ML1 archive leads](../minute-lineage/records.md#retrieval-order)

**We found the inventory pages for both files. We could not confirm remote access to either file's contents.** Neither description identifies an original lighthouse watch log. The records could help distinguish observation times from the times messages were sent or received.

| Russian State Naval Archive (RGAVMF) | Inventory evidence | First request |
|---|---|---|
| [Р-180, inventory 1, file 788](https://rgavmf.ru/fond/r-180/opis-1/edhr-788) | [Inventory leaf 109, PDF p. 222](https://rgavmf.ru/sites/default/files/opis_pdf/r_180_1_full.pdf#page=222). Black Sea hydrometeorological correspondence, 5 October 1926 to 27 September 1927, 212 leaves. | Confirm the shelf mark and locate Skvortsov's report of 16 September. Ask for the full report, any post messages, enclosures and bearings chart. |
| [Р-397, inventory 1, file 424](https://rgavmf.ru/fond/r-397/opis-1/edhr-424) | [Inventory leaf 33, PDF p. 80](https://rgavmf.ru/sites/default/files/opis_pdf/r_397_1_full.pdf#page=80). Headquarters flagship historical journal, 6 July to 31 December 1927, 95 leaves. Title carried over from file 423. | Ask for entries from the evening of 11 September to noon on 12 September about incoming reports and the [05:00 boat departure](https://djvu.online/jpg1/b/G/O/bGODRDvPAfOy6/014.webp). Follow related references through 16 September. Ask what the mark СФ means for copying. |

**Why confirm the first shelf mark?** [Note 17 in the 1994 book](https://djvu.online/jpg1/b/G/O/bGODRDvPAfOy6/286.webp) cites fond 180 without the Cyrillic Р and **pages** 187–188. Ask the archive to map these to the present fond, numbered leaves and reverses. The [note marker on p. 12](https://djvu.online/jpg1/b/G/O/bGODRDvPAfOy6/013.webp) follows the reference to certificate 195 of 3 March 1988 introducing the report. The four times occur earlier in the authors' summary. The citation alone cannot tie them to file 788.

**What the crew reported.** The [published excerpt of Skvortsov’s report, p. 13](https://djvu.online/jpg1/b/G/O/bGODRDvPAfOy6/014.webp) gives the departure as `12 сентября в 5ч` (12 September, 05:00). They searched an area indicated by bearings from three points and saw drifting smoke. The excerpt does not identify which flashes prompted the trip or when the posts reported them.

## What the online index covers

[The Russian State Archive of Scientific and Technical Documentation](https://mail.rgantd.ru/news/news/poisk-svedeniy-o-predkakh-moryakakh-chernomorskogo-flota-dostup-k-dokumentam-cherez-gis-uiad/) reported 128 digitized files from Р-397, describing personnel records. We could not open the [official remote access system](https://online.archives.ru/) directly. We checked the [unofficial index](https://metrics.bugsex.com/gisuiad#rgavmf) separately.

The RGAVMF export contained 741 distinct shelf marks. **All 128 entries from Р-397 belonged to inventory 3.** File 424 needs inventory 1. There were no entries from Р-180. The other rows were fond 989, inventory 2 (373), fond 453, inventory 2 (212) and fond 1, inventory 1 (28). The latest addition date in that export was 9 October 2026. The index may lag the portal and says nothing about copies held offline.

## Repeat the index check

Use the public RGAVMF export linked by the index. The example uses curl 8.7.1 and Python 3.14.6. Save the retrieval date and compare the checksum before interpreting any change in coverage.

~~~sh
mkdir -p scratch/page-65
curl -fLsS 'https://docs.google.com/spreadsheets/d/e/2PACX-1vQ0OaI_w_liXdlkStRW7clqHLljs9TQPTulhw8dxobZ8VL1hakCFQT_jfbuBz6c9SXSd8K8gJeQdPVl/pub?gid=1212072325&single=true&output=csv' -o scratch/page-65/rgavmf.csv
shasum -a 256 scratch/page-65/rgavmf.csv
python3 - <<'PY'
import csv
from collections import Counter

with open("scratch/page-65/rgavmf.csv", encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
keys = {(r["Фонд"], r["Опись"], r["Дело"]) for r in rows}
print(len(rows), len(keys), max(r["Дата попадания в таблицу"] for r in rows))
print(Counter((fond, inventory) for fond, inventory, file in keys))
print(keys & {("Р-180", "1", "788"), ("Р-397", "1", "424")})
PY
~~~

The checked export had SHA-256 `9617914ac35dcf290e35fbcee3f3a0dde2f75c5e3b777da710be64873e019649`. The last line returned an empty set. If the export changes, check its column names, fond prefixes and availability flags before drawing a new conclusion.

The archive provides [enquiry instructions](https://rgavmf.ru/oformlenie-zaprosa) and a [digital copy request page](https://rgavmf.ru/zakaz-cifrovykh-kopiy-dokumentov). Ask whether the selected pages are available remotely and request separate estimates for those pages and the two whole files. Preserve headings, dates, message numbers, clock checks and written reverses. Availability, fees and delivery times remain unconfirmed. We sent no enquiry and placed no order.
