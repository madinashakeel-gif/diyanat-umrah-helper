# Diyanat Travels — Daily report, 31 Dec 2026 (automatic run)

Nothing was uploaded, published, posted or emailed. No new message from Shakeel since 29 Dec.

## اردو خلاصہ (شکیل صاحب کے لیے)

- آج کے 6 نئے مضامین تیار ہیں (پانچواں بیچ، 31 دسمبر کے ڈیٹا سے)۔ اب تین بیچ (18 مسودے) آپ کی منظوری کے منتظر ہیں۔
- **میرے جنریٹر میں ایک غلطی ملی اور ٹھیک کر دی:** نئے صفحات پر گروپوں کی تعداد لائیو فہرست سے کم لکھی جا رہی تھی (21 میں سے 9 صفحات پر)۔ ٹیسٹ نے اسے اپ لوڈ سے پہلے پکڑ لیا۔ اب تمام 21 صفحات درست ہیں۔
- اپ لوڈ والی تمام فائلیں آج کے ڈیٹا سے دوبارہ بنائی گئی ہیں۔ لائیو سائٹ کا ڈیزائن کل سے نہیں بدلا۔
- سائٹ کے تین کھلے مسائل ویسے ہی ہیں؛ اپ لوڈ والی فائلیں ابھی لائیو نہیں ہوئیں۔
- میں نے کچھ بھی شائع یا اپ لوڈ نہیں کیا۔

---

## 1. Today's six drafts (`out/articles/2026-12-31/`)

| Platform | Title | Words | Links to |
|---|---|---|---|
| Blogger | When Does the Umrah Season End in 2027? The Three Dates Pakistani Pilgrims Should Know | 477 | Umrah 2027 page, departures list |
| WordPress.com | Ramadan Umrah 2027 from Pakistan: Expected Dates and What the Groups Cost | 544 | Ramadan page, February page |
| Substack | Umrah from Wah Cantt, Taxila and Attock: Everything Leaves from Islamabad. Here Is What That Looks Like | 514 | Wah Cantt page, Islamabad page |
| Medium | Umrah Rules for Pakistanis This Season: A Short Checklist of What Changed and What Did Not | 615 | New rules guide, visa guide |
| Hashnode | The Page Said 52, the List Showed 56: A Silent Filter Bug in a Static Page Generator | 689 | Home page, departures list |
| LinkedIn | Hajj or Umrah in 2027? How the Costs Compare for a Pakistani Family | 552 | Hajj 2027 guide |

None repeats an earlier topic. All eleven links returned 200 today. Prices come from the data regenerated on 31 Dec (382 groups). Dates, rules and Hajj figures come from your own dated pages, and each draft names the page and its date.

Findings you can use directly:

- **Ramadan premium:** groups leaving during Ramadan typically start at PKR 298,900, against PKR 272,200 for groups home before it begins. Groups that leave before Ramadan and return during it cost almost the same as non-Ramadan groups (PKR 276,100).
- **Season end:** your last departure on sale is 5 March 2027, and no group leaves after the 9 March visa deadline.
- **Islamabad:** 228 groups, with a departure on 57 of the 61 days between 2 January and 3 March.
- **Hajj against Umrah:** the government Hajj package is about 4.2 times the typical Umrah group price.

All six drafts carry a note asking you to confirm something. Four of them rest on facts from your own pages that are one to two months old:

| Draft | What to confirm |
|---|---|
| Blogger (season dates) | The three Ministry dates on your Umrah 2027 page (dated 27 Oct) have not changed |
| WordPress.com (Ramadan) | Expected Ramadan and Eid dates on your Ramadan page (dated 17 Dec) |
| Medium (new rules) | Nothing in your new-rules guide (dated 27 Oct) has changed, especially the airport vaccination checks |
| LinkedIn (Hajj cost) | The Hajj figures in your guide (dated 26 Nov) are still current |
| Substack (local guide) | Office hours wording: the Wah Cantt page says open every day 9–8 with a Friday break; `llms.txt` says Saturday–Thursday 9–8 and Friday 9–1 and 3–8 |
| Hashnode (bug story) | You are happy to publish an account of a bug in draft pages |

One earlier note is now closed: the 29 Dec Blogger draft said Ramadan is expected to begin in February 2027. Your Ramadan page gives 8 February, so that sentence is supported.

## 2. A fault in my page generator, found and fixed

Today's pre-upload test failed on 9 of the 21 new pages. The text on those pages gave a lower number of groups than the live list showed, for example 52 against 56 on the 14-day Islamabad page.

- **Cause:** the generator dropped any group that had no page in `sitemap-departures.xml`. Your data file was refreshed today but that sitemap is dated 30 Dec, so 20 new groups had no entry and were left out of the counts.
- **Fix:** the generator now counts every group in the data. A group without a page yet is shown in the table without a link.
- **Result:** all 21 pages now match the live list, with no errors.

Nothing wrong was uploaded, because nothing has been uploaded. The pages built on 29 and 30 Dec were correct on those days, when every group had a sitemap entry.

A side observation for your build: `sitemap-departures.xml` was a day behind the data this morning, so 20 departure pages were not yet listed for search engines.

## 3. Site check

| Item | Status today |
|---|---|
| Live design | Unchanged since 30 Dec. Hotel list pages, `llms.txt` and `sitemap-pages.xml` are identical to yesterday's copies. |
| Stale hreflang entries in `sitemap-pages.xml` | Still open; fixed file in the upload list |
| Empty alt text on hotel list photos | Still open (27 Makkah, 24 Madinah); fixed files in the upload list |
| Schema `telephone` shows only 0330 on some pages | Still open; needs your page template |
| Upload-list files | Not live yet; all still 404 |

All files in `out/site/` were rebuilt today from the 31 Dec data and tested. `out/UPLOAD-LIST.md` has today's dates.

## 4. Waiting for you

- Three article batches: 29, 30 and 31 Dec (18 drafts). If the queue reaches six unapproved batches, article writing pauses and only the site check continues.
- Upload of the files in `out/UPLOAD-LIST.md`.
- Posting the 12 approved articles. None has a published address in the index yet.
- PR pack details: full name, title, a quote in your own words, founding year and TAAP membership.

## 5. Files today

- `out/articles/2026-12-31/` — six drafts
- `out/articles/index.csv` — 30 rows
- `out/site/` — all upload files rebuilt
- `out/day5/build_combo_pages.py` — fault fixed
- `out/UPLOAD-LIST.md` — dates updated
- `out/2026-12-31-daily-report.md`

## 6. Next step

The automatic run continues tomorrow. The weekly report is due on 3 Jan 2027.
