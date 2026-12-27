# Diyanat Travels — Day 6: article factory, first batch

Date: 27 Dec 2026 · Nothing was published, posted or sent. All six articles are drafts.

## اردو خلاصہ (شکیل صاحب کے لیے)

- **6 مضامین تیار ہیں**، ہر پلیٹ فارم کے لیے ایک: Blogger، WordPress.com، Substack، Medium، Hashnode اور LinkedIn۔
- ہر مضمون کا موضوع الگ ہے، اس لیے کوئی نقل شدہ مواد نہیں۔ ہر ایک میں آپ کی سائٹ کے ایک یا دو قدرتی لنک ہیں۔
- تمام اعداد آپ کے آج کے لائیو ڈیٹا یا آپ کی اپنی سائٹ کے گائیڈز سے لیے گئے ہیں۔ کوئی قیمت یا حقیقت خود سے نہیں بنائی۔
- **تین مضامین میں شائع کرنے سے پہلے تصدیق درکار ہے** (ویزا فیس، پنجاب لائسنس ریکارڈ، اور سائٹ کی تکنیکی تفصیل)۔
- میں نے کچھ بھی شائع نہیں کیا۔ آپ کی منظوری کے بعد کوئی شخص لاگ اِن ہو کر پوسٹ کرے گا۔

---

## 1. The six drafts

Folder: `out/articles/2026-12-27/` · Index: `out/articles/index.csv`

| Platform | Title | Words | Links to | Facts from |
|---|---|---|---|---|
| Blogger | Umrah Package Prices from Pakistan: What 399 Live Departures Cost on 27 December 2026 | 622 | Price page, departures list | Today's departure data |
| WordPress.com | "800 Metres from Haram": How to Read the Distance on a Makkah Hotel | 642 | Makkah hotels, distance guide | Hotel list (27 Dec), your distance guide (27 Nov) |
| Substack | The Four Parts of a Family Umrah Budget | 679 | Cost calculator, room types | Today's data, your visa guide (25 Oct) |
| Medium | The Umrah Visa Costs SAR 300. So Why Are Pakistanis Quoted PKR 45,000 to 65,000? | 685 | Visa guide | Your visa guide (25 Oct) |
| Hashnode | Running a 2,000-Page Travel Site on Shared Hosting with Static HTML and One Data File | 850 | Home page, Umrah packages | The live site and its files |
| LinkedIn | Before You Pay for Umrah: Five Minutes to Check a Travel Agency's Licence | 577 | Licence guide | Your licence guide (26 Oct) |

## 2. How the batch was built

- **One topic per platform.** No article repeats another, so there is no duplicate content across the six sites.
- **Matched to the audience.** Hashnode is a developer platform, so its article is about how the site is built. LinkedIn gets the consumer-protection piece. Substack is written as a letter.
- **Links.** One or two per article, each to a page that returned 200 today, with descriptive anchor text that differs between articles. Nine links in total across eight different pages.
- **Useful without the link.** Each piece gives the reader something complete: a price spread, a way to convert metres to minutes, a budget checklist, a quote breakdown, a build pattern, a licence check.
- **Contact details.** Both phone numbers, WhatsApp 0334-3786333 and licence DTS-12187 appear in every article except Hashnode, where a sales footer would be out of place.

The Blogger article contains figures that exist nowhere else: the median price, the share of groups in each price band, and the typical gap between room types and hotel choices. That is the kind of data other writers cite.

## 3. Facts and what needs checking

Every number is either computed from today's `umrah-data.js` and hotel list pages, or taken from a dated guide on your own site. Each file's header lists its sources and dates.

| Article | Check before publishing |
|---|---|
| Substack, Medium | [VERIFY] Visa fee SAR 300, insurance about SAR 100–180, food voucher about SAR 20 a day, and the PKR 45,000–65,000 quoted range are from your guide dated 25 Oct 2026. Confirm they are still current; update the riyal rate in the Medium piece. |
| LinkedIn | [VERIFY] The note that Punjab's online record does not show Rawalpindi, Attock, Wah Cantt and Taxila agencies was true on 26 Oct 2026. Re-check the record. |
| Hashnode | [VERIFY] Confirm you are comfortable describing the site's internals in public (it names the translation script and shows one rewrite rule), and that the description matches how the build runs. |
| Blogger | The prices are a one-day snapshot dated in the title. Publish within a few days or I regenerate the figures. |

## 4. How to publish (after approval)

1. Approve or edit each draft.
2. A person logs in to each platform and pastes the article body, everything below the header block. The header block is for our records only.
3. Paste the published address into the `published_url` column of `out/articles/index.csv`.
4. Space the six posts over about a week rather than publishing all on one day.

On Medium and LinkedIn, links are usually nofollow. They still bring readers and brand mentions, but should not be counted as authority links.

## 5. Noticed in passing

`/umrah-cost-calculator/` still says "live group prices from PKR 218,000" in its description. The lowest live price today is PKR 227,000.

## 6. Still waiting for your decision

- The 20 programmatic pages and the generator (Day 5).
- The Umrah Budget Calculator (Day 4). The Substack draft links to the existing cost calculator until this is live.
- `llms-full.txt` (Day 2).
- The six open items on the redesigned site (Day 5 report, section 1).
- Search Console and Ahrefs exports.

## 7. Next step (Day 7)

Digital PR pitch pack in `out/pr/`, and the weekly report.
