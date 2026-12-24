#!/usr/bin/env python3
"""Make smaller copies of hotel photos and add width/height + srcset to a hotel page.

Usage (run on a LOCAL copy of the site, never on the live server):
    python make_responsive_images.py <site_root> <page.html> [--width 640] [--write]

For every <img> on the page whose file is under /assets/hotels/ and wider than --width,
it writes "<name>-<width>.webp" next to the original (the original is never changed) and
rewrites the tag to carry width, height, srcset and sizes. Without --write it only reports.
Requires Pillow:  pip install Pillow
"""
import re, sys, os, argparse
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("root"); ap.add_argument("page")
ap.add_argument("--width", type=int, default=640)
ap.add_argument("--sizes", default="(max-width: 640px) calc(100vw - 2rem), 400px")
ap.add_argument("--write", action="store_true")
a = ap.parse_args()

html = open(a.page, encoding="utf-8").read()
saved = changed = 0

def fix(m):
    global saved, changed
    tag = m.group(0)
    src = re.search(r'\ssrc="(/assets/hotels/[^"]+\.webp)"', tag)
    if not src:
        return tag
    path = os.path.join(a.root, src.group(1).lstrip("/"))
    if not os.path.isfile(path):
        print("missing file:", src.group(1)); return tag
    with Image.open(path) as im:
        w, h = im.size
        new = tag
        if " width=" not in new:
            new = new.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
        if " srcset=" not in new and w > a.width:
            small = re.sub(r"\.webp$", f"-{a.width}.webp", path)
            if a.write and not os.path.exists(small):
                im.convert("RGB").resize((a.width, round(h * a.width / w)), Image.LANCZOS).save(small, "WEBP", quality=78, method=6)
            if os.path.exists(small):
                saved += os.path.getsize(path) - os.path.getsize(small)
            s = src.group(1)
            new = new.replace(f'src="{s}"', f'src="{s}" srcset="{s[:-5]}-{a.width}.webp {a.width}w, {s} {w}w" sizes="{a.sizes}"', 1)
    if new != tag:
        changed += 1
    return new

out = re.sub(r"<img\b[^>]*>", fix, html)
print(f"{changed} <img> tags updated; about {saved // 1024} KB saved per mobile visit")
if a.write:
    open(a.page, "w", encoding="utf-8").write(out)
