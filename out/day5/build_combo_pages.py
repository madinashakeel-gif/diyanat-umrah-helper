#!/usr/bin/env python3
"""Programmatic landing pages for Diyanat Travels (Day 5 templates).

Builds three page types as plain static HTML, using an existing live page as the
design shell so header, footer, CSS and scripts are whatever the site uses today:

  A. city x airline    /pia-umrah-packages-from-lahore/
  B. city x duration   /21-days-umrah-package-from-islamabad/
  C. hotel distance    /makkah-hotels-within-500m-of-haram/

Every number on a page comes from the input files; nothing is typed by hand.
The script only READS its inputs and only WRITES inside --out. It never touches
config.php, db.php or umrah-data.js.

Inputs (all local files):
  --shell      a saved copy of /pia-umrah-packages/ (any airline list page works)
  --data       umrah-data.js
  --departures sitemap-departures.xml   (to get each group's real page address)
  --pages      sitemap-pages.xml sitemap-hreflang.xml  (to link only to pages that exist)
  --makkah / --madinah  saved copies of /makkah-hotels/ and /madinah-hotels/
  --out        output folder (mirrors public_html)

Thresholds: a combination gets a NEW page only with at least --min groups (default 5
for airline pages, --min-days 10 for duration pages); the rest are listed in the
manifest as SKIPPED. A page that was already published (its folder is in --keep-dir,
default out/site next to this script) is rebuilt while it has any group left, so the
figures on a published page never go out of date. When it has none, the manifest
lists it as STALE: its copy on the site is then out of date and needs a decision.
"""
import argparse, collections, csv, datetime, html, json, os, re, urllib.parse

SITE = "https://www.diyanattravels.com"
WA = "https://wa.me/923343786333"
PHONES = "0330-3786333 / 0334-3786333"
MON = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# same day groups the live list uses: page label -> (lowest n, highest n)
DAY_GROUPS = {14: (13, 16), 21: (20, 22)}

ap = argparse.ArgumentParser()
for a in ("shell", "data", "departures", "makkah", "madinah", "out"):
    ap.add_argument("--" + a, required=True)
ap.add_argument("--pages", required=True, nargs="+")
ap.add_argument("--min", type=int, default=5)
ap.add_argument("--min-days", type=int, default=10)
ap.add_argument("--keep-dir", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site"))
ap.add_argument("--today", default=datetime.date.today().isoformat())
A = ap.parse_args()
TODAY = datetime.date.fromisoformat(A.today)
UPDATED = f"{TODAY.day} {TODAY.strftime('%B %Y')}"

esc = lambda s: html.escape(str(s), quote=True)
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def published(path):
    """True when this page was built and uploaded on an earlier day (its folder is in --keep-dir)."""
    return os.path.isfile(os.path.join(A.keep_dir, path.strip("/"), "index.html"))


# the site's budget calculator (built on Day 4) had no link from any page: link it from the package pages
CALC = ('<p>To plan the whole trip, our free <a href="/umrah-budget-calculator/">Umrah budget calculator</a> adds up the package, '
        'visa, daily spending and before-travel costs in PKR and SAR.</p>') if published("/umrah-budget-calculator/") else ""
pkr = lambda n: f"PKR {int(n):,}"
def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def pdate(s):
    d, m, y = s.split()
    return datetime.date(int(y), MON[m], int(d))


def dlink(g):
    return f'<a href="{g["href"]}">{g["dep"]}</a>' if g["href"] else g["dep"]


def listing(xs):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


# ---------- inputs ----------
raw = read(A.data)
G, _ = json.JSONDecoder().raw_decode(raw[raw.index("[", raw.index("UMRAH_GROUPS")):])
DEP_URL = {m.group(1): m.group(0) for m in re.finditer(r"/umrah-packages/departures/[^<]*-(ug\d+)/", read(A.departures))}
EXISTING = {u for f in A.pages for u in re.findall(r"<loc>" + re.escape(SITE) + r"([^<]*)</loc>", read(f))}
for g in G:
    g["d"] = pdate(g["dep"])
    g["href"] = DEP_URL.get(g["id"].replace("-", ""), "")
    g["top"] = max([o["p"] for o in g["opts"]] + [v for o in g["opts"] for v in (o.get("t") or []) if v])
# Keep groups that have no page in sitemap-departures.xml yet: the live list shows them, so the
# page text must count them too. They are shown without a link until their page is listed.
G = [g for g in G if g["d"] >= TODAY and g.get("from")]

shell = read(A.shell)
HEAD_END = shell.index("</head>")
MAIN_A, MAIN_B = shell.index('<main id="main">'), shell.index("</main>") + len("</main>")
m = re.search(r'<script type="application/ld\+json">\s*\{"@context": "https://schema.org", "@type": "TravelAgency".*?</script>', shell, re.S)
AGENCY = m.group(0)
main0 = shell[MAIN_A:MAIN_B]
LIST_A, LIST_B = main0.index('<section class="ul"'), main0.index('<div class="wrap ar-cols')
LIST = main0[LIST_A:LIST_B]                      # the live departures widget, unchanged
ICON = re.search(r'/assets/next/icons\.svg\?v=[0-9a-f]+', shell).group(0)


def head(title, desc, path, schemas, list_scripts=True):
    h = shell[:HEAD_END]
    url = SITE + path
    h = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", h, count=1, flags=re.S)
    for attr, key in (("name", "description"), ("property", "og:description"), ("name", "twitter:description")):
        h = re.sub(rf'(<meta {attr}="{key}" content=")[^"]*', lambda x: x.group(1) + esc(desc), h, count=1)
    for attr, key in (("property", "og:title"), ("name", "twitter:title")):
        h = re.sub(rf'(<meta {attr}="{key}" content=")[^"]*', lambda x: x.group(1) + esc(title), h, count=1)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda x: x.group(1) + url, h, count=1)
    h = re.sub(r'<meta name="keywords"[^>]*>\n?', "", h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda x: x.group(1) + url, h, count=1)
    h = re.sub(r'(<link rel="alternate" hreflang="[^"]*" href="' + re.escape(SITE) + r'(?:/ur|/ar)?)[^"]*"', lambda x: x.group(1) + path + '"', h)
    # 1 Jan 2027: ml.php redirects /ur/ and /ar/ to English until a page is 97% translated, so these pages
    # must not announce Urdu or Arabic versions
    h = re.sub(r'\s*<link rel="alternate" hreflang="(?:ur|ar)"[^>]*>', "", h)
    h = re.sub(r'<script type="application/ld\+json".*?</script>\n?', "", h, flags=re.S)
    if not list_scripts:
        h = re.sub(r'<script defer src="(/umrah-data\.js|/assets/dtx-filter-counts\.js|/assets/web/umrah-list\.js)[^>]*></script>\n?', "", h)
        h = re.sub(r'<link rel="stylesheet" href="/assets/web/umrah-list\.css[^>]*>\n?', "", h)
    blocks = [AGENCY] + ['<script type="application/ld+json">\n' + json.dumps(s, ensure_ascii=False) + "\n</script>" for s in schemas]
    return h + "\n".join(blocks) + "\n"


def crumbs(items):
    lis = "".join(f'<li><a href="{u}">{esc(n)}</a></li>' if u else f'<li aria-current="page">{esc(n)}</li>' for n, u in items)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        dict({"@type": "ListItem", "position": i, "name": n}, **({"item": SITE + u} if u else {})) for i, (n, u) in enumerate(items, 1)]}
    return f'<nav class="crumb" aria-label="Breadcrumb"><ol>{lis}</ol></nav>', ld


def faq(qas):
    h = '<h2 id="faq">Frequently Asked Questions</h2>\n<div class="qa">' + "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in qas) + "</div>"
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}
    return h, ld


def aside(h2, text, wa_text):
    q = urllib.parse.quote(wa_text, safe="")
    return (f'<aside class="office ar-quote" aria-labelledby="call"><h2 id="call">{esc(h2)}</h2><p>{esc(text)}</p>'
            f'<div class="acts"><a class="btn btn-wa" href="{WA}?text={q}" target="_blank" rel="noopener">'
            f'<svg class="ic ic-wa" aria-hidden="true"><use href="{ICON}#i-wa"/></svg>Chat on WhatsApp</a></div>'
            '<p><a href="tel:+923303786333"><bdi>0330-3786333</bdi></a> / <a href="tel:+923343786333"><bdi>0334-3786333</bdi></a></p>'
            "<p>Govt. Licence DTS-12187</p></aside>")


def write(path, doc):
    f = os.path.join(A.out, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(doc)


SHELL_PATH = re.search(r'<link rel="canonical" href="' + re.escape(SITE) + r'([^"]*)"', shell).group(1)


def chrome(part, path):
    """Header/footer of the shell page, with its language switcher pointed at this page."""
    return re.sub(r'(href="(?:/ur|/ar)?)' + re.escape(SHELL_PATH) + '"', lambda x: x.group(1) + path + '"', part)


def page(path, title, desc, schemas, main, list_scripts=True):
    write(path, head(title, desc, path, schemas, list_scripts) + chrome(shell[HEAD_END:MAIN_A], path) + main + chrome(shell[MAIN_B:], path))


MANIFEST = []


# ---------- A and B: filtered departure pages ----------
def departures_page(kind, city, air=None, days=None):
    lo, hi = DAY_GROUPS[days] if days else (0, 999)
    rows = [g for g in G if g["city"] == city and (not air or g["air"] == air) and lo <= g["n"] <= hi]
    code = rows[0]["cityCode"] if rows else ""
    cs = slug(city)
    if air:
        path, what = f"/{slug(air)}-umrah-packages-from-{cs}/", f"{air} Umrah Packages from {city}"
        short, noun, mount = f"{air} from {city}", f"{air} Umrah groups from {city}", f'data-air="{esc(air)}" data-city="{esc(city)}"'
    else:
        path, what = f"/{days}-days-umrah-package-from-{cs}/", f"{days} Days Umrah Package from {city}"
        short, noun, mount = f"{days} days from {city}", f"Umrah groups of {lo} to {hi} days from {city}", f'data-n="{days}" data-city="{esc(city)}"'
    live = published(path)
    need = 1 if live else (A.min if air else A.min_days)
    if len(rows) < need:
        MANIFEST.append([path, kind, "STALE" if live else "SKIPPED", len(rows), "", "",
                         "published page has no groups left: its copy on the site is out of date" if live else f"fewer than {need} groups"])
        return None
    rows.sort(key=lambda g: g["d"])
    n = len(rows)
    low = min(rows, key=lambda g: (g["from"], g["d"]))
    high = max(rows, key=lambda g: g["from"])
    first, last = rows[0], rows[-1]
    # wording for a published page that is down to one group, or to groups on a single date
    groups = "group" if n == 1 else "groups"
    noun_n = noun.replace(" groups ", " group ", 1) if n == 1 else noun
    span = first["dep"] if first["d"] == last["d"] else f"{first['dep']} to {last['dep']}"
    year = last["d"].year
    months = collections.Counter(g["d"].strftime("%B %Y") for g in rows)
    month_txt = listing([f"{k} ({v})" for k, v in months.items()])
    routes = collections.Counter(g["route"] for g in rows)
    route_txt = listing([f"{k} ({v})" for k, v in routes.most_common()])
    durs = sorted({g["n"] for g in rows})
    airs = collections.Counter(g["air"] for g in rows)
    title = f"{what} {year} | Diyanat"
    if len(title) > 60:
        title = f"{what} | Diyanat"
    desc = (f"{n} {noun_n}, {span}. Flights, visa, hotels and transport included, "
            f"from {pkr(low['from'])} per person.")
    city_page = f"/umrah-packages-from-{cs}/"
    air_page = f"/{slug(air)}-umrah-packages/" if air else ""
    trail = [("Home", "/"), ("Umrah Packages", "/umrah-packages/")]
    if city_page in EXISTING:
        trail.append((f"From {city}", city_page))
    trail.append((air or f"{days} days", ""))
    nav, bc = crumbs(trail)

    cheapest = sorted(rows, key=lambda g: (g["from"], g["d"]))[:10]
    trs = "".join(
        f'<tr><td>{dlink(g)}</td><td>{g["n"]} days</td>' + ("" if air else f'<td>{esc(g["air"])}</td>') +
        f'<td>{esc(g["route"])}</td><td>{pkr(g["from"])}</td></tr>' for g in cheapest)
    table = ('<div class="scroll"><table><caption>Lowest-priced ' + esc(short) + f' departures, {UPDATED}</caption>'
             '<thead><tr><th scope="col">Departure</th><th scope="col">Length</th>' + ("" if air else '<th scope="col">Airline</th>') +
             '<th scope="col">Route</th><th scope="col">From, per person (sharing)</th></tr></thead><tbody>' + trs + "</tbody></table></div>")

    def link(g):
        return f'<a href="{g["href"]}">this group page</a>' if g["href"] else "the live list above"
    high_li = "" if n == 1 else (f"<li>Highest starting price among these groups: {pkr(high['from'])} per person "
                                 f"({high['dep']}, {high['n']} days), see {link(high)}</li>\n")
    facts = f"""<!-- facts: generated from umrah-data.js by build_combo_pages.py -->
<h2 id="at-a-glance">{esc(short)} at a glance</h2>
<p>Figures are per-person starting prices in a sharing room, as stored for each group. Confirm on WhatsApp {PHONES} before booking.</p>
<ul>
<li>{n} upcoming {groups}, {span}</li>
<li>Lowest starting price: {pkr(low['from'])} per person ({low['dep']}, {low['n']} days), see {link(low)}</li>
{high_li}<li>Earliest departure: {first['dep']}, {first['n']} days, from {pkr(first['from'])} per person, see {link(first)}</li>
<li>By month: {esc(month_txt)}</li>
<li>Routes (number of groups): {esc(route_txt)}</li>
<li>Lengths available: {listing(durs)} days</li>
{"" if air else f"<li>Airlines (number of groups): {esc(listing([f'{k} ({v})' for k, v in airs.most_common()]))}</li>"}
<li>Last updated: {UPDATED}</li>
</ul>"""

    intro_links = []
    if city_page in EXISTING:
        intro_links.append(f'<a href="{city_page}">all Umrah packages from {esc(city)}</a>')
    if air_page in EXISTING:
        intro_links.append(f'<a href="{air_page}">all {esc(air)} Umrah packages</a>')
    intro = (f"<p>Diyanat Travels has {n} {esc(noun_n)} ({code}) open for booking, from {pkr(low['from'])} per person. "
             "Each price covers the ticket, visa, Makkah and Madinah hotels, transport and Ziyarat. "
             "Pick a date above to see its flight times and hotel choices"
             + (", or see " + " and ".join(intro_links) if intro_links else "") + ".</p>"
             "<p>Diyanat Travels is licensed by the Government of Punjab (licence DTS-12187) and books from its Wah Cantt office: "
             f"call {PHONES} or message WhatsApp 0334-3786333.</p>" + CALC)

    qas = [
        (f"How much is {'a ' + air + ' Umrah package' if air else 'a ' + str(days) + ' days Umrah package'} from {city}?",
         f"It starts from {pkr(low['from'])} per person in a sharing room, on the {low['dep']} departure ({low['n']} days). "
         + (f"Across the {n} current groups the starting price goes up to {pkr(high['from'])}. " if n > 1
            else "It is the only group listed at the moment. ")
         + "The price includes the ticket, visa, "
         f"hotels, transport and Ziyarat. Figures updated {UPDATED}."),
        (f"Which {'dates does ' + air + ' have' if air else 'dates are available'} for Umrah from {city}?",
         (f"{n} groups depart between {first['dep']} and {last['dep']}" if first["d"] != last["d"]
          else f"{n} {groups} {'departs' if n == 1 else 'depart'} on {first['dep']}")
         + f". By month: {month_txt}. The live list on this page shows every date and the seats left."),
        (f"Which route do these groups fly from {city}?",
         f"Routes on the current groups, with the number of groups on each: {route_txt}. Flight numbers and times are on each departure page."),
        (f"How long are {'these packages' if air else 'packages in this range'}?",
         ("The current group is" if n == 1 else "Current groups are") + f" {listing(durs)} days long. Makkah and Madinah nights for each hotel choice are shown on the departure page."),
        ("How do I book?",
         f"Message WhatsApp 0334-3786333 or call {PHONES} with your date and number of travellers. Our office is at Basement Amna Arcade, GT Road, Wah Cantt; Government of Punjab licence DTS-12187."),
    ]
    fq, fld = faq(qas)

    # links to sibling pages that this run also builds (filled in after all pages are known)
    sib = f"<!--siblings:{kind}:{city}:{air or days}-->"
    offers = {"@context": "https://schema.org", "@type": "WebPage", "@id": SITE + path + "#webpage", "url": SITE + path, "name": title,
              "inLanguage": "en-PK", "dateModified": TODAY.isoformat(), "publisher": {"@id": SITE + "/#agency"},
              "mainEntity": {"@type": "TouristTrip", "name": what, "touristType": "Umrah pilgrims", "provider": {"@id": SITE + "/#agency"},
                             "offers": {"@type": "AggregateOffer", "priceCurrency": "PKR", "lowPrice": low["from"],
                                        "highPrice": max(g["top"] for g in rows), "offerCount": n,
                                        "availability": "https://schema.org/InStock", "url": SITE + path}}}
    band = (f'<div class="band dark"><div class="wrap band-in"><div>{nav}<h1>{esc(what)}</h1>'
            '<p>Ticket, visa, hotels, transport and ziyarat included.</p></div>'
            '<a class="btn btn-pri" href="/umrah-packages/any-date/">Choose your own date</a></div></div>')
    lst = re.sub(r'(<div class="wrap ul-in" id="udMount")[^>]*>', lambda x: f'{x.group(1)} {mount} data-dtx-no-addon>', LIST, count=1)
    body = (f'<main id="main">\n{band}\n{lst}<div class="wrap ar-cols ar-land"><div class="panel prose ar-sheet">\n'
            f'<h2 id="about">{esc(what)}</h2>\n{intro}\n{facts}\n{table}\n{sib}\n{fq}\n</div>\n'
            + aside(f"Book {short}", "Send us your preferred date and number of travellers and we will confirm the seats and price.",
                    f"Assalamualaikum, I want {'a ' + air if air else 'a ' + str(days) + ' days'} Umrah package from {city}. Please share current departures.")
            + "\n</div>\n</main>")
    MANIFEST.append([path, kind, "BUILT", n, low["from"], title, desc])
    return dict(path=path, kind=kind, city=city, key=air or days, label=what, title=title, desc=desc, schemas=[bc, offers, fld], main=body)


pages = []
combos = collections.Counter((g["city"], g["air"]) for g in G)
for (city, air), _ in sorted(combos.items(), key=lambda kv: -kv[1]):
    if city in ("Dubai",):
        continue                                     # overseas groups have their own page
    p = departures_page("city-airline", city, air=air)
    if p:
        pages.append(p)
for city in sorted({g["city"] for g in G} - {"Dubai"}):
    for days in DAY_GROUPS:
        p = departures_page("city-duration", city, days=days)
        if p:
            pages.append(p)

for p in pages:   # sibling links: same city, and same airline or length in other cities
    same_city = [q for q in pages if q["city"] == p["city"] and q is not p]
    same_key = [q for q in pages if q["kind"] == p["kind"] and q["key"] == p["key"] and q is not p]
    lis = "".join(f'<li><a href="{q["path"]}">{esc(q["label"])}</a></li>' for q in same_city + same_key)
    block = f'<h2 id="related">Related Umrah packages</h2>\n<ul class="ar-links">{lis}</ul>' if lis else ""
    p["main"] = re.sub(r"<!--siblings:[^>]*-->", lambda x: block, p["main"])
    page(p["path"], p["title"], p["desc"], p["schemas"], p["main"])


# ---------- C: hotel distance pages ----------
def hotels(path_html):
    out = []
    g = lambda pat, b: (re.search(pat, b).group(1) if re.search(pat, b) else "")
    for m in re.finditer(r'<li class="pc ho-card hs-card" data-hs="[^"]*" data-band="(\d)" data-city="(\w+)" data-tier="[^"]*" data-m="([^"]*)">(.*?)</li>', read(path_html), re.S):
        b = m.group(4)
        out.append(dict(band=m.group(1), city=m.group(2), m=int(m.group(3)) if m.group(3).isdigit() else None,
                        name=html.unescape(g(r'<h3[^>]*><a href="[^"]+">([^<]+)', b)), url=g(r'<h3[^>]*><a href="([^"]+)"', b),
                        tag=html.unescape(g(r'<p class="tag">([^<]*)', b)), street=html.unescape(g(r'<div class="ho-at"><p>([^<]*)', b))))
    return out


BANDS = {"1": ("within-500m-of", "Within 500 m of", "up to 500 m from"),
         "2": ("500m-to-1km-from", "500 m to 1 km from", "between 500 m and 1 km from"),
         "3": ("over-1km-and-shuttle", "Over 1 km and Shuttle Hotels,", "more than 1 km from, or with a shuttle to,")}
hotel_pages = []
for src, city, mosque, short in ((A.makkah, "Makkah", "Masjid al-Haram", "Haram"), (A.madinah, "Madinah", "Masjid an-Nabawi", "Masjid Nabawi")):
    H = hotels(src)
    the = "the Haram" if city == "Makkah" else short
    hub = f"/{city.lower()}-hotels/"
    for band, (bslug, btitle, bphrase) in BANDS.items():
        rows = sorted([h for h in H if h["band"] == band and h["url"]], key=lambda h: (h["m"] is None, h["m"] or 0, "–" in h["tag"], h["name"]))
        path = f"/{city.lower()}-hotels-{bslug}{'' if band == '3' else '-' + slug(short)}/"
        live = published(path)
        if len(rows) < (2 if live else 8):
            MANIFEST.append([path, "hotel-distance", "STALE" if live else "SKIPPED", len(rows), "", "",
                             "published page has fewer than 2 hotels left: its copy on the site is out of date" if live else "fewer than 8 hotels"])
            continue
        what = f"{city} Hotels {btitle} {short}" if band != "3" else f"{city} Hotels Over 1 km from {short} and Shuttle Hotels"
        title = f"{what} | Diyanat"
        if len(title) > 60:
            title = what
        known = [h for h in rows if h["m"] is not None]
        dist = lambda h: h["tag"] or (f"About {h['m']:,} m" if h["m"] is not None else "Distance not listed")
        desc = f"{len(rows)} {city} hotels {bphrase} {the}, nearest first, with the distance shown on each hotel page. Rates on WhatsApp."
        nav, bc = crumbs([("Home", "/"), (f"{city} Hotels", hub), (btitle.rstrip(",") + (" " + short if band != "3" else ""), "")])
        trs = "".join(f'<tr><td>{i}</td><td><a href="{h["url"]}">{esc(h["name"])}</a></td><td>{esc(dist(h))}</td><td>{esc(h["street"]) or "—"}</td></tr>'
                      for i, h in enumerate(rows, 1))
        table = (f'<div class="scroll"><table><caption>{esc(what)}, nearest first, {UPDATED}</caption><thead><tr><th scope="col">#</th>'
                 f'<th scope="col">Hotel</th><th scope="col">Distance from {esc(short)}</th><th scope="col">Street or area</th></tr></thead><tbody>{trs}</tbody></table></div>')
        qas = [(f"How many {city} hotels do you list {bphrase} {the}?",
                f"{len(rows)} hotels, as of {UPDATED}. " + (f"The nearest is {known[0]['name']} ({dist(known[0]).lower()})." if known else "Their distances are on each hotel page."))]
        if len(known) >= 3:
            qas.append((f"Which hotels in this list are nearest to {the}?",
                        "The three nearest are " + listing([f"{h['name']} ({dist(h).lower()})" for h in known[:3]]) + ". Distances are the ones shown on each hotel page and are approximate."))
        qas.append(("How do I get the rate for one of these hotels?",
                    f"Message WhatsApp 0334-3786333 or call {PHONES} with the hotel name, dates and number of people. Rates change with the date, so we quote them live."))
        fq, fld = faq(qas)
        il = {"@context": "https://schema.org", "@type": "ItemList", "name": what, "numberOfItems": len(rows), "itemListElement": [
            {"@type": "ListItem", "position": i, "name": h["name"], "url": SITE + h["url"]} for i, h in enumerate(rows, 1)]}
        intro = (f"<p>These {len(rows)} {city} hotels are {bphrase} {mosque}, listed nearest first. Distances are the approximate figures shown on each "
                 f'hotel page. See <a href="{hub}">all {city} hotels</a> for photos and the full list.</p>')
        body = (f'<main id="main">\n<div class="band dark"><div class="wrap band-in"><div>{nav}<h1>{esc(what)}</h1>'
                f'<p>Nearest first, with the distance shown on each hotel page.</p></div></div></div>\n'
                f'<div class="wrap ar-cols ar-land"><div class="panel prose ar-sheet">\n{intro}\n{table}\n<!--hotel-siblings:{city}:{band}-->\n{fq}\n</div>\n'
                + aside("Ask for a hotel rate", "Send us the hotel name, your dates and number of people and we will send today's rate.",
                        f"Assalamualaikum, I want hotel rates in {city}.") + "\n</div>\n</main>")
        hotel_pages.append(dict(path=path, city=city, band=band, label=what, title=title, desc=desc, schemas=[bc, il, fld], main=body))
        MANIFEST.append([path, "hotel-distance", "BUILT", len(rows), "", title, desc])
for p in hotel_pages:
    lis = "".join(f'<li><a href="{q["path"]}">{esc(q["label"])}</a></li>' for q in hotel_pages if q is not p and (q["city"] == p["city"] or q["band"] == p["band"]))
    p["main"] = p["main"].replace(f'<!--hotel-siblings:{p["city"]}:{p["band"]}-->', f'<h2 id="related">Other distance lists</h2>\n<ul class="ar-links">{lis}</ul>')
    page(p["path"], p["title"], p["desc"], p["schemas"], p["main"], list_scripts=False)

os.makedirs(A.out, exist_ok=True)
with open(os.path.join(A.out, "_combo-pages-manifest.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["path", "type", "status", "items", "lowest_price_pkr", "title", "description_or_reason"])
    w.writerows(MANIFEST)
built = [r for r in MANIFEST if r[2] == "BUILT"]
with open(os.path.join(A.out, "_combo-pages-sitemap-entries.xml"), "w", encoding="utf-8") as f:
    f.write("".join(f"  <url><loc>{SITE}{r[0]}</loc><lastmod>{TODAY.isoformat()}</lastmod></url>\n" for r in built))
print(f"built {len(built)} pages, skipped {len(MANIFEST) - len(built)}")
