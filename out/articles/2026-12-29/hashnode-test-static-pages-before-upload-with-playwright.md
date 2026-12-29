---
platform: Hashnode
status: DRAFT — not published; needs Shakeel's approval
title: "Testing Static Pages Before Upload: Serve the Local File at the Live URL with Playwright"
slug: test-static-pages-before-upload-with-playwright
tags: [playwright, testing, webdev, static-site, javascript]
links_to:
  - url: https://www.diyanattravels.com/
    anchor: "Diyanat Travels"
  - url: https://www.diyanattravels.com/umrah-packages/
    anchor: "our Umrah packages page"
facts_as_of: 2026-12-29 (the checks run on the draft pages that day)
verify: "[VERIFY] Shakeel to confirm he is happy to describe this testing method in public. The counts (21 pages, 16 with a live list) are from the 29 Dec 2026 test run on draft pages that are not yet live."
---

# Testing Static Pages Before Upload: Serve the Local File at the Live URL with Playwright

[Diyanat Travels](https://www.diyanattravels.com/) is a travel agency site made of static HTML on shared hosting. There is no staging server. New pages are generated as files, reviewed, and uploaded. That raises an awkward question: how do you test a page that depends on the live site's CSS, scripts and data before it exists on the live site?

Opening the file from disk does not work. Root-relative paths such as `/assets/site.css` break, and scripts that fetch data fail on the `file://` origin. Copying the whole site locally works until the copy goes stale.

The approach we use is to let a real browser load the page at its future live address, and answer that one request ourselves from the local file. Everything else comes from the live site.

## The core of it

Playwright's `page.route()` intercepts requests, and `route.fulfill()` answers them.

```js
const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 390, height: 800 } });
  const page = await ctx.newPage();

  const url = 'https://www.example.com/new-page/';
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));

  // Answer the document request from disk; let everything else through.
  await page.route(url, route => route.fulfill({
    status: 200,
    contentType: 'text/html; charset=utf-8',
    body: fs.readFileSync('./out/new-page/index.html', 'utf8'),
  }));

  // Keep third-party noise out of the test.
  await page.route(/googletagmanager|chat-widget/, r => r.abort());

  await page.goto(url, { waitUntil: 'networkidle' });
  // ...checks go here
  await browser.close();
})();
```

The browser believes it is on the live origin, so the live stylesheet, the live scripts and the live data file all load exactly as they will after upload.

## The checks worth running

Once the page is loaded, four cheap checks catch most problems.

```js
const result = await page.evaluate(() => ({
  // 1. Sideways scroll on a phone
  overflow: document.documentElement.scrollWidth - window.innerWidth,
  // 2. The dynamic part really rendered
  cards: document.querySelectorAll('.list-card').length,
  // 3. Structured data parses
  jsonLdOk: [...document.querySelectorAll('script[type="application/ld+json"]')]
    .every(s => { try { JSON.parse(s.textContent); return true; } catch { return false; } }),
  // 4. Images without alt text
  emptyAlt: [...document.querySelectorAll('img')].filter(i => !i.alt).length,
}));
```

Add the `pageerror` list from above and you have five signals per page. The selector `.list-card` is a placeholder; use whatever your own list renders.

The second check matters most on a data-driven page. Several of our draft pages state a count in their text, such as the number of group departures from one city on one airline, and a script on the page then renders the live list. The test compares the number in the text with the number of cards the script drew. If they differ, either the text is stale or the filter is wrong.

## What it found

On a recent batch of 21 generated pages, 16 of which carry a live list, the overflow check caught a price table wider than a phone screen. It throws no error and looks fine in the HTML source. The fix was a scroll wrapper already present in the site's CSS.

A second problem in the same batch was not covered by these checks: the language switcher and `hreflang` links still pointed at the template page the generator had started from. We found it by reading the output. It is worth adding a check that the canonical and `hreflang` links match the page's own address.

## Limits

- **It tests against today's live assets.** If the stylesheet changes tomorrow, run it again.
- **Server behaviour is not covered.** Redirects, rewrite rules and headers only exist on the server.
- **It is not a substitute for a look on a real phone** after upload. We still open a few pages by hand, for example [our Umrah packages page](https://www.diyanattravels.com/umrah-packages/).
- **Be a polite client.** The test loads real assets from your real site. Run pages one after another, not hundreds at once.

For a small static site with no staging environment, this gives most of the value of one for about forty lines of script.

*Written by the Diyanat Travels team.*
