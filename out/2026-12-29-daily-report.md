# Diyanat Travels — Report, 29 Dec 2026

Nothing was uploaded, published, posted or emailed by me. Uploading and posting stay with you and your team.

## اردو خلاصہ (شکیل صاحب کے لیے)

- آپ کی منظوری کے بعد **اپ لوڈ کے لیے فائلیں** آج کی لائیو سائٹ کے مطابق دوبارہ بنا کر ٹیسٹ کر دی ہیں: 21 نئے صفحات، بجٹ کیلکولیٹر، llms-full.txt، اور 4 درست شدہ فائلیں۔ مکمل فہرست `out/UPLOAD-LIST.md` میں ہے۔
- **میں خود اپ لوڈ یا پوسٹ نہیں کرتا۔** اپ لوڈ آپ کی روزانہ سِنک میں ہوگا، اور مضامین کوئی شخص لاگ اِن ہو کر پوسٹ کرے گا۔
- **ایک تصحیح:** میں نے پہلے لکھا تھا کہ B2B صفحات اور اردو About صفحے پر واٹس ایپ نمبر غلط ہے۔ یہ میری جانچ کی غلطی تھی؛ وہ پہلے ہی ٹھیک ہیں۔
- پانچ مضامین میں ایک ایک بات پوسٹ کرنے سے پہلے دیکھنے والی ہے (نیچے جدول میں)۔
- PR کے لیے آپ کا پورا نام، عہدہ اور اپنے الفاظ میں ایک جملہ ابھی درکار ہے۔

---

## 1. Upload-ready files

Everything in `out/site/` was rebuilt today from the live site. The full file-by-file list, with cautions and test results, is in `out/UPLOAD-LIST.md`.

| Item | Count | Status |
|---|---|---|
| Programmatic pages | 21 | Rebuilt on today's live design from the 28 Dec data. One more than on Day 5: 21 days from Karachi now has enough departures. |
| Umrah Budget Calculator and its embed copy | 2 | Unchanged since it was tested on 25 Dec |
| `llms-full.txt` | 1 | Price tables regenerated: 401 groups, lowest PKR 207,000 |
| `llms.txt` | 1 | Live file plus one line pointing to the full file |
| `sitemap-pages.xml` | 1 | Two stale hreflang entries repointed; 22 addresses added |
| Hotel list pages | 2 | 51 empty alt texts filled with the hotel name |

All 21 pages and both hotel lists loaded without errors in a phone-width browser test, and the departure count in the text matched the live list on all 16 departure pages. The Google Rich Results test and the Urdu and Arabic versions were not tested.

Two cautions:

- **Same-day files:** the hotel list pages and the sitemap are rebuilt by your own scripts, so my copies are only safe for a same-day upload. The lasting fix is the same small change in your build.
- **Price snapshot:** the prices written into the new departure pages are from 28 Dec. They drift from the live list until the generator runs with each daily data refresh.

Originals of the four replaced files are in `backup/2026-12-29/`.

## 2. A correction to my earlier reports

On Day 5 and in the 28 Dec report I listed these as still open:

- B2B register and terms pages using WhatsApp 0330
- Urdu About page showing a WhatsApp link to 0330

Both were wrong. My check counted the phone-call links for 0330, which are correct, as WhatsApp links. Checked properly today, every WhatsApp link on those pages points to 0334-3786333, and both phone numbers are shown.

The 404 on `/ur/sitemap.xml` and `/ar/sitemap.xml` is also closed: no page links to those addresses any more.

Open site items now:

| Item | Status |
|---|---|
| Stale hreflang entries in `sitemap-pages.xml` | Fixed file ready (section B of the upload list) |
| Empty alt text on hotel list photos | Fixed files ready (section B of the upload list) |
| Schema `telephone` shows only 0330 on some pages | Needs a one-line change in your page template; I have no file for this |
| `/umrah-cost-calculator/` says "from PKR 218,000" | Needs your build; today's lowest is PKR 207,000 |

## 3. Articles

You approved all 12 drafts. I have not changed the draft files or the index yet. To post one, a person logs in to the platform, pastes everything below the header block, and then writes the published address in the `published_url` column of `out/articles/index.csv`.

Five drafts carry a note in their header about one thing to look at before posting. Your approval covers the text; these are facts only you can confirm:

| Draft | What to look at |
|---|---|
| Medium, 27 Dec (visa cost) | Visa, insurance and food-voucher figures come from your 25 Oct 2026 visa guide. Confirm they still hold. |
| Substack, 27 Dec (family budget) | Uses the same visa figures. |
| LinkedIn, 27 Dec (licence check) | Says the Punjab online record did not yet list Rawalpindi, Attock, Wah Cantt and Taxila agencies. That was true on 26 Oct 2026; re-check the record. |
| Hashnode, 27 Dec (static site) | Describes how your site is built. Confirm the description is accurate and that you are happy to say this in public. |
| Hashnode, 28 Dec (llms.txt) | Quotes the opening of your `llms.txt`. Same question. |

The two Blogger pieces state their data date in the text. If either is posted more than about a week late, ask me for refreshed figures first.

## 4. PR pack

Approved, but it cannot go out yet. I will not fill these in by guessing:

- **Spokesperson:** full name and job title.
- **Quote:** one or two sentences in your own words for the press release.
- **Founding year and TAAP membership:** your `llms.txt` says 2024 and membership number D00080. Confirm both for the fact sheet.
- **Media contacts:** each outlet's contact must be taken from its own contact page before anything is sent.

## 5. Files today

- `out/UPLOAD-LIST.md`
- `out/2026-12-29-daily-report.md`
- `out/site/` — 21 page folders, `umrah-budget-calculator/`, `makkah-hotels/`, `madinah-hotels/`, `llms.txt`, `llms-full.txt`, `sitemap-pages.xml`
- `backup/2026-12-29/` — live originals of the four replaced files

## 6. Next step

Your team uploads from the list when you are ready and tells me; I then check every new address on the live site. The automatic daily run continues with a new article batch and the site check.
