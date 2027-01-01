# Diyanat Travels — Day 2: Schema, AEO FAQs, llms.txt, GEO facts

Date: 24 Dec 2026 · Nothing was uploaded, published or sent.

## اردو خلاصہ (شکیل صاحب کے لیے)

- **نئی فائل `llms-full.txt` تیار ہے:** اس میں کمپنی کے حقائق، آج کی 410 لائیو روانگیوں کی قیمتوں کے ٹیبل، 120 ہوٹلوں کے فاصلے اور 61 سوال جواب ایک جگہ ہیں تاکہ ChatGPT، Perplexity اور Gemini درست معلومات دیں۔
- **ہوم پیج کے لیے 5 نئے سوال جواب تیار ہیں** (قیمت، ویزا، دستاویزات، ہوٹل کا فاصلہ، بہترین وقت) — ہر جواب 51 سے 57 الفاظ کا ہے اور سیدھا جواب پہلے دیتا ہے۔
- **قیمت میں تضاد ملا:** سات صفحات پر "PKR 218,000 سے" لکھا ہے جبکہ آج سب سے کم لائیو قیمت PKR 210,000 ہے (کراچی، 26 دسمبر کی روانگی)۔
- **اسکیما میں کوئی خرابی نہیں**، لیکن 8 بہتریاں تجویز کی ہیں (فون نمبر دونوں، قیمت کی حد ایک جیسی، پیکج صفحات پر تصویر)۔
- **آپ کی تصدیق درکار ہے:** قیمت کی بالائی حد (883,100 یا 803,100)، اور کیا 0330 پر بھی واٹس ایپ چلتا ہے۔

---

## 1. What was done

| Deliverable | File | Notes |
|---|---|---|
| Full AI reference file | `out/site/llms-full.txt` (new, 44 KB) | Entity facts; live price tables by city, month, trip length and airline; visa facts and documents; distance table for 120 hotels; 61 questions with answers, each naming its source page |
| Link from the index file | `out/site/llms.txt` | One line added pointing to `llms-full.txt` (on top of the Day 1 phone fixes) |
| Answer-first FAQ block for the home page | `out/day2/home-faq-aeo-block.html` | 5 questions, visible HTML in the site's existing `<details>` style plus matching JSON-LD |
| Schema review | `out/day2/schema-recommendations.md` | 8 recommendations with before/after JSON |
| Live price data | `out/data/live-departure-prices-2026-12-24.csv` | 410 departures: city, days, airline, month, price |
| Hotel distance data | `out/data/hotel-distances-2026-12-24.csv` | 120 hotels with distance as listed on each page |

## 2. Where the facts came from

Every figure was read from the live site today; nothing was estimated.

- **Prices:** the Product/Offer markup on all 410 departure pages.
- **Hotel distances:** the title of each of the 120 hotel pages. 101 state a distance; the other 19 are listed as shuttle hotels or "not stated on the page".
- **Visa fee, documents, validity:** `/blog/umrah-visa-requirements-pakistan/` (updated 25 Oct 2026).
- **Vaccines:** `/blog/umrah-vaccination-requirements-pakistan/`.
- **Best time and cheapest month:** `/umrah-packages/` FAQ and `/blog/cheapest-month-for-umrah-2027/` (read 17 Dec 2026).
- **Entity facts:** home page schema, About page and `llms.txt`.

### Live prices today (per person, sharing room)

| | Value |
|---|---|
| Live departures | 410 |
| Lowest | PKR 210,000 (21 days, Karachi, SalamAir, 26 Dec 2026) |
| Median | PKR 284,100 |
| Share priced PKR 250,000–300,000 | 68% |
| Highest sharing price | PKR 404,600 |

| City | Groups | Lowest | Median |
|---|---|---|---|
| Islamabad | 252 | 252,000 | 292,150 |
| Lahore | 100 | 259,700 | 277,200 |
| Peshawar | 21 | 260,000 | 286,400 |
| Karachi | 20 | 210,000 | 231,750 |
| Sialkot | 12 | 267,400 | 283,000 |
| Dubai | 3 | 255,000 | 255,500 |
| Multan | 2 | 276,000 | 276,750 |

## 3. The five answer-first FAQs

| Question | Words | Source of facts |
|---|---|---|
| How much does an Umrah package cost from Pakistan? | 51 | Live departures, 24 Dec 2026 |
| What are the Umrah visa requirements for Pakistanis? | 57 | Visa guide |
| Which documents do I need for Umrah from Pakistan? | 57 | Visa guide, vaccination guide |
| How far are the hotels from the Haram? | 57 | 120 hotel pages |
| What is the best time to go for Umrah from Pakistan? | 56 | Hub FAQ, cheapest-month guide |

The home page already has six FAQs and the hub page has 36, so this block fills gaps rather than starting from nothing. The price answer replaces the current home answer, which gives no figure.

One condition: the price answer contains today's numbers. The lowest price belongs to a group leaving on 26 Dec 2026, so it will be out of date within days. It should be filled in by the build script from the live data, not pasted as fixed text.

## 4. GEO consistency findings

| # | Finding | Evidence | Action |
|---|---|---|---|
| G1 | "From" price differs across pages | 7 pages say "from PKR 218,000"; live minimum is PKR 210,000 | Generate from one live value |
| G2 | Price range differs in schema | 883,100 on most pages, 803,100 on `/umrah-packages/` | [VERIFY] the right upper figure |
| G3 | Schema `telephone` shows one number | `+92-330-3786333` on every page | List both numbers |
| G4 | WhatsApp description vs links | Schema calls 0330 "call or WhatsApp"; all links go to 0334 | [VERIFY], then reword |
| G5 | Founding year only on two pages' schema | `foundingDate: 2024` on About and Contact only | Add to the shared block |
| G6 | Title and schema name disagree on year | `/umrah-package-price-in-pakistan/`: title 2027, schema 2026 | One source string |
| G7 | Home FAQ schema has duplicate answer fields | `text`, `dateCreated`, `suggestedAnswer` on all six questions | Remove |
| G8 | Departure pages have no image or identifier in Product schema | All 410 | Add `image` and `sku` |

Consistent everywhere checked: name, licence DTS-12187, address, opening hours, TAAP membership number.

## 5. Needs Shakeel's approval or input

1. Approve `llms-full.txt` and the updated `llms.txt` for upload.
2. Approve the five FAQ answers for the home page.
3. Confirm the correct upper price figure: 883,100 or 803,100.
4. Confirm whether 0330-3786333 also answers WhatsApp.
5. If you want a named author on blog posts, give the person's name and role.

## 6. Not done

- No change was made to `index.html` for the FAQ block or the schema clean-up; these are supplied as snippets because the home page is produced by a build script and the price must be live.
- Rich Results Test and Schema Markup Validator were not run: this session's network does not reach those Google tools. Paste the snippet into https://search.google.com/test/rich-results before upload.
- The manual check of ChatGPT, Perplexity and Gemini answers was not done here.

## 7. Next step (Day 3)

Core Web Vitals work on the `/umrah-packages/` hub (LCP 4.5 s), hotel page images, and the stale internal links from the Day 1 list.
