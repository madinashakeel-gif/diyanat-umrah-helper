---
platform: Hashnode
status: DRAFT — not published; needs Shakeel's approval
title: "Running a 2,000-Page Travel Site on Shared Hosting with Static HTML and One Data File"
slug: static-travel-site-on-shared-hosting
tags: [webdev, php, seo, static-site, performance]
links_to:
  - url: https://www.diyanattravels.com/
    anchor: "Diyanat Travels"
  - url: https://www.diyanattravels.com/umrah-packages/
    anchor: "the live departures list"
facts_as_of: 2026-12-27 (read from the live site and its files)
verify: "[VERIFY] Shakeel to confirm (a) he is happy to describe the site's internals in public, and (b) the description matches how the build really runs. Page and departure counts are from the 24 and 27 Dec 2026 checks."
---

# Running a 2,000-Page Travel Site on Shared Hosting with Static HTML and One Data File

[Diyanat Travels](https://www.diyanattravels.com/) is a travel agency in Wah Cantt, Pakistan. Its website lists several hundred Umrah group departures with prices that change every day, in English, Urdu and Arabic. It runs on ordinary shared hosting: PHP and MySQL, no Node server, no containers, no build pipeline on the host.

This post describes the shape of that setup. None of it is novel. It is a useful reminder of how far plain files go.

## The constraint

Shared hosting gives you a document root, PHP, a database and `.htaccess`. You cannot keep a process running. Whatever serves the site has to be a file on disk or a short PHP request.

The content has two speeds. Guides, hotel pages and city pages change rarely. Departure prices and seat counts change daily.

## One data file, regenerated daily

All departures live in a single JavaScript file that the booking system regenerates. Its header comment says when it was built and how to read it:

```js
/* Umrah group departures — regenerated 27 Dec 2026; prices rounded up to the nearest 100.
   dep/ret = travel dates, n = total nights, city = departure city, from = lowest
   offered price (PKR), ... opts = hotel choices ... */
const UMRAH_GROUPS = [ { "id": "ug-103030", "city": "Islamabad", "air": "Saudia", "n": 14, ... } ];
```

On 27 December 2026 that array held 399 groups. The file is about 900 KB raw and compresses to a small fraction of that.

Two things read it:

- **The browser**, to draw the filterable list of departures.
- **The build scripts**, to write facts into the HTML: lowest price, number of groups, date ranges, and a static page for each departure.

Because both read the same file, the number in the page text and the number in the live list cannot drift apart for longer than one build.

## List pages are the same page with a different attribute

There is one list component. A page for a city, an airline, a trip length or a month is the same markup with a data attribute on the mount element:

```html
<div id="udMount" data-city="Lahore"></div>
<div id="udMount" data-air="PIA"></div>
<div id="udMount" data-n="21"></div>
<div id="udMount" data-month="2027-01"></div>
```

The script reads those as default filters. Attributes combine, so a page for one airline from one city needs no new code, only `data-air` and `data-city` together. If a default filter matches nothing in today's data, the page says so instead of silently showing everything.

The HTML around the list is static and written at build time, so a crawler that runs no JavaScript still gets the heading, the facts and the links.

## Translation as a layer, not a second site

Urdu and Arabic are not separate page trees. A rewrite rule sends `/ur/...` and `/ar/...` to one PHP script with the language and the path:

```apache
RewriteRule ^(ar|ur)(/.*)?$ /ml.php?lang=$1&p=$2 [L,QSA]
```

The script loads the English HTML file for that path, replaces text using a dictionary, sets `lang` and `dir="rtl"`, rewrites internal links to stay in the language, and caches the result. The cache is invalidated by file modification times, so a rebuilt English page or an updated dictionary produces a fresh translation on the next request. Strings with no dictionary entry are logged to a "missing" file, which becomes the translator's to-do list.

Numbers are handled separately from words. Digits are pulled out before the dictionary lookup and put back afterwards, so "from PKR 260,500" and "from PKR 261,700" are the same sentence to the dictionary.

The cost of this design is that a new English sentence shows untranslated until someone adds it. The benefit is that every English page has Urdu and Arabic versions the moment it exists, with matching `hreflang` tags.

## What stays out of reach

`.htaccess` denies requests for build scripts, data dumps, backups and staging folders. On a host where everything lives under one document root, that file is the security boundary, and it is worth testing from outside: request each private path and confirm a 403.

## What we would tell someone starting the same way

- **Put volatile data in one file and make everything read it.** Pages, lists and structured data then agree by construction.
- **Write the facts into the HTML at build time.** Search engines and AI assistants quote text they can read without running scripts.
- **Date every generated number.** A price without "as of" is a liability the day after.
- **Budget the data file.** A single file is simple, but it is on the critical path of every list page. Ask the browser for it early, and watch its size as the catalogue grows.
- **Keep a plain-text summary for machines.** The site publishes an `llms.txt` describing the business and linking its key pages.

The result is a site of roughly 2,300 URLs across three languages that is, at request time, almost entirely file reads. You can see the list component on [the live departures list](https://www.diyanattravels.com/umrah-packages/).

*Written by the Diyanat Travels team.*
