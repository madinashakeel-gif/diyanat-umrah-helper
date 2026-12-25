# Diyanat Travels — Day 4: competitor gap vs rehmantravel.com and first linkable asset

Date: 25 Dec 2026 · Nothing was uploaded, published or sent.

## اردو خلاصہ (شکیل صاحب کے لیے)

- **رحمان ٹریول کی پوری سائٹ دیکھی (464 صفحات)۔** ان کی سب سے بڑی طاقت فلائٹ روٹ صفحات (185) اور ایئر لائن صفحات (32) ہیں؛ عمرہ پر ان کے صرف 14 صفحات ہیں جبکہ آپ کے 464 ہیں۔
- **عمرہ کے مواد میں آپ آگے ہیں۔** ان کے پاس اردو/عربی نہیں، llms.txt نہیں، FAQ یا قیمت کا schema نہیں، اور لائیو قیمتیں نہیں۔
- **آپ کے پاس جو نہیں ہے:** 3، 4 اور 5 اسٹار ہوٹل فہرستیں، بچوں کے عمرہ ویزا کا الگ صفحہ، اپنی مرضی کا پیکج صفحہ، اور فلائٹ روٹ صفحات۔
- **پہلا لنک لانے والا ٹول تیار ہے:** "عمرہ بجٹ کیلکولیٹر" (روپے اور ریال میں)، جسے مساجد، اسکول اور بلاگرز اپنی سائٹ پر لگا سکتے ہیں اور ہر جگہ آپ کی سائٹ کا لنک جاتا ہے۔
- کچھ بھی اپ لوڈ نہیں ہوا؛ فائلیں آپ کی منظوری کے لیے `out/site/` میں ہیں۔

---

## 1. What I crawled

All 464 live pages of www.rehmantravel.com on 25 Dec 2026 (its full sitemap plus links found on those pages). Page-by-page data is in `out/data/competitor-rehmantravel-pages-2026-12-25.csv`.

I cannot see either site's backlinks or keyword rankings from this session (no Ahrefs, Semrush or Search Console access), so this comparison is about content and on-page signals only. The link gap needs your Ahrefs export; see section 6.

## 2. Where each site puts its pages

| Topic | Rehman Travel | Diyanat (English) | Who leads |
|---|---|---|---|
| Flight route pages ("Lahore to Dubai flights") | 185 | 0 | Rehman |
| Airline pages | 32 | 6 (Umrah by airline) | Rehman |
| Visit visa pages | 63, about 190 words each | 28 blog guides | Diyanat on depth |
| Study abroad | 44, about 185 words each | 0 | Rehman (out of your scope) |
| Pakistan tours | 34 | 0 | Rehman (out of your scope) |
| World tours | 22 | 2 | Rehman |
| "Best travel agency in [city]" pages | 13 | 0 | Rehman |
| Hotel pages | 44 (incl. 10 Pakistani hotels) | 122 Makkah and Madinah | Diyanat |
| Umrah package pages | 14 | 464 (incl. 410 live departures) | Diyanat |
| Group tickets | 0 | 39 | Diyanat |
| Ziyarat and taxi transfers | 2 | 26 | Diyanat |
| Blog / guides | none as a section | 129 | Diyanat |

Rehman Travel is a general travel site whose bulk is flights. On Umrah itself Diyanat has far more pages and far more specific ones.

## 3. On-page signals

| Signal | Rehman Travel | Diyanat |
|---|---|---|
| Urdu / Arabic versions and hreflang | None | Yes |
| llms.txt | None (404) | Yes |
| Structured data | TravelAgency only, on every page | TravelAgency, FAQ, Product/Offer, Breadcrumb, Article |
| Live dated prices | None found | 410 departures |
| Title, description, canonical, H1 | Present on all 464 pages | Present; some duplicates (Day 1) |
| Median words per page | 713 | — |

Their basics are clean, but nothing on their site is built for AI answers or for Urdu and Arabic searchers. Their higher authority score therefore most likely comes from links and age, not from better pages. I could not verify that without backlink data.

## 4. Umrah topics they cover and you do not

| Their page | Words | Your nearest page | Suggested action |
|---|---|---|---|
| 3-star / 4-star / 5-star hotels in Makkah and Medina (6 list pages) | 1,400–2,100 | 122 hotel pages, no star-level lists | Build star-level list pages from your hotel data. [VERIFY] star ratings before publishing |
| "Closest hotel to Haram", "Nearest hotels" lists | 1,400–2,000 | Blog posts on distance | A ranked list page built from your 120 measured distances would be stronger than theirs |
| Child Umrah visa | 1,368 | Covered inside the children guide | Dedicated page; rules marked [VERIFY] until sourced |
| Umrah e-visa | 773 | Covered inside the visa fee guide | Low priority; add a section and FAQ to the existing guide |
| Customised Umrah package form | 419 | "Choose your own date" tab on the hub | Give it its own address and title |
| 3-star Umrah packages | 1,639 | `/cheap-umrah-packages/`, `/vip-umrah-package/` | Optional mid-tier page |
| Flight routes (185 pages) | about 900 | `/group-tickets/` (39) | Candidate for the Day 5 templates, limited to routes you actually sell |

Topics I would not copy: study abroad, Pakistan tours, and "best agency in Dubai" pages. They are outside your business or make claims you could not support.

## 5. First linkable asset: Umrah Budget Calculator

**What it is.** A single-page calculator at `/umrah-budget-calculator/` that adds up the whole trip for a family in rupees and riyals: package, visa charges if booked separately, spending in Saudi Arabia, and before-travel costs. It differs from your existing `/umrah-cost-calculator/`, which prices a package.

**Why it can earn links.** It has an embed code. A mosque, school, community group or blogger can paste the calculator into their own page, and the code carries a credit link back to your site. It also gives journalists and bloggers a neutral tool to cite.

**What is in it.**

- Plain HTML, CSS and JavaScript in one file; no libraries, nothing to build, works on Hostinger as is.
- Both phone numbers, WhatsApp on 0334-3786333, licence DTS-12187.
- Print or save as PDF, a shareable link that reopens the same budget, and a WhatsApp button that sends the estimate to you.
- `/umrah-budget-calculator/embed/` is the same file marked noindex, for the embed code.

**Facts used.** Only three figures are prefilled, all taken from your own visa guide (last updated 25 Oct 2026): visa fee SAR 300, insurance about SAR 100–180, food voucher about SAR 20 a day. The exchange rate starts at 74.40, the 24 Oct 2026 rate on that page, and the user is told to enter today's. Every other field starts at zero so no cost is invented.

**Tested.** Totals checked against hand calculation in two cases, at phone and desktop widths; no page errors, no sideways scrolling, embed mode hides the header and footer and shows the credit.

Before upload, please check two things: that the exchange rate default is acceptable (it is two months old), and that the three visa figures are still current.

## 6. Files

| File | What |
|---|---|
| `out/site/umrah-budget-calculator/index.html` | The calculator page (new) |
| `out/site/umrah-budget-calculator/embed/index.html` | Embed copy, noindex (new) |
| `out/data/competitor-rehmantravel-pages-2026-12-25.csv` | 468 competitor URLs with title, H1, description, words, schema |

After upload the calculator needs a link from the home page or the Umrah hub and an entry in `sitemap-pages.xml`; I have not edited those files today.

## 7. Needs your approval or input

1. Approve the calculator page and its embed copy.
2. Send an Ahrefs (or similar) export of referring domains for rehmantravel.com. With it I can list the sites that link to them and not to you, which is the real link gap.
3. Say which of the section 4 gaps you want built; the hotel star lists need star ratings confirmed.

## 8. Next step (Day 5)

Programmatic landing page templates. My recommendation is two: star-level and distance-ranked hotel lists from your existing hotel data, and flight route pages limited to routes you sell.
