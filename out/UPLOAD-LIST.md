# Upload list — files in `out/site/` for the daily website sync

Prepared 29 Dec 2026 and rebuilt 31 Dec 2026 against the live site as it was that morning (the live page templates changed on 29–30 Dec). Claude has not uploaded anything. These files go up only through Shakeel's normal sync, after he has looked at them. `out/site/` mirrors `public_html/`.

## اردو خلاصہ

- یہ فہرست بتاتی ہے کہ `out/site/` کی کون سی فائل نئی ہے اور کون سی لائیو فائل کی جگہ لے گی۔
- 24 نئی فائلیں کسی موجودہ صفحے کو نہیں چھیڑتیں۔ 4 فائلیں لائیو فائلوں کی جگہ لیں گی؛ ان کی اصل کاپیاں `backup/2026-12-30/` میں ہیں۔
- ہوٹل لسٹ اور سائٹ میپ والی فائلیں صرف اسی دن اپ لوڈ کریں، یا یہی تبدیلی اپنے بلڈ اسکرپٹ میں ڈالیں۔
- `config.php`، `db.php` اور `umrah-data.js` اس فہرست میں شامل نہیں ہیں اور انہیں نہیں چھیڑا گیا۔

## A. New files (nothing on the live site is replaced)

All of these addresses returned 404 on the live site on 31 Dec, so nothing is overwritten.

| Path under `public_html/` | What it is |
|---|---|
| `pia-umrah-packages-from-islamabad/index.html` | City × airline page |
| `pia-umrah-packages-from-lahore/index.html` | City × airline page |
| `pia-umrah-packages-from-karachi/index.html` | City × airline page |
| `pia-umrah-packages-from-peshawar/index.html` | City × airline page |
| `pia-umrah-packages-from-sialkot/index.html` | City × airline page |
| `saudia-umrah-packages-from-islamabad/index.html` | City × airline page |
| `saudia-umrah-packages-from-lahore/index.html` | City × airline page |
| `saudia-umrah-packages-from-peshawar/index.html` | City × airline page |
| `airsial-umrah-packages-from-islamabad/index.html` | City × airline page |
| `airsial-umrah-packages-from-lahore/index.html` | City × airline page |
| `14-days-umrah-package-from-islamabad/index.html` | City × trip length page |
| `14-days-umrah-package-from-lahore/index.html` | City × trip length page |
| `21-days-umrah-package-from-islamabad/index.html` | City × trip length page |
| `21-days-umrah-package-from-lahore/index.html` | City × trip length page |
| `21-days-umrah-package-from-peshawar/index.html` | City × trip length page |
| `21-days-umrah-package-from-karachi/index.html` | City × trip length page (new today) |
| `makkah-hotels-within-500m-of-haram/index.html` | Hotel distance page |
| `makkah-hotels-500m-to-1km-from-haram/index.html` | Hotel distance page |
| `makkah-hotels-over-1km-and-shuttle/index.html` | Hotel distance page |
| `madinah-hotels-within-500m-of-masjid-nabawi/index.html` | Hotel distance page |
| `madinah-hotels-500m-to-1km-from-masjid-nabawi/index.html` | Hotel distance page |
| `umrah-budget-calculator/index.html` | Umrah Budget Calculator |
| `umrah-budget-calculator/embed/index.html` | Embed copy of the calculator (noindex) |
| `llms-full.txt` | Full reference for AI assistants; prices from the 31 Dec data |

That is 21 programmatic pages, 2 calculator files and 1 text file.

## B. Files that replace a live file

The live originals, as fetched on 30 Dec and unchanged on 31 Dec, are saved in `backup/2026-12-30/`.

| Path | Change | Caution |
|---|---|---|
| `llms.txt` | One line added, pointing to `llms-full.txt`. Nothing else differs from the live file. | Upload together with `llms-full.txt`. |
| `sitemap-pages.xml` | Two hreflang entries repointed from `/umrah-price-in-pakistan/` (which redirects) to `/umrah-package-price-in-pakistan/`. 22 new addresses added (the 21 pages and the calculator). 431 → 453 addresses. | If your build rewrites this file each day, make the same change in the build, or it will be lost. |
| `makkah-hotels/index.html` | 27 empty alt texts filled with the hotel name. No other difference from the live page. | Based on the 30 Dec live page. Upload the same day, or apply in the build. |
| `madinah-hotels/index.html` | 24 empty alt texts filled with the hotel name. No other difference from the live page. | Same as above. |

## C. Do not upload

- `_combo-pages-manifest.csv` and `_combo-pages-sitemap-entries.xml` — records only.
- Anything in `out/superseded-old-design/` — made for the old design.
- Nothing here touches `config.php`, `db.php` or `umrah-data.js`.

## D. What was tested, and what was not

| Check | Result |
|---|---|
| All 21 programmatic pages in a phone-width browser, using the live site's CSS, scripts and data | Passed: no script errors, no sideways scroll, structured data parses |
| Departure count in the page text against the live list on each page (16 departure pages) | Matched on all 16 |
| Both hotel list pages | 60 cards each, no empty alt text, no errors |
| `sitemap-pages.xml` | Valid XML |
| Budget calculator | Tested on 25 Dec; file unchanged since |
| Google Rich Results test | Not run (not reachable from here) |
| Urdu and Arabic versions of the new pages | Not tested; they only exist once the English files are live |

## E. After upload

1. Open three of the new pages on a phone and confirm the departure list appears.
2. Add links to the new pages from the matching city and airline pages, and to the calculator from the home page or the Umrah hub. Without links from existing pages they will be slow to rank.
3. The prices written into the 16 departure pages are a 31 Dec snapshot. Run `out/day5/build_combo_pages.py` and then `out/day5/refresh_upload_extras.py` after each daily data refresh, or the text will drift from the live list.
4. Urdu and Arabic copies appear automatically through the existing translation layer. New sentences stay in English until they are added to its dictionary.
5. Tell me once the files are live, and I will check each address on the live site.
