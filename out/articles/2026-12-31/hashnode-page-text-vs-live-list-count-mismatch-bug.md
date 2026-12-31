---
platform: Hashnode
status: DRAFT — not published; needs Shakeel's approval
title: "The Page Said 52, the List Showed 56: A Silent Filter Bug in a Static Page Generator"
slug: page-text-vs-live-list-count-mismatch-bug
tags: [debugging, python, static-site, testing, webdev]
links_to:
  - url: https://www.diyanattravels.com/
    anchor: "Diyanat Travels"
  - url: https://www.diyanattravels.com/umrah-packages/departures/
    anchor: "the live departures list"
facts_as_of: 2026-12-31 (the generator run and test of that day, on draft pages that are not yet live)
verify: "[VERIFY] Shakeel to confirm he is happy to publish this account of a bug in draft pages. Counts (382 groups, 20 without a sitemap entry, 9 of 21 pages affected, 52 vs 56) are from the 31 Dec 2026 run."
---

# The Page Said 52, the List Showed 56: A Silent Filter Bug in a Static Page Generator

[Diyanat Travels](https://www.diyanattravels.com/) is a static site. A Python script builds landing pages from a JSON data file of group departures. Each page has two parts that describe the same thing:

- **Server-side text**, written into the HTML by the generator: "56 upcoming groups, lowest price…", plus a table of the ten cheapest.
- **A client-side list**, drawn in the browser by a script that reads the same data file and filters it with attributes on a mount element.

Search engines and AI assistants read the first. Visitors look at the second. They have to agree.

This week they stopped agreeing on 9 of 21 draft pages, and nothing crashed.

## How it showed up

Before any page is uploaded, a Playwright test loads it at its future address and compares the number in the generated text with the number of items the live script reports. On one page the manifest said 52 and the browser said 56. Eight other pages were off by between one and ten.

The same test had passed on the same pages the day before.

## Finding it

The first suspicion was the data: perhaps the file had been regenerated between the build and the test. Fetching it again and comparing the two copies ruled that out. They were identical.

The second suspicion was the day-range filter. A "14 days" page includes trips of 13 to 16 days, and the browser script has its own copy of that range. Counting directly in the data gave 56, the same as the browser. So the browser was right and the generator was wrong.

That left the generator's input stage, and one line:

```python
G = [g for g in G if g["d"] >= TODAY and g["href"] and g.get("from")]
```

Each group gets an `href` by looking up its id in the departures sitemap, so the table can link to the group's own page. A group with no entry got an empty string, and the filter then dropped it.

That was a reasonable choice when it was written: a row without a link looked like a broken row. On the day it was written, every group had a sitemap entry, so the filter removed nothing and the tests passed.

Then the data file was refreshed and the sitemap was not. Twenty of 382 groups were new since the sitemap was last built. The generator silently dropped all twenty. The browser list, which never looks at the sitemap, showed them.

## The fix

Count what the visitor will see, and degrade the link instead of dropping the row.

```python
# Keep groups with no sitemap entry yet: the live list shows them,
# so the page text must count them too.
G = [g for g in G if g["d"] >= TODAY and g.get("from")]

def dlink(g):
    return f'<a href="{g["href"]}">{g["dep"]}</a>' if g["href"] else g["dep"]
```

After the change all 21 pages matched again.

## What we take from it

**A filter that removes nothing today is still a filter.** `and g["href"]` was a no-op on the day it was written. Code like that hides until its inputs drift apart.

**Two inputs with different refresh times will disagree.** The data file and the sitemap are built by different jobs. Any code that joins them needs a decided behaviour for "present in one, missing in the other". Ours had an accidental one.

**Compare the two renderings, not each against a spec.** Unit tests on the generator would have passed: given its inputs, it did what it was written to do. The bug only exists as a disagreement between server text and client list, so that disagreement is the thing to test.

**Log what you drop.** A single line, "dropped 20 groups with no page", would have made this a thirty-second diagnosis. Silent filters are the expensive kind.

**Prefer degrading to dropping.** A date without a link is a small flaw. A page that says 52 when the visitor counts 56 on [the live departures list](https://www.diyanattravels.com/umrah-packages/departures/) undermines every other number on it.

*Written by the Diyanat Travels team.*
