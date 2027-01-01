# Diyanat Travels — Day 3: Core Web Vitals, mobile fixes, broken and internal links

Date: 24 Dec 2026 · Nothing was uploaded, published or sent.

## اردو خلاصہ (شکیل صاحب کے لیے)

- **`/umrah-packages/` صفحہ اب تیز ہے:** ٹیسٹ میں سب سے بڑا مواد ظاہر ہونے کا وقت (LCP) 2.6 سیکنڈ سے کم ہو کر 1.7 سیکنڈ رہ گیا، یعنی تقریباً 34 فیصد بہتری۔ صفحہ دیکھنے میں بالکل ویسا ہی ہے۔
- **5 صفحات کے 13 پرانے لنکس درست کیے** جو ختم شدہ روانگیوں پر جاتے تھے۔
- **مکہ اور مدینہ ہوٹل صفحات پر 51 تصویروں کو نام (alt) دیا** تاکہ گوگل امیجز میں بہتر نظر آئیں۔
- **اردو/عربی سائٹ میپ کا ٹوٹا ہوا لنک** (404) ایک سطر کی تبدیلی سے درست ہو گیا۔
- **ہوٹل تصاویر:** ایک ہوٹل صفحے پر نمونہ تیار ہے اور باقی کے لیے اسکرپٹ دے دیا ہے؛ فائدہ معمولی ہے کیونکہ تصاویر پہلے ہی کافی حد تک بہتر ہیں۔
- کچھ بھی اپ لوڈ نہیں ہوا؛ 12 فائلیں آپ کی منظوری کے لیے `out/site/` میں ہیں۔

---

## 1. `/umrah-packages/` hub — speed fix

This was the slowest key page on Day 1 (mobile Lighthouse 83, LCP 4.5 s).

**Cause.** The largest element on screen is the first departure card, and the cards are drawn by JavaScript from `/umrah-data.js`. That file was requested late and at low priority, only after `umrah-dep.js` had downloaded and run. On top of that, nine separate CSS files blocked the first paint.

**Fix (two changes to the page's `<head>`, no visual change).**

1. A small inline script asks the browser to fetch `/umrah-data.js` straight away. It builds the same dated address that `umrah-dep.js` uses, so the file is downloaded once and reused.
2. Eight of the nine CSS files are joined into two bundles, in their original order: `umrah-hub-a.css` (site, hdr, dt-chrome, icons, umrah-dep) and `umrah-hub-b.css` (dtx-base, dtx-package-pdf, dtx-fix-mobile-overflow). `dt-mobile.css` stays separate because the inline styles between them must keep their place in the cascade.

**Measured result.** Five runs each, same machine, mobile viewport, throttled to roughly slow 4G with 4× CPU slowdown; both versions served the same way so the comparison is fair.

| Metric (median of 5) | Before | After | Change |
|---|---|---|---|
| Largest Contentful Paint | 2,592 ms | 1,704 ms | −34% |
| First Contentful Paint | 952 ms | 596 ms | −37% |
| Departure data arrived | 2,303 ms | 1,455 ms | −37% |
| CSS files requested | 10 | 4 | −6 |

These are lab numbers under my own throttling, so they are not the same scale as the Day 1 Lighthouse figure; the before/after ratio is what matters. Third-party scripts (Tag Manager, Tawk) could not load on this machine in either run.

**Visual check.** Full-page screenshots before and after: the desktop page (1280 px) is pixel-identical. The mobile page (412 px) is identical except for a 1-pixel vertical shift of the text inside the "Soonest departure" dropdown; its computed font, padding and size are the same in both, so this is a font-timing effect, not a style change.

**Same method applies elsewhere.** Hotel pages load 12 blocking CSS files and departure pages 6. I did not change those templates today.

## 2. Links to expired departures — fixed in 5 pages

| Page | Links fixed | Now points to |
|---|---|---|
| `/blog/january-2027-umrah-guide/` | 5 | `/umrah-packages/departures/?month=2027-01` (the page's own convention) |
| `/blog/umrah-2027-season-guide/` | 5 | `/umrah-packages/departures/` |
| `/blog/umrah-price-list-2026/` | 1 | `/umrah-packages/departures/` |
| `/umrah-for-overseas-pakistanis/` | 1 | `/umrah-packages/departures/` |
| `/ur/umrah-ki-qeemat-2026/` | 1 | `/umrah-packages/departures/` |

The Urdu and Arabic copies of the four English pages are produced from the English files by `ml.php`, so they are fixed by the same upload.

One sentence was reworded. `/umrah-for-overseas-pakistanis/` said "One group departs from Dubai on 26 Nov 2026 (flydubai, 15 days)". That date has passed; it now reads "Some of our groups depart from Dubai: see the current Dubai dates in the live departures list." Three Dubai groups are live today.

Only the links were changed in the other pages. Their tables still list December 2026 groups that have left or are about to leave; those tables come from a data snapshot and need a rebuild, not a hand edit.

[VERIFY] Both blog guides show a return date of "07 Dec 2027" in the Islamabad row for groups departing 13–30 Dec 2026. It looks like a typo for January 2027. I did not change it.

## 3. Hotel list pages — alt text

`/makkah-hotels/` had 27 hotel photos with empty alt text and `/madinah-hotels/` had 24. Each now has the hotel's own name from the card, for example `alt="Lolo Al Falah hotel, Makkah"`. No other change.

## 4. Broken sitemap link in Urdu and Arabic

`/ur/sitemap.xml` and `/ar/sitemap.xml` returned 404. `sitemap.html` linked to `sitemap.xml` with a relative address, and `ml.php` prefixes relative links with the language folder. Changing that one link to `/sitemap.xml` fixes both languages, because `ml.php` already leaves absolute links to `.xml` files alone.

## 5. Hotel page images — smaller win than Day 1 suggested

On Day 1 Lighthouse estimated 568 KB of image savings on `/makkah-hotels/mella-1-and-2/`. Looking closer, most gallery photos already have a smaller version and a `srcset`; phones with sharp screens legitimately pick the larger file. The real gaps were:

- 13 images without `width` and `height`.
- 4 images wider than 640 px with no smaller version.

The sample fix for this one page adds the missing sizes and four 640-pixel copies, saving about 169 KB per mobile visit. `out/day3/make_responsive_images.py` does the same for any hotel page on a local copy of the site; it never overwrites an original image. Given the modest gain, this is low priority.

## 6. Files for approval (not uploaded)

Folder `out/site/` mirrors `public_html/`; originals are in `backup/`.

| File | Change |
|---|---|
| `umrah-packages/index.html` | Early fetch of departure data; 8 CSS links replaced by 2 bundles |
| `assets/umrah-hub-a.css`, `assets/umrah-hub-b.css` | New bundle files (copies of existing CSS, in order) |
| `blog/january-2027-umrah-guide/index.html` | 5 expired links |
| `blog/umrah-2027-season-guide/index.html` | 5 expired links |
| `blog/umrah-price-list-2026/index.html` | 1 expired link |
| `umrah-for-overseas-pakistanis/index.html` | 1 expired link, 1 sentence reworded |
| `ur/umrah-ki-qeemat-2026/index.html` | 1 expired link |
| `makkah-hotels/index.html` | 27 alt texts |
| `madinah-hotels/index.html` | 24 alt texts |
| `sitemap.html` | 1 link made absolute |
| `makkah-hotels/mella-1-and-2/index.html` + 4 images | Sample: image sizes and smaller copies |

Cautions before upload:

- The hub page and the bundles must go up together. If an original CSS file is edited later, its bundle must be rebuilt, or the hub page will keep the old styles.
- These pages are generated by build scripts, and the hub and hotel list pages change as data changes. My copies were taken on 24 Dec 2026; if the live page has been rebuilt since, apply the same edit to the fresh page or, better, to the script.

## 7. Not done

- **Accessibility:** adding a `<main>` landmark and fixing the footer heading level are template changes across every page type; not attempted today.
- **`/group-tickets/` (750 KB of HTML):** needs a design decision on pagination.
- **B2B portal WhatsApp links and Urdu/Arabic About/Contact text** from Day 1: still open.
- **Real-phone confirmation:** PageSpeed Insights field data cannot be reached from this session.

## 8. Next step (Day 4)

Competitor gap against rehmantravel.com and the first linkable asset. For the competitor crawl I will need `www.rehmantravel.com` allowed on this session's network (only the non-www name is allowed now, and it redirects).
