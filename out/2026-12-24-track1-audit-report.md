# Diyanat Travels — Track 1 Audit (Technical SEO + AEO + GEO)

Date: 24 Dec 2026 · Site: https://www.diyanattravels.com/ · Nothing was uploaded, published or sent.

## اردو خلاصہ (شکیل صاحب کے لیے)

- **ویب سائٹ تکنیکی طور پر پہلے ہی مضبوط ہے۔** 2,302 لنکس چیک کیے: صرف 2 ٹوٹے ہوئے (404) ہیں، موبائل Lighthouse پر SEO اسکور 100 اور رفتار 95–99 ہے (صرف `/umrah-packages/` صفحہ 83 پر ہے)۔
- **اصل کمی "اتھارٹی" ہے، تکنیکی نہیں۔** DR 0.3 سے DR 32 تک پہنچنے کے لیے بیک لنکس، لنک ایبل ٹولز اور PR (ٹریک 2، 3، 4) سب سے زیادہ ضروری ہیں۔
- **فون نمبر کی غلطی ملی:** `llms.txt` میں لکھا ہے "صرف 0330-3786333" اور واٹس ایپ بھی 0330 — یہ آپ کے اصول کے خلاف ہے۔ درست فائل تیار ہے۔ B2B پورٹل کے صفحات پر بھی واٹس ایپ ابھی 0330 پر جاتا ہے۔
- **اردو/عربی صفحات:** 228 صفحات hreflang سائٹ میپ میں موجود نہیں تھے۔ درست سائٹ میپ تیار ہے۔
- **4 درست شدہ فائلیں** `out/site/` میں ہیں؛ اصل فائلیں `backup/` میں محفوظ ہیں۔ آپ کی منظوری کے بعد روزانہ سنک میں اپ لوڈ ہوں گی۔
- **Google Search Console کا ڈیٹا نہیں مل سکا** (Windsor کا فری پلان بند ہے)۔ ٹائٹل/میٹا کے "کوئیک وِن" کے لیے GSC کی CSV ایکسپورٹ درکار ہے۔

---

## 1. What was checked

| Check | How | Result |
|---|---|---|
| Full crawl (5 sitemaps + every internal link) | Custom crawler, 2,302 URLs | 2,279 × 200, 14 × 301, 7 × 302, 2 × 404 |
| HTML pages | Parsed title, meta, H1, canonical, hreflang, schema, phones, images | 1,745 pages: EN 857, UR 445, AR 443 |
| Indexable pages (self-canonical, not noindex) | — | 1,530: EN 782, UR 375, AR 373 |
| Mobile Lighthouse | 5 templates, lab run | Table below |
| Server files | Hostinger read-only access | robots.txt, .htaccess, sitemaps, llms.txt, index.html |
| Search Console | Windsor connector | **Blocked** — free plan paused reads |

### Mobile Lighthouse (lab)

| Template | Perf | SEO | A11y | Best pr. | LCP | CLS | TBT |
|---|---|---|---|---|---|---|---|
| Home `/` | 98 | 100 | 100 | 96 | 2.2 s | 0 | 20 ms |
| Hub `/umrah-packages/` | **83** | 100 | 97 | 96 | **4.5 s** | 0 | 30 ms |
| Departure page | 99 | 100 | 97 | 96 | 1.6 s | 0 | 20 ms |
| Hotel `/makkah-hotels/mella-1-and-2/` | 95 | 100 | 97 | 96 | 2.7 s | 0 | 30 ms |
| Blog `/blog/15-days-umrah-guide/` | 98 | 100 | 97 | 96 | 2.3 s | 0 | 0 ms |

Caveat: this test machine could not load Google Tag Manager, Tawk.to chat or Google News scripts, so real-phone scores will be somewhat lower than these, mainly on blocking time. Confirm with PageSpeed Insights (field data) before treating speed as "done". Full reports: `out/lighthouse/`.

### Already in good shape

- One address (https + www) with single-hop 301s; canonical tag on every public page; no duplicate canonicals.
- Schema on 99% of pages: TravelAgency with licence DTS-12187 and both phones (1,726 pages), BreadcrumbList (1,732), FAQPage (1,409), Product/Offer on all 410 departures, Hotel on hotel pages, Article on blog posts. No broken JSON-LD.
- Both phones in the visible text of 852 of 857 EN pages; `tel:` links carry both numbers on 1,741 pages.
- WhatsApp links point to 0334 on 853 of 857 EN pages.
- robots.txt allows AI crawlers; llms.txt exists (169 lines); IndexNow key and Bing verification are in place.
- Old backups, dumps, build scripts and staging folders in `public_html` all return 403 (checked live).
- CLS is 0 on every template.

---

## 2. Prioritized fix list

### High

| # | Issue | Evidence | Fix | Status |
|---|---|---|---|---|
| H1 | **Authority, not on-page, is the ranking limit.** | SEO score 100, DR 0.3 vs competitor DR 32 | Put most effort into Tracks 2–4 (linkable assets, article factory, PR) | Strategy |
| H2 | llms.txt contradicts the phone rule | Line 16: "0330-3786333 only"; lines 6 and 16 give WhatsApp as +92 330; 23 other lines show 0330 alone | Both phones everywhere, WhatsApp 0334 + wa.me link | **Fixed file ready** |
| H3 | B2B portal still uses 0330 for WhatsApp | `/b2b/register.php`, `/b2b/terms.php`: header, footer and floating button link to `wa.me/923303786333`; `/b2b/forgot.php` shows 0330 only | Change the B2B header/footer include to `wa.me/923343786333` and show both numbers | Needs PHP edit (not done) |
| H4 | Urdu/Arabic About and Contact show the old WhatsApp address as text | `/ur/about-us/`, `/ar/about-us/`, `/ur/contact-us/`, `/ar/contact-us/`: link goes to 0334 but the visible text reads `wa.me/923303786333` | Correct the text in the translation data | Needs edit (not done) |
| H5 | 228 live UR/AR pages missing from the hreflang sitemap | 89 page sets (38 blog posts, city/duration pages) where the UR/AR copy is live and indexable but has no `<url>` entry | Add the missing entries | **Fixed file ready** |
| H6 | No Search Console data in this session | Windsor: "reads are paused… Free plan includes 1 account" (14 connected) | Export GSC Performance (Queries + Pages, last 3 months) as CSV, or connect GSC in Adspirer | Needs Shakeel |

### Medium

| # | Issue | Evidence | Fix | Status |
|---|---|---|---|---|
| M1 | Redirecting URL in sitemap | `/umrah-price-in-pakistan/` is in `sitemap-pages.xml` but 301s to `/umrah-package-price-in-pakistan/`; llms.txt links to it too | Remove from sitemap and llms.txt | **Fixed files ready** |
| M2 | Internal links to expired departures | 6 old departure URLs (now 301) linked from `/blog/january-2027-umrah-guide/`, `/blog/umrah-2027-season-guide/`, `/blog/umrah-price-list-2026/`, `/umrah-for-overseas-pakistanis/`, `/ur/umrah-ki-qeemat-2026/` (+ UR/AR copies) | Replace with a current departure or the departures index; the price shown beside each link should be rechecked too | List in `data/redirects-and-broken-links.csv` |
| M3 | Year mismatches (2026 vs 2027) | `/umrah-packages/` title says 2027, description says 2026; departures index title says "2026" though most dates are 2027; calculator description says "2026 Umrah cost"; 34 blog titles and 28 group-ticket titles say 2026 only | Update the build scripts' year strings | 78 rows in `data/year-2026-in-title-en.csv` |
| M4 | Duplicate titles on departure pages | 42 groups / 88 pages share a title (same city, date and airline, different hotel group) | Add the Makkah hotel or the group code to title and H1 | `data/duplicate-titles-en.csv` |
| M5 | `/umrah-packages/` hub is the slowest key page | LCP 4.5 s; 9 render-blocking CSS files (est. 760 ms); LCP text held back ~1 s by rendering | Merge the CSS into one bundle as the home page already does (`home-bundle.css`) and inline the critical part | Day 3 code change |
| M6 | Hotel pages are heavy | 1.6 MB page; images ~568 KB larger than needed; 13 images without width/height on each of 8+ hotel pages; 24–27 images without alt text on `/makkah-hotels/` and `/madinah-hotels/` | Resize gallery thumbnails, add width/height and alt text | `data/images-missing-alt-or-size-en.csv` |
| M7 | Home page starts with 8 `<!DOCTYPE html>` lines | `index.html` lines 1–14; also shows on `/ur/` and `/ar/` | Keep one. A build script is prepending it on each run — that script should be fixed too | **Fixed file ready** |
| M8 | Past-month page still indexable | `/umrah-packages-november-2026/` is in the sitemap and titled as a live page | Your call: keep as an archive with a "this month has passed" note linking to current months, or 301 to `/umrah-packages/` | Needs decision |
| M9 | Home FAQ "starting price" gives no price | Answer says "confirm today's rate on WhatsApp", while other pages state "from PKR 218,000" | Answer-first: state the current "from" price with its date, then the WhatsApp line. Price [VERIFY] from live data before publishing | Day 2 |

### Low

| # | Issue | Evidence | Fix |
|---|---|---|---|
| L1 | Long titles | 189 EN titles over 60 characters (108 hotel pages, 46 blog) | Hotel pages: drop the word "Hotel" or the "\| Diyanat" suffix. List: `data/titles-over-60-chars-en.csv` |
| L2 | Long descriptions | All 410 departure descriptions exceed 160 characters | Shorten the template; put price and date first |
| L3 | 2 broken links | `/ar/sitemap.xml` and `/ur/sitemap.xml` (404), linked from the translated `sitemap.html` | Point both to `/sitemap.xml` |
| L4 | Accessibility | No `<main>` landmark on hub, departure, hotel and blog templates; footer `<h4>` skips heading levels | Wrap content in `<main>`; change footer heading to a styled `<p>` or `<h2>` |
| L5 | `/group-tickets/` HTML is 750 KB | Largest page on the site | Paginate or load routes on demand |
| L6 | Not in any sitemap | `/privacy/`, `/terms/`, `/umrah-packages/any-date/` | Add to `sitemap-pages.xml` |
| L7 | Home title vs H1 | Title: "Umrah Packages from Pakistan"; H1: "Umrah Packages from Islamabad & Wah Cantt" | Align once GSC shows which query the home page actually ranks for |
| L8 | Schema wording | ContactPoint for 0330 is described as "Primary number, call or WhatsApp" while WhatsApp links go to 0334 | [VERIFY] which numbers answer WhatsApp, then reword |
| L9 | No `/llms-full.txt` | Returns 404 | Create on Day 2 |

---

## 3. Fixed files (for approval — not uploaded)

Folder `out/site/` mirrors `public_html/`. Originals are in `backup/`.

| File | Change |
|---|---|
| `index.html` | Removed 7 repeated `<!DOCTYPE html>` lines (kept one). Rest of the file is byte-identical. |
| `llms.txt` | Two contact blocks now give both phones and WhatsApp 0334 with the wa.me link; 23 single-number mentions now show both numbers; removed the link to the redirecting `/umrah-price-in-pakistan/`. |
| `sitemap-pages.xml` | Removed `/umrah-price-in-pakistan/` (301). The Urdu price page's `en` / `x-default` alternates now point to `/umrah-package-price-in-pakistan/` — please confirm that is the right English pair for `/ur/umrah-ki-qeemat-2026/`. |
| `sitemap-hreflang.xml` | Added 228 `<url>` entries (89 page sets). Existing 888 entries untouched. Valid XML. |

Two cautions before upload:

- These files are produced by build scripts on the server (`build_sitemap.py`, `build_pages.py` and others). If a script runs after upload it will overwrite the fix, so the same change should go into the script. I have not edited any script.
- `sitemap-departures.xml` and the departure pages change daily; the fixed sitemaps reflect the site as crawled on 24 Dec 2026.

---

## 4. Data files

| File | Rows | Contents |
|---|---|---|
| `data/crawl-all-urls.csv` | 2,302 | Every URL: status, language, sitemap, robots, canonical, title, lengths, H1, schema types, word count, WhatsApp link counts, image counts |
| `data/redirects-and-broken-links.csv` | 23 | Every non-200 URL with the pages that link to it |
| `data/titles-over-60-chars-en.csv` | 189 | Long EN titles |
| `data/duplicate-titles-en.csv` | 42 | Duplicate title groups |
| `data/year-2026-in-title-en.csv` | 78 | Titles/descriptions with a stale or mismatched year |
| `data/images-missing-alt-or-size-en.csv` | 22 | Pages with images lacking alt or width/height |
| `data/whatsapp-0330-links.csv` | 6 | Pages still containing `wa.me/923303786333` |

---

## 5. Not done in this session

- **GSC quick wins** (queries at positions 8–20, high-impression low-CTR pages): no data access.
- **Competitor comparison**: `rehmantravel.com` redirects to `www.rehmantravel.com`, which this session's network does not allow yet. This belongs to Track 2 (Day 4).
- **B2B PHP pages and translation data**: issues listed (H3, H4) but files not edited.
- **Build scripts**: not touched.
