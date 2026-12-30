# Diyanat Travels — Daily report, 30 Dec 2026 (automatic run)

Nothing was uploaded, published, posted or emailed. No new message from Shakeel since the 29 Dec batch.

## اردو خلاصہ (شکیل صاحب کے لیے)

- آج کے 6 نئے مضامین تیار ہیں (چوتھا بیچ، 30 دسمبر کے ڈیٹا سے)۔ اب دو بیچ (12 مسودے) آپ کی منظوری کے منتظر ہیں۔
- **لائیو سائٹ کے ٹیمپلیٹ 29–30 دسمبر کو بدل گئے**، اس لیے اپ لوڈ والی تمام فائلیں آج دوبارہ بنا کر ٹیسٹ کی ہیں۔ پرانی کاپیاں استعمال نہ کریں۔
- ایک مسئلہ آپ کی طرف سے حل ہو گیا: کیلکولیٹر صفحے پر اب "218,000 سے" نہیں لکھا۔ باقی تین ویسے ہی ہیں۔
- اپ لوڈ فہرست کی فائلیں ابھی لائیو نہیں ہوئیں۔
- میں نے کچھ بھی شائع یا اپ لوڈ نہیں کیا۔

---

## 1. Today's six drafts (`out/articles/2026-12-30/`)

| Platform | Title | Words | Links to |
|---|---|---|---|
| Blogger | Child and Infant Prices in Umrah Packages from Pakistan: What Families Actually Pay | 478 | Family page, departures list |
| WordPress.com | How Many Nights in Makkah and How Many in Madinah? The Split in 385 Umrah Packages | 556 | Hotels by distance, Umrah hub |
| Substack | Your Umrah Flight Probably Leaves at an Awkward Hour. Here Is How to Plan for It | 620 | Departures list, contact page |
| Medium | How Fast Do Umrah Prices and Seats Change? We Compared the Same List Two Days Apart | 618 | Departures list, price page |
| Hashnode | Responsive Images on a Static Site: srcset, sizes and a 40-Line Pillow Script | 800 | Makkah hotels, home page |
| LinkedIn | A Handful of Hotels Carry Most Group Umrah Packages. What That Means for Buyers | 525 | Hotels by distance |

None repeats an earlier topic. All eleven links returned 200 today. Figures come from the data file regenerated on 30 Dec (385 groups); the Medium piece also uses the 28 Dec file.

Findings you can use directly:

- **Children:** a child without a bed typically costs about 86% of the adult sharing price; an infant about one third. Child and infant prices on Saudia groups are clearly lower than on PIA or AirSial groups.
- **Two-day change (28 → 30 Dec):** groups 401 → 385; seats left 11,577 → 10,900. 33 future departures left the list and 18 new ones appeared. One group in seven changed price, by a typical PKR 5,000.
- **Flight times:** 139 of 385 groups leave Pakistan between midnight and 6 am.
- **Hotels:** only 24 Makkah hotel names sit behind 3,912 hotel options, and the five most-used carry 86% of them.

Five of the six drafts carry a note for you:

| Draft | What to confirm |
|---|---|
| Blogger (child and infant prices) | The age limits for "child" and "infant", and that the child price means a child without a bed |
| Substack (flight times) | The general tips: reaching the airport about four hours early, hotel rooms usually given in the afternoon |
| Medium (two-day change) | Optional: the real reasons groups leave the list. The draft says the data does not show them. |
| Hashnode (responsive images) | You are happy to show the site's image markup and the script in public |
| LinkedIn (hotel concentration) | The sentence that suppliers contract rooms for a season and pair them with many flights |

## 2. The live site changed, so the upload files were rebuilt

Between 29 and 30 Dec the live page templates changed: new versions of three CSS files, and the analytics script now loads later. Your `llms.txt` was also edited. The files I prepared on 29 Dec no longer matched the live pages, so I rebuilt all of them today from fresh copies:

| Item | Result |
|---|---|
| 21 programmatic pages | Rebuilt on today's template and data. Same 21 addresses. All loaded in a phone-width browser with no errors, and the departure count in the text matched the live list on all 16 departure pages. |
| `llms-full.txt` | Prices from the 30 Dec data |
| `llms.txt` | Today's live file plus the one added line |
| `sitemap-pages.xml` | Today's live file with the two hreflang entries repointed and 22 addresses added |
| Hotel list pages | Today's live pages with the 51 alt texts filled; 60 cards render on each |

Originals are in `backup/2026-12-30/`. `out/UPLOAD-LIST.md` is updated. The list of files is the same as before; only their contents are newer.

This is the second template change in a week. It confirms the caution in the upload list: the hotel list pages, `llms.txt` and the sitemap are only safe to upload on the day they were built. I added `out/day5/refresh_upload_extras.py`, which rebuilds those four files in one step after the page generator.

## 3. Open site items

| Item | Status today |
|---|---|
| `/umrah-cost-calculator/` said "from PKR 218,000" | **Fixed by you.** The description no longer states a price. |
| Stale hreflang entries in `sitemap-pages.xml` | Still open; fixed file in the upload list |
| Empty alt text on hotel list photos | Still open (27 Makkah, 24 Madinah); fixed files in the upload list |
| Schema `telephone` shows only 0330 on some pages | Still open; needs your page template |
| Upload-list files | Not live yet; all still 404 |

## 4. Waiting for you

- Two article batches: 29 Dec and 30 Dec (12 drafts).
- Upload of the files in `out/UPLOAD-LIST.md`. Tell me the day you plan to upload and I will rebuild them that morning.
- Posting the 12 approved articles. The first, on Blogger, was pencilled in for today.
- PR pack details: full name, title, a quote in your own words, founding year and TAAP membership.

## 5. Files today

- `out/articles/2026-12-30/` — six drafts
- `out/articles/index.csv` — 24 rows
- `out/site/` — all upload files rebuilt
- `out/day5/refresh_upload_extras.py`
- `out/UPLOAD-LIST.md` — dates updated
- `backup/2026-12-30/`
- `out/2026-12-30-daily-report.md`

## 6. Next step

The automatic run continues tomorrow. The weekly report is due on 3 Jan 2027.
