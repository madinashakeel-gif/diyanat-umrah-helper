---
platform: Hashnode
status: DRAFT — not published; needs Shakeel's approval
title: "Responsive Images on a Static Site: srcset, sizes and a 40-Line Pillow Script"
slug: responsive-images-srcset-static-site-pillow
tags: [webperf, html, python, images, static-site]
links_to:
  - url: https://www.diyanattravels.com/makkah-hotels/
    anchor: "our Makkah hotels list"
  - url: https://www.diyanattravels.com/
    anchor: "Diyanat Travels"
facts_as_of: 2026-12-30 (the image markup on the live hotel list page that day)
verify: "[VERIFY] Shakeel to confirm he is happy to show the site's image markup and this script in public. The markup quoted is from the live Makkah hotels page on 30 Dec 2026; the script is a simplified version of out/day3/make_responsive_images.py."
---

# Responsive Images on a Static Site: srcset, sizes and a 40-Line Pillow Script

[Diyanat Travels](https://www.diyanattravels.com/) runs on shared hosting with static HTML. There is no image CDN and no build pipeline that resizes pictures on request. The hotel list pages carry 60 photo cards each, and most visitors are on phones. Sending a desktop-sized photo to every phone is the easiest way to make such a page slow.

The fix needs no service and no framework: two files per photo and three attributes on the tag.

## The markup

This is one card image from [our Makkah hotels list](https://www.diyanattravels.com/makkah-hotels/):

```html
<img src="/assets/hotels/makkah/lolo-al-falah/01.webp"
     srcset="/assets/hotels/makkah/lolo-al-falah/01-400.webp 400w,
             /assets/hotels/makkah/lolo-al-falah/01.webp 768w"
     sizes="(max-width:560px) 92vw, (max-width:980px) 46vw, 390px"
     alt="" width="400" height="533"
     decoding="async" loading="lazy">
```

What each part does:

- **`srcset`** lists the files and their real pixel widths. The browser chooses; you only describe.
- **`sizes`** tells the browser how wide the image will be drawn before the CSS has loaded. Here: nearly full width on a phone, about half on a tablet, a fixed 390 px on desktop. If `sizes` is missing the browser assumes the full viewport width and tends to pick the large file.
- **`width` and `height`** let the browser reserve the space, so the page does not jump as photos arrive.
- **`loading="lazy"`** delays photos further down the page. Do not put it on the first image a visitor sees, because that one is usually the largest paint.

One thing in that snippet is wrong, and it is ours to fix: the empty `alt`. A hotel photo in a list is content, so it should carry the hotel's name.

## Getting `sizes` right

`sizes` is the part people guess at. Work it out from your layout:

1. Open the page at a phone width and measure the drawn width of the image as a share of the viewport. That is your `vw` value.
2. Repeat at each breakpoint where the grid changes columns.
3. Use the fixed pixel width for the widest layout.

A phone with a 390 px wide screen and a pixel ratio of 3 that is told `92vw` wants about 1,076 device pixels, so it will take the 768 px file. A phone with a ratio of 2 wants about 718 and also takes the 768. The 400 px file serves low-density screens and half-width layouts. That is worth knowing before deciding which widths to generate: pick them from the screens your visitors have.

## The script

A small Python script with Pillow makes the smaller copy and rewrites the tags. It never changes the original file, and without `--write` it only reports.

```python
#!/usr/bin/env python3
"""Usage: python responsive.py <site_root> <page.html> [--width 400] [--write]"""
import re, os, argparse
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("root"); ap.add_argument("page")
ap.add_argument("--width", type=int, default=400)
ap.add_argument("--sizes", default="(max-width:560px) 92vw, 390px")
ap.add_argument("--write", action="store_true")
a = ap.parse_args()

with open(a.page, encoding="utf-8") as fh:
    html = fh.read()

def fix(m):
    tag = m.group(0)
    src = re.search(r'\ssrc="(/assets/[^"]+\.webp)"', tag)
    if not src or " srcset=" in tag:
        return tag
    path = os.path.join(a.root, src.group(1).lstrip("/"))
    if not os.path.isfile(path):
        print("missing:", src.group(1)); return tag
    with Image.open(path) as im:
        w, h = im.size
        if " width=" not in tag:
            tag = tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
        if w <= a.width:
            return tag
        small = path[:-5] + f"-{a.width}.webp"
        if a.write and not os.path.exists(small):
            im.convert("RGB").resize((a.width, round(h * a.width / w)),
                                     Image.LANCZOS).save(small, "WEBP", quality=78)
    s = src.group(1)
    return tag.replace(f'src="{s}"',
        f'src="{s}" srcset="{s[:-5]}-{a.width}.webp {a.width}w, {s} {w}w" sizes="{a.sizes}"', 1)

out = re.sub(r"<img\b[^>]*>", fix, html)
if a.write:
    with open(a.page, "w", encoding="utf-8") as fh:
        fh.write(out)
```

Run it on a local copy of the site, look at the report, then run it again with `--write` and upload the new image files with the page.

## Things that go wrong

- **Uploading the page without the new image files.** The browser picks a file from `srcset` that does not exist and the card is blank. Upload images first.
- **Declaring a width the file does not have.** The `w` descriptor must be the real pixel width, or the browser's choice is wrong.
- **Regex on HTML.** It is acceptable here because the tags are generated by our own templates and are regular. On hand-written HTML, use a parser.
- **Generated pages.** If a script rebuilds the page every day, put the `srcset` into the template. A one-off rewrite is overwritten by the next build.

## Is it worth it?

On a list of 60 photos viewed mostly on phones, yes. Measure before and after with a throttled Lighthouse run on your own page, and look at the largest-paint time and the transferred image bytes. Those two numbers will tell you more than any general claim.

*Written by the Diyanat Travels team.*
