# Diyanat Travels — Day 5: programmatic landing page templates

Date: 27 Dec 2026 · Nothing was uploaded, published or sent.

## اردو خلاصہ (شکیل صاحب کے لیے)

- **اہم: سائٹ کا ڈیزائن 24 سے 27 دسمبر کے درمیان بدل گیا ہے۔** اس لیے دن 1 اور دن 3 کی میری درست کی ہوئی فائلیں اب پرانی ہیں۔ انہیں اپ لوڈ نہ کریں؛ میں نے انہیں الگ فولڈر میں رکھ دیا ہے۔
- نئے ڈیزائن میں زیادہ تر پرانے مسائل خود ٹھیک ہو چکے ہیں۔ 6 چیزیں ابھی باقی ہیں (نیچے فہرست)۔
- **20 نئے صفحات تیار ہیں**، سب آپ کے لائیو ڈیٹا سے خودکار بنتے ہیں:
  - 10 صفحات "شہر + ایئر لائن" (مثلاً لاہور سے پی آئی اے عمرہ پیکج)
  - 5 صفحات "شہر + دن" (مثلاً اسلام آباد سے 21 دن کا عمرہ پیکج)
  - 5 صفحات "ہوٹل فاصلے کے حساب سے" (مثلاً حرم سے 500 میٹر کے اندر مکہ ہوٹل)
- ایک اسکرپٹ دیا ہے جو روزانہ یہ صفحات نئی قیمتوں کے ساتھ دوبارہ بنا سکتا ہے۔
- اسٹار ریٹنگ والی ہوٹل فہرستیں نہیں بنائیں کیونکہ آپ کے ڈیٹا میں اسٹار ریٹنگ موجود نہیں۔
- کچھ بھی اپ لوڈ نہیں ہوا۔

---

## 1. The live site was redesigned — earlier fixed files are superseded

Every page I had backed up on 24 Dec now differs on the live site: new CSS files under `/assets/web/`, a `<main>` landmark, new hotel list cards. My Day 1 and Day 3 fixed files were built on the old design, so uploading them would bring old pages back. I moved them to `out/superseded-old-design/` with a warning note.

I re-checked each earlier finding against the live site today.

| Earlier finding | Live today |
|---|---|
| 7 duplicate doctype lines on the home page | Fixed |
| llms.txt said WhatsApp "0330 only" | Fixed: both numbers, WhatsApp 0334 |
| Links to expired departures in 5 pages | Fixed: none found |
| `sitemap.html` relative link | Fixed |
| Slow hub page (9 blocking CSS files) | Now 4 CSS files; not re-measured |
| No `<main>` landmark | Fixed |
| `sitemap-pages.xml` lists `/umrah-price-in-pakistan/`, which redirects | **Still open** (2 entries) |
| `/ur/sitemap.xml` and `/ar/sitemap.xml` return 404 | **Still open** |
| B2B register and terms pages use WhatsApp 0330 | **Still open** |
| Urdu About page shows "wa.me/923303786333" | **Still open** |
| Hotel list photos with empty alt text | **Still open** (27 Makkah, 24 Madinah) |
| Schema lists only the 0330 phone as `telephone` | **Still open** |

Still valid and waiting for approval: `llms-full.txt` (prices dated 24 Dec; it should be regenerated on upload day) and the Umrah Budget Calculator. The calculator uses its own simple styling, not the new site header and footer.

## 2. What the site already had

The site is already programmatic: one page per city, per trip length, per airline, per month, and per group-ticket route. So I did not build flight-route pages; `/group-tickets/` already has 39. The gaps were combinations and distance lists.

## 3. The three templates

All three are produced by one script, `out/day5/build_combo_pages.py`. It takes a saved copy of a live page as the design shell, so header, footer, CSS and scripts are whatever the site uses on the day it runs. It only reads its inputs and only writes into the output folder.

| Template | Example address | Built today | Skipped (too few items) |
|---|---|---|---|
| City × airline | `/pia-umrah-packages-from-lahore/` | 10 | 8 |
| City × trip length | `/21-days-umrah-package-from-islamabad/` | 5 | 7 |
| Hotels by distance | `/makkah-hotels-within-500m-of-haram/` | 5 | 1 |

**Each departure page contains**

- The live departure list, pre-filtered by the same mechanism your city and airline pages use.
- A facts block from today's data: number of groups, lowest and highest starting price with links, dates by month, routes, lengths.
- A table of the ten lowest-priced departures, each linked to its departure page.
- Five answer-first FAQs with FAQ structured data, plus breadcrumb and price-range structured data.
- Links to the parent city and airline pages and to related combination pages.
- Both phone numbers, WhatsApp on 0334-3786333, and the licence number.

**Each hotel distance page contains** a nearest-first table of hotels with the distance and street shown on your hotel list page, list structured data, three FAQs and links to the other distance lists.

**Rules built into the script**

- Every number comes from `umrah-data.js` or the hotel list page. Nothing is typed by hand.
- A combination gets a page only above a minimum: 5 groups for airline pages, 10 for trip-length pages, 8 hotels for distance pages. Skipped combinations are listed in the manifest.
- Trip-length pages use the same day groups as your live filter: "14 days" covers 13–16 and "21 days" covers 20–22.
- Titles are at most 60 characters and descriptions at most 152.

**Not built: star-rating hotel lists.** Every hotel on your list pages is tagged with the same tier, so there are no star ratings to build from. [VERIFY] If you can supply ratings, the hotel template can produce those lists.

## 4. Testing

I loaded all 20 pages in a phone-width browser at their future addresses, using the live site's CSS, scripts and data.

- On all 15 departure pages the live list showed exactly the number of groups stated in the page text (for example 68 for PIA from Lahore, 140 for Saudia from Islamabad).
- No JavaScript errors and no sideways scrolling on any page.
- All structured data parses as valid JSON.
- None of the 20 addresses exists on the live site today, so nothing would be overwritten.

Not tested: Google's Rich Results validator (unreachable from this session), and the Urdu and Arabic versions.

## 5. Things to know before upload

- **Urdu and Arabic.** `ml.php` serves `/ur/` and `/ar/` copies of every English page automatically, so these 20 pages will get them too. New sentences will stay in English until they are added to the translation dictionary. The pages carry hreflang tags like the rest of the site.
- **Daily refresh.** Prices and counts in the text are a snapshot. The script should run after `umrah-data.js` is regenerated each day, like your other facts blocks.
- **When a combination empties.** If a page falls below the minimum the script stops building it; the old page should then redirect to its city page.
- **Sitemap and links.** `out/site/_combo-pages-sitemap-entries.xml` has the 20 entries to add. The pages link to each other, but city and airline pages should also link down to them.
- **Search demand is unverified.** Without Search Console data I chose combinations by how many live departures they have, not by search volume.

## 6. Files

| File | What |
|---|---|
| `out/day5/build_combo_pages.py` | The generator |
| `out/site/<20 folders>/index.html` | The generated pages |
| `out/site/_combo-pages-manifest.csv` | Every combination: built or skipped, item count, lowest price, title, description |
| `out/site/_combo-pages-sitemap-entries.xml` | Sitemap entries for the 20 pages |
| `out/superseded-old-design/` | Day 1 and Day 3 files, not for upload |

## 7. Needs your approval or input

1. Approve the 20 pages, or tell me which templates to drop.
2. Decide whether the generator should be added to the daily CRM build.
3. Confirm you want the six still-open items in section 1 re-done on the new design.

## 8. Next step (Day 6)

Article factory, first batch: one article each for Blogger, WordPress.com, Substack, Medium, Hashnode and LinkedIn, with the CSV index.
