# Schema review and recommended changes (Day 2)

Read from 22 live pages and the 410 departure pages on 24 Dec 2026. Nothing here is uploaded. All JSON-LD on the site parses without errors; the items below are improvements, ordered by value.

## 1. Home page FAQPage — remove non-standard properties

Each of the six questions carries `text`, `dateCreated` and `suggestedAnswer` next to `acceptedAnswer`. `suggestedAnswer` repeats the accepted answer word for word. Google's FAQ markup uses only `name` and `acceptedAnswer`; the duplicates add weight and can read as two competing answers.

Change each question from:

```json
{
  "@type": "Question",
  "name": "What is included in a Diyanat Travels group Umrah package?",
  "acceptedAnswer": { "@type": "Answer", "text": "…" },
  "text": "What is included in a Diyanat Travels group Umrah package?",
  "dateCreated": "2026-11-02",
  "suggestedAnswer": { "@type": "Answer", "text": "…" }
}
```

to:

```json
{
  "@type": "Question",
  "name": "What is included in a Diyanat Travels group Umrah package?",
  "acceptedAnswer": { "@type": "Answer", "text": "…" }
}
```

The other FAQ pages on the site (hub, hotels, city pages, departures) already use the clean form.

## 2. Home page FAQ — "starting price" gives no price

Current answer: "Rates change with flight and hotel costs. Please confirm today's rate on WhatsApp…". Replace it with the answer-first version in `home-faq-aeo-block.html`, which states the live "from" price with its date. The build script must refresh the figure whenever departures change.

## 3. TravelAgency block — make the price range one value site-wide

| Page | `priceRange` |
|---|---|
| Home and 16 other sampled pages | PKR 210,000 – PKR 883,100 |
| `/umrah-packages/` | PKR 210,000 – PKR **803,100** |

The low end (210,000) matches the lowest live departure today. The two high ends differ; one of them is stale or a typo. [VERIFY] the correct upper figure and write it from one place in the build.

Related: seven pages still say "from PKR 218,000" in their title or description while the lowest live price is PKR 210,000 (Karachi, SalamAir, departing 26 Dec 2026):
`/cheap-umrah-packages/`, `/umrah-cost-calculator/`, `/21-days-umrah-package/`, `/salamair-umrah-packages/`, `/umrah-package-room-types/`, `/december-school-holiday-family-umrah/`, `/blog/umrah-cost-from-pakistan/` (this last one is dated 27 Oct 2026, so it is consistent with its own date). `llms.txt` has one such line too. These should read the same live value.

## 4. TravelAgency block — phones

`telephone` is `+92-330-3786333` on every page; the second number appears only inside `contactPoint`. To match the "both numbers together" rule, give both:

```json
"telephone": ["+92-330-3786333", "+92-334-3786333"]
```

The first `contactPoint` is described as "Primary number, call or WhatsApp" while every WhatsApp link on the site goes to 0334. [VERIFY] which numbers answer WhatsApp, then word the two descriptions accordingly, for example "Call" for 0330 and "Call or WhatsApp" for 0334.

`foundingDate: 2024` is present only on About and Contact. Adding it to the shared block gives every page the same entity facts.

## 5. Product (410 departure pages) — add image and sku

Current markup has name, description, brand and a valid Offer (price, PKR, availability, validThrough, seller). It has no `image`, which Google lists as needed for product rich results, and no identifier. Add:

```json
"image": "https://www.diyanattravels.com/og-image.jpg",
"sku": "UG102451",
"category": "Umrah package"
```

Use the group code already in the URL for `sku`. Prefer a real hotel or package image over the generic one where the page has it. Do not add `aggregateRating` or `review` unless real, visible reviews exist on the page.

## 6. Article / BlogPosting — author

Author is an Organization ("Diyanat Travels" or "Diyanat Travels team"). For E-E-A-T, a named person with a short bio page is stronger:

```json
"author": {
  "@type": "Person",
  "name": "[VERIFY: real staff name]",
  "jobTitle": "[VERIFY]",
  "worksFor": { "@id": "https://www.diyanattravels.com/#agency" },
  "url": "https://www.diyanattravels.com/about-us/#team"
}
```

Only do this with a real person who agrees to be named. Two type names are in use (88 posts as `Article`, 5 as `BlogPosting`); either is valid, but one template is easier to maintain.

## 7. WebPage `name` out of step with `<title>`

`/umrah-package-price-in-pakistan/`: the title tag says 2027, the WebPage schema `name` and `description` say 2026. Generate both from the same string.

## 8. Hotel pages

Hotel schema has name, alternate names, address, city and images. It has no `geo`, `starRating` or `telephone`. Leave these out unless verified per hotel; do not estimate coordinates or stars.

## Not recommended

- `aggregateRating` on the agency without a visible, genuine review source.
- `Offer` prices on pages where the site itself says "no prices published" (Ramadan, January 2027 overview pages).
