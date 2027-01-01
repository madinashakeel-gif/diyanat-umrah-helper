#!/usr/bin/env python3
"""Copy the site's own analytics tag into a page that lacks it (our budget calculator).

  python add_site_tag.py <copy of any live page> <page to patch>
Takes the three head scripts (late loader, tag loader, click events) and the <noscript> frame
exactly as the live page has them. Does nothing when the page already carries the tag.
"""
import re, sys
live = open(sys.argv[1], encoding="utf-8").read(); path = sys.argv[2]; page = open(path, encoding="utf-8").read()
if "googletagmanager.com" in page:
    print("tag already present:", path); sys.exit(0)
head = live[:live.index("</head>")]
scripts = re.findall(r"<script>.*?</script>", head, flags=re.S)
late = [x for x in scripts if "w.dtLate=function" in x]; tag = [x for x in scripts if "googletagmanager.com/gtm.js" in x]
clicks = [x for x in scripts if x.startswith("<script>/* conversions")]
ns = re.findall(r"<noscript><iframe src=\"https://www\.googletagmanager\.com/ns\.html\?id=GTM-[A-Z0-9]+\".*?</iframe></noscript>", live, flags=re.S)
assert len(late) == len(tag) == len(clicks) == len(ns) == 1, (len(late), len(tag), len(clicks), len(ns))
m = re.search(r"<meta charset=\"utf-8\">\n", page, flags=re.I); assert m and page.count("<body>\n") == 1
page = page[:m.end()] + late[0] + "\n" + tag[0] + "\n" + clicks[0] + "\n" + page[m.end():]
page = page.replace("<body>\n", "<body>\n" + ns[0] + "\n")
open(path, "w", encoding="utf-8").write(page); print("tag added:", path)
