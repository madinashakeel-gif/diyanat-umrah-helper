# Diyanat Travels — Day 7: PR pitch pack and Week 1 report

Date: 27 Dec 2026 · Nothing was uploaded, published, posted or emailed this week.

## اردو خلاصہ (شکیل صاحب کے لیے)

- **PR پیک تیار ہے:** فیکٹ شیٹ، پریس ریلیز کا مسودہ، 5 خبری زاویے، 5 ای میل ٹیمپلیٹ، اور 21 میڈیا اداروں کی فہرست۔ کوئی ای میل نہیں بھیجی گئی۔
- میڈیا فہرست میں رابطے کے نام اور ای میل خالی ہیں؛ میں نے کوئی نام یا ای میل خود سے نہیں بنایا۔
- پریس ریلیز کے لیے آپ کا پورا نام، عہدہ اور اپنے الفاظ میں ایک جملہ چاہیے۔
- **پہلا ہفتہ مکمل:** آڈٹ، schema، رفتار، حریف کا جائزہ، بجٹ کیلکولیٹر، 20 نئے صفحات، 6 مضامین اور PR پیک۔
- **لائیو سائٹ پر ابھی تک میری کوئی چیز نہیں گئی** کیونکہ سب کچھ آپ کی منظوری کا منتظر ہے۔ اس لیے رینکنگ یا لنکس میں ابھی کوئی تبدیلی متوقع نہیں۔
- آپ کے کہنے پر اب روزانہ کا کام خود بخود چلے گا (تفصیل نیچے)۔

---

## Part A — PR pitch pack (`out/pr/`)

| File | What it is |
|---|---|
| `fact-sheet.md` | Company facts and the 27 Dec price data, with limits stated |
| `press-release-umrah-price-snapshot-2026-12-27.md` | Release draft: "Only 1 in 27 Umrah groups starts under PKR 250,000" |
| `pitch-angles.md` | Five story angles, the proof for each, timing, and rules |
| `email-templates.md` | Journalist data pitch, consumer-safety pitch, calculator embed offer, one follow-up, expert-comment answers |
| `media-targets.csv` | 21 outlets and outlet types with suggested desk and angle; tracking columns |

**The lead story** is the price data: of 399 group departures, 4% start under PKR 250,000, the median is PKR 286,100, and hotel choice on the same flight moves the price by about PKR 101,300. It is original, checkable, and corrects a common assumption, which is what earns editorial links.

**What is deliberately missing**

- **Contact names and emails.** I have no verified source for them, so those columns say [VERIFY]. Someone should take each from the outlet's own contact or staff page and record the source address.
- **A spokesperson quote.** The release has a placeholder. A quote must be in Shakeel's own words.
- **Founding year and pilgrims served.** Not known to me; left as [VERIFY].
- **The calculator pitch** is written but should wait until the calculator page is live.

## Part B — Week 1 report

### What was produced

| Day | Work | Main output |
|---|---|---|
| 1 | Technical audit of 2,302 URLs | Audit report, 9 data files, Lighthouse reports |
| 2 | Schema, AEO, GEO | `llms-full.txt`, 5 answer-first FAQs, 8 schema recommendations |
| 3 | Speed and links | Hub page fix (now superseded by your redesign) |
| 4 | Competitor gap, linkable asset | 464-page comparison with rehmantravel.com; Umrah Budget Calculator |
| 5 | Programmatic templates | Generator script and 20 pages, browser-tested |
| 6 | Article factory | 6 platform drafts and index |
| 7 | Digital PR | Pitch pack |

### Numbers

| Metric | Start of week | Now |
|---|---|---|
| Domain Rating / Authority Score | 0.3 / 5 | Not re-measured (no Ahrefs or Semrush access) |
| Search Console clicks / impressions / position | 769 / 46,111 / 10.8 | Not re-measured (no Search Console access) |
| New pages ready | — | 21 (20 programmatic, 1 calculator) |
| Article drafts ready | — | 6 |
| My changes live on the site | — | 0 |
| Backlinks earned from this work | — | 0 |

The last two rows are the important ones. Nothing from this week is live yet, so no movement in rankings or links should be expected from it. Several Day 1 problems did disappear, but through your own redesign.

### Waiting for you, in priority order

1. **The 20 programmatic pages** and whether the generator joins the daily build. Largest search-traffic opportunity.
2. **The six article drafts**, with three fact checks. First new backlinks.
3. **The Umrah Budget Calculator.** Needed before the embed outreach can start.
4. **PR pack:** spokesperson name and title, a quote, and approval of the release.
5. **Six open site issues** from the Day 5 report: stale sitemap entry, `/ur/` and `/ar/` sitemap 404s, B2B WhatsApp number, Urdu About page text, hotel photo alt text, schema phone number.
6. **`llms-full.txt`**, regenerated on upload day.
7. **Data access:** a Search Console export and an Ahrefs referring-domains export for rehmantravel.com. Without them I cannot measure results or find the real link gap.

### From tomorrow: automatic daily run

As you asked, I have scheduled the next day's work to run by itself each morning. Each run will:

- write that day's batch of six article drafts on new topics, using fresh price data, and add them to the index;
- re-check the open site issues and note anything that has changed;
- once a week, write the weekly report.

It will still only produce drafts and files for approval. It will not upload, publish, post or email anything.
