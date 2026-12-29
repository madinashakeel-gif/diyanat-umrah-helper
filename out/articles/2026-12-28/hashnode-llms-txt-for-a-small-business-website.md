---
platform: Hashnode
status: DRAFT — not published; needs Shakeel's approval
title: "Writing an llms.txt for a Small Business Website: What Goes in Ours"
slug: llms-txt-for-a-small-business-website
tags: [seo, ai, webdev, llms-txt, small-business]
links_to:
  - url: https://www.diyanattravels.com/llms.txt
    anchor: "our llms.txt"
  - url: https://www.diyanattravels.com/
    anchor: "Diyanat Travels"
facts_as_of: 2026-12-28 (the live llms.txt file)
verify: "[VERIFY] Shakeel to confirm he is happy to discuss the file in public. Counts (about 29 KB, 117 links, 11 sections) were read from the live file on 28 Dec 2026 and will drift."
---

# Writing an llms.txt for a Small Business Website: What Goes in Ours

An `llms.txt` file is a plain Markdown file at the root of a site that describes the site for AI assistants: who you are, and which pages matter. It is a proposal, not a standard, and nobody can promise that a given assistant reads it. It is also cheap to write, and the exercise of writing one is useful in itself.

[Diyanat Travels](https://www.diyanattravels.com/) is a travel agency in Pakistan. This is what we put in [our llms.txt](https://www.diyanattravels.com/llms.txt) and what we learned doing it.

## The shape

The file is about 29 KB of Markdown with 117 links in 11 sections. It opens like this:

```markdown
# Diyanat Travels

> Travel agency in Wah Cantt, Pakistan (licence DTS-12187, issued by the
> Government of Punjab), specialising in group Umrah packages ...

- Office: Basement Amna Arcade, GT Road, Wah Cantt 47020, Pakistan
- Phone: +92 330 3786333 / +92 334 3786333
- WhatsApp: +92 334 3786333

## Key facts (entity)
- Legal / trading name: Diyanat Travels
- Licence: DTS-12187, issued by the Government of Punjab
- Hours: Saturday–Thursday 9 AM–8 PM; Friday 9 AM–1 PM and 3–8 PM
- Group Umrah packages include: ticket, visa, transport, hotel and Ziyarat
```

After that come sections of links grouped by topic: Umrah, Hajj, Hotels, Transport, Tours, Group tickets, Visas and tickets, Guides, a blog list and About. Every link has a one-line description of what the page contains.

## Five things we would do again

**1. Put the facts about the business first.** Name, what you do, where, licence, hours, phone. An assistant answering "is this agency licensed?" should not have to open a second page. The same facts should match your structured data and your contact page word for word.

**2. Describe each link, do not just list it.** A bare list of addresses is a sitemap. The description is where you say what question the page answers, for example that a price page gives "live 'from' prices by trip length" and what those prices include.

**3. Say what is not there.** Our ticket-only page states that no fares are published and that today's fare is given on WhatsApp. That stops a model from inventing a number to fill the gap. One entry for a Hajj guide says outright that the cost figures on it are official figures and "not Diyanat Travels prices".

**4. Keep volatile numbers out, or date them.** Prices change daily. A stale price in a file that machines quote is worse than no price. Point to the live page and describe it instead.

**5. Be boringly consistent.** Our two phone numbers appear together 24 times in the file, always in the same order and format. An earlier version described one number as the only WhatsApp line in some places and not in others. Mixed signals are how wrong contact details end up in an answer.

## Three things to watch

- **It drifts.** A hand-written file falls behind the site. Generate it in the same build that writes your pages, or review it on a schedule.
- **Do not list pages that redirect.** Every address should return 200. Check them with a script.
- **It is not a ranking trick.** Treat it as documentation for a reader that happens to be a program. If the pages it points to are thin, the file will not help.

## A minimal version for any small business

```markdown
# Business name

> One sentence: what you do, where, and any licence or registration.

- Address, phone, hours, email

## Key facts
- Legal name, year founded, licence number and who issued it
- What your service includes and excludes

## Services
- [Page title](https://example.com/page/): what question this page answers

## Guides
- [Guide title](https://example.com/guide/): one line, with the date it was last checked
```

That is an afternoon's work, and most of it is deciding what your key facts are. That decision is worth making whether or not a machine ever reads the file.

*Written by the Diyanat Travels team.*
