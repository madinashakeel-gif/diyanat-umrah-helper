---
platform: Hashnode
status: DRAFT — not published; needs Shakeel's approval
title: "Our Site Audit Cried Wolf: Counting a String Is Not Checking a Link"
slug: site-audit-false-positive-tel-vs-whatsapp-links
tags: [testing, seo, python, webdev, monitoring]
links_to:
  - url: https://www.diyanattravels.com/
    anchor: "Diyanat Travels"
  - url: https://www.diyanattravels.com/contact-us/
    anchor: "contact page"
facts_as_of: 2027-01-01 (describes an audit error made on 27–28 Dec 2026 and corrected on 29 Dec 2026)
verify: "[VERIFY] Shakeel to confirm he is happy to publish this account of a mistake in the site audit."
---

# Our Site Audit Cried Wolf: Counting a String Is Not Checking a Link

[Diyanat Travels](https://www.diyanattravels.com/) has two public phone numbers. Both take calls. Only one is used for WhatsApp links. So our site audit had a simple rule: no page may have a WhatsApp link to the other number.

For two days the audit reported that three pages broke the rule. None of them did.

## The check

It looked like this:

```bash
curl -s https://www.example.com/about-us/ | grep -c '923001234567'
```

Any count above zero was reported as "WhatsApp link uses the wrong number". It went into a written report, twice, as an open issue for someone to fix.

The pages did contain the number, in markup like this:

```html
<a href="tel:+923001234567">0300-1234567</a>
```

That is a phone link, and it was correct. The check had found the digits and assumed the rest.

## Why it survived two reports

- **The result was plausible.** An earlier version of the site really had contained mixed WhatsApp numbers, so a few leftovers were easy to believe.
- **It was repeated, not re-examined.** The second report ran the same command and got the same count. Running a wrong check twice feels like confirmation and is not.
- **The output was a number.** A count of 3 hides what was matched. One line of context would have shown `tel:` straight away.

It came to light only when we went to prepare the fix and looked at the actual lines.

## The better check

Parse the links, then test the property you care about.

```python
from html.parser import HTMLParser
from urllib.parse import urlparse

WHATSAPP = "923007654321"

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.hrefs.append(href)

def wrong_whatsapp(html):
    p = Links()
    p.feed(html)
    bad = []
    for h in p.hrefs:
        u = urlparse(h)
        if u.netloc == "wa.me" and u.path.strip("/") != WHATSAPP:
            bad.append(h)
    return bad
```

It returns the offending links themselves, so a report can quote them. If your site also uses `api.whatsapp.com/send?phone=`, add that form too. Then write two small fixtures: a page with a correct `tel:` link that must pass, and a page with a wrong `wa.me` link that must fail. The first is the one we were missing.

## Rules we now follow

**Print the evidence, not the count.** Every finding carries the matched line or element. If nobody can see why it was flagged, it is not ready to report.

**Look at one example by hand before reporting.** It takes ten seconds.

**Test that the check can pass.** We had only ever asked "does it catch the bad case?". A check also needs a good case that looks similar.

**Correct it in the same place you reported it.** The next report said plainly that the earlier finding was wrong and why. Quietly dropping the item would have left someone searching for a bug that never existed.

False alarms have a cost beyond the wasted fix. After a few of them, people stop reading the audit, and then the real finding goes past as well.

On our own [contact page](https://www.diyanattravels.com/contact-us/) both numbers appear side by side, phone links and WhatsApp link together. It is exactly the kind of page a string count gets wrong.

*Written by the Diyanat Travels team. The phone numbers in the code samples are placeholders.*
