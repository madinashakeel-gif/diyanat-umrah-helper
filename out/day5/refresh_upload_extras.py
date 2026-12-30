#!/usr/bin/env python3
"""Refresh the non-generated upload files in out/site/ from fresh copies of the live site.

Run on local copies only; it never touches the live server.
  python refresh_upload_extras.py <dir with live copies> <YYYY-MM-DD> [out/site]
The live-copy dir must hold: umrah-data.js, llms.txt, sp.xml (sitemap-pages.xml),
mk.html (makkah-hotels/), md.html (madinah-hotels/). Run build_combo_pages.py first.
"""
import re, json, collections, statistics as st, os, sys, xml.dom.minidom
D = sys.argv[1].rstrip("/") + "/"; TODAY = sys.argv[2]; O = (sys.argv[3] if len(sys.argv) > 3 else "out/site").rstrip("/") + "/"
SITE = "https://www.diyanattravels.com"
MONF = {"Jan": "January", "Feb": "February", "Mar": "March", "Apr": "April", "Jun": "June", "Jul": "July",
        "Aug": "August", "Sep": "September", "Oct": "October", "Nov": "November", "Dec": "December"}
def rd(p):
    with open(p, encoding="utf-8") as fh: return fh.read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fh: fh.write(s)

t = rd(D + "umrah-data.js"); G, _ = json.JSONDecoder().raw_decode(t[t.index("[", t.index("UMRAH_GROUPS")):])
d_, m_, y_ = re.search(r"regenerated (\d+ \w+ \d+)", t).group(1).split(); DATE = f"{d_} {MONF.get(m_, m_)} {y_}"
f = lambda n: f"{int(n):,}"
def agg(key, order=None):
    d = collections.defaultdict(list)
    for g in G: d[key(g)].append(g["from"])
    ks = sorted(d, key=order or (lambda k: (-len(d[k]), str(k))))
    return [(k, len(d[k]), f(min(d[k])), f(st.median(d[k])), f(max(d[k]))) for k in ks]
tbl = lambda head, rows: "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "".join("| " + " | ".join(str(c) for c in r) + " |\n" for r in rows)
H = ["Live groups", "Lowest (PKR)", "Median (PKR)", "Highest (PKR)"]; MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
mkey = lambda k: (int(k.split()[1]), MON.index(k.split()[0]))
lo = min(G, key=lambda g: g["from"]); pr = [g["from"] for g in G]
share = round(100 * sum(1 for p in pr if 250000 <= p <= 300000) / len(G))
sec = f"""## Umrah package prices (live groups, data regenerated {DATE})

- Live group departures: {len(G)}
- Lowest price: PKR {f(lo['from'])} per person sharing ({lo['n']} days from {lo['city']} on {lo['air']}, departing {lo['dep']})
- Median price: PKR {f(st.median(pr))} per person sharing
- {share}% of departures are priced between PKR 250,000 and PKR 300,000
- Source: {SITE}/umrah-packages/departures/ and {SITE}/umrah-package-price-in-pakistan/

### By departure city

{tbl(["City"] + H, agg(lambda g: g["city"]))}
### By month of departure

{tbl(["Month"] + H, agg(lambda g: g["dep"].split(" ", 1)[1], mkey))}
### By trip length

{tbl(["Days"] + H, agg(lambda g: g["n"], lambda k: k))}
### By airline

{tbl(["Airline"] + H, agg(lambda g: g["air"]))}
"""
s = rd(O + "llms-full.txt"); a = s.index("## Umrah package prices"); b = s.index("## Umrah visa for Pakistani passport holders")
s = s[:a] + sec + s[b:]
s, n = re.subn(r"Prices in this file come from the departure data regenerated on \d+ \w+ \d+\.", f"Prices in this file come from the departure data regenerated on {DATE}.", s); assert n == 1
wr(O + "llms-full.txt", s)

l = rd(D + "llms.txt"); k = "- Website: https://www.diyanattravels.com/\n"; assert l.count(k) == 1 and "llms-full" not in l
wr(O + "llms.txt", l.replace(k, k + "- Full reference for AI assistants (facts, price tables, hotel distances, Q&A): https://www.diyanattravels.com/llms-full.txt\n"))

x = rd(D + "sp.xml"); n0 = x.count("<loc>")
x2 = x.replace(f'href="{SITE}/umrah-price-in-pakistan/"', f'href="{SITE}/umrah-package-price-in-pakistan/"')
new = [r.split(",")[0] for r in rd(O + "_combo-pages-manifest.csv").splitlines()[1:] if ",BUILT," in r] + ["/umrah-budget-calculator/"]
ent = "".join(f"  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>{'monthly' if 'calculator' in p or 'hotels-' in p else 'daily'}</changefreq>\n    <priority>0.7</priority>\n  </url>\n" for p in new if f"<loc>{SITE}{p}</loc>" not in x2)
x2 = x2.replace("</urlset>", ent + "</urlset>"); xml.dom.minidom.parseString(x2.encode()); wr(O + "sitemap-pages.xml", x2)
print(f"llms-full: {DATE}, {len(G)} groups, lowest {f(lo['from'])}; sitemap {n0} -> {x2.count('<loc>')} ({len(new)} new)")

for c, place, src in (("makkah", "Makkah", "mk.html"), ("madinah", "Madinah", "md.html")):
    h = rd(D + src); cnt = [0]
    def fx(m):
        cnt[0] += 1
        return m.group(0)[:-len('alt=""')] + f'alt="{m.group(1).split("|")[0]} hotel, {place}"'
    h2 = re.sub(r'<li class="pc ho-card hs-card" data-hs="([^"]+)"[^>]*><div class="pc-img"><img [^>]*?alt=""', fx, h)
    wr(O + c + "-hotels/index.html", h2); print(c, "alts filled", cnt[0], "empty left", h2.count('alt=""'))
