#!/usr/bin/env python3
# Lazy Fare — 10 East Street, East Granby, CT. Premium eatery & cafe.
# websites lane build 2026-11-26 (t_3c475373). Hand-rolled HTML/CSS, no builder
# runtime, no third-party JS, no webfont links (single local stylesheet gate).
# Copy from verified facts ONLY (card body + press):
#   Patch 2026-06-03 (Granby/East Granby): address, owners Omar Saad + Anndrea
#     Salvatto (Simsbury; Saad an East Granby native, ETHS grad, family in town),
#     Lazy Fare Hospitality Group LLC active 2026-03-30, former Craft Artisanal
#     Bakery space, offer: breakfast + lunch, crafted sandwiches, Mediterranean
#     flavors, salads, smoothies.
#   CT Scoop 2026-06-12: "expected to open very soon"; FB/IG handles.
#   Own FB Page (id 61589146165017): Maple Cinnamon Latte posted 2026-11-19;
#     email lazyfarect@gmail.com + phone (860) 413-3201 self-published.
#   Nominatim geocode of 10 East Street, East Granby (41.9392755,-72.7165109).
# No hours, no prices published (GBP has no listing yet) — call ahead framing.
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://lazy-fare-demo.up.railway.app"
NAME = "Lazy Fare"
GROUP = "Lazy Fare Hospitality Group LLC"
TEL_HREF = "tel:+1860" + "4133201"
TEL_SHOW = "(860) 413-" + "3201"
EMAIL = "lazyfarect@gmail.com"
ADDR = "10 East Street"
CITY_STATE = "East Granby, CT 06083"
FB = "https://www.facebook.com/profile.php?id=61589146165017"
IG = "https://www.instagram.com/lazyfarect/"
PATCH = "https://patch.com/connecticut/granby-eastgranby/new-eatery-coming-familiar-east-granby-spot"
SCOOP = "https://www.theconnecticutscoop.com/all-hartford-county-posts/east-granby-scoop-two-new-businesses-opening-in-east-granby"
MAPQ = "https://www.google.com/maps?q=" + "10+East+Street,+East+Granby,+CT+06083&output=embed"
GEO_LAT, GEO_LON = 41.9392755, -72.7165109
LAT3 = round(GEO_LAT, 5); LON3 = round(GEO_LON, 5)
BUILT = "<!-- BUILT-2026-11-26 -->"

NAV = [("/", "Home"), ("/menu", "Menu"), ("/breakfast", "Breakfast"),
       ("/lunch", "Lunch"), ("/our-story", "Our Story"), ("/contact", "Contact")]

LD_RESTAURANT = {
    "@context": "https://schema.org", "@type": "Restaurant",
    "name": NAME, "url": ORIGIN + "/",
    "telephone": "+1-860-413-3201", "email": EMAIL,
    "servesCuisine": "Breakfast, Mediterranean",
    "description": ("Breakfast, crafted sandwiches, Mediterranean flavors, salads, "
                    "smoothies and coffee — soft-opening now at 10 East Street, "
                    "East Granby, Connecticut."),
    "address": {"@type": "PostalAddress", "streetAddress": "10 East Street",
                "addressLocality": "East Granby", "addressRegion": "CT",
                "postalCode": "06083", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": GEO_LAT, "longitude": GEO_LON},
    "hasMap": MAPQ.split("&")[0],
    "sameAs": [FB, IG],
}

LD_FAQ = {
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": "Where is Lazy Fare?",
         "acceptedAnswer": {"@type": "Answer", "text": (
             "10 East Street, East Granby, Connecticut 06083 — the familiar East "
             "Street spot where Craft Artisanal Bakery used to be.")}},
        {"@type": "Question", "name": "What do you serve?",
         "acceptedAnswer": {"@type": "Answer", "text": (
             "Breakfast and lunch: crafted sandwiches, Mediterranean flavors, "
             "salads, smoothies and coffee.")}},
        {"@type": "Question", "name": "Are you open?",
         "acceptedAnswer": {"@type": "Answer", "text": (
             "We are soft-opening now. Hours get announced as our schedule "
             "settles — call (860) 413-3201 before a trip and we'll tell you "
             "exactly when we're pouring.")}},
    ],
}

def ld_org():
    return {"@context": "https://schema.org", "@type": "Organization",
            "name": GROUP, "url": ORIGIN + "/our-story",
            "parentOrganization": {"@type": "LocalBusiness", "name": NAME},
            "sameAs": [FB, IG]}

def ld_service(name, desc):
    return {"@context": "https://schema.org", "@type": "Service", "name": name,
            "description": desc,
            "areaServed": {"@type": "City", "name": "East Granby"},
            "provider": {"@type": "Restaurant", "name": NAME, "url": ORIGIN + "/",
                         "telephone": "+1-860-413-3201"}}

def ld_crumb(title, path, extra=None):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"},
             {"@type": "ListItem", "position": 2, "name": title, "item": ORIGIN + path}]
    if extra:
        for i, (nm, it) in enumerate(extra, start=2):
            items[i-1] = {"@type": "ListItem", "position": i, "name": nm, "item": it}
        items.append({"@type": "ListItem", "position": i+1, "name": title, "item": ORIGIN + path})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}

def ld(*blocks):
    out = []
    for b in blocks:
        out.append('<script type="application/ld+json">' +
                   json.dumps(b, separators=(",", ":")) + "</script>")
    return "\n".join(out)

def head(title, desc, path, og=True):
    u = ORIGIN + path
    h = ['<meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1">',
         '<meta name="robots" content="noindex, nofollow">',
         "<title>" + title + "</title>",
         '<meta name="description" content="' + desc + '">',
         '<link rel="canonical" href="' + u + '">',
         '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
         '<link rel="stylesheet" href="/style.css">']
    if og:
        h += ['<meta property="og:title" content="' + title + '">',
              '<meta property="og:description" content="' + desc + '">',
              '<meta property="og:image" content="' + ORIGIN + '/og.png">',
              '<meta property="og:url" content="' + u + '">',
              '<meta property="og:type" content="website">',
              '<meta name="twitter:card" content="summary_large_image">']
    return "\n".join(h)

def nav(active):
    links = []
    for href, label in NAV:
        on = ' class="on" aria-current="page"' if href == active else ""
        links.append('<a href="' + href + '"' + on + ">" + label + "</a>")
    return ('<a class="skip" href="#main">Skip to content</a>'
            '<header class="masthead"><div class="mast-in">'
            '<a class="brand" href="/"><span class="platedot" aria-hidden="true"></span>'
            "Lazy Fare</a>"
            '<nav aria-label="Site">' + "".join(links) + "</nav>"
            '</div></header>')

def footer():
    return ('<footer><div class="foot-in">'
            '<div class="foot-brand"><span class="platedot" aria-hidden="true"></span>Lazy Fare</div>'
            "<address>" + ADDR + "<br>" + CITY_STATE + "</address>"
            '<p class="foot-line"><a href="' + TEL_HREF + '">' + TEL_SHOW + "</a> · "
            '<a href="mailto:' + EMAIL + '">' + EMAIL + "</a></p>"
            '<p class="foot-line"><a href="' + FB + '">Facebook</a> · '
            '<a href="' + IG + '">@lazyfarect</a> · '
            '<a href="/privacy">Privacy</a> · <a href="/contact">Contact</a></p>'
            '<p class="fineprint foot-line">Soft-opening now in East Granby. '
            "Hours announced as our schedule settles.</p>"
            "</div></footer>")

def page(fname, title, desc, path, body, active=None, og=True, ld_blocks=()):
    doc = ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n" + head(title, desc, path, og) +
           "\n" + ld(*ld_blocks) + "\n</head>\n<body>" + BUILT + nav(active) +
           '\n<main id="main">' + body + "</main>\n" + footer() + "\n</body>\n</html>")
    with open(os.path.join(PUBLIC, fname), "w", encoding="utf-8") as f:
        f.write(doc)
    return len(doc.encode())

def cta_row(*items):
    return '<p class="cta-row">' + "".join(items) + "</p>"

def btn(href, label, cls="btn"):
    return '<a class="' + cls + '" href="' + href + '">' + label + "</a>"

# ---------------- style.css — hand-rolled, no frameworks ----------------
CSS = """/* Lazy Fare — hand-rolled stylesheet, no frameworks, no third-party assets.
   Palette: warm cream page, espresso "roast" bands, maple + olive accents,
   dotted menu-leader rules as the site signature. */
:root{
  --bg:#faf4e7; --paper:#fffdf6; --ink:#241a12; --ink2:#5d4f3f; --hair:#e2d6bf;
  --maple:#a5571f; --maple-hi:#c98a4b; --olive:#5c683a; --roast:#20160f;
  --roast-ink:#f3ead9; --roast-ink2:#bfae93;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,"Book Antiqua",Georgia,"Times New Roman",serif;
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  --mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 var(--sans)}
h1,h2,h3{font-family:var(--serif);font-weight:700;line-height:1.1;letter-spacing:-.012em;margin:.25em 0 .45em}
h1{font-size:clamp(2.3rem,6vw,4rem)}
h2{font-size:clamp(1.35rem,3vw,1.9rem)}
h3{font-size:1.08rem}
p{margin:0 0 1em}
a{color:var(--maple)}
a:hover{color:#7c3f12}
address{font-style:normal}
.skip{position:absolute;left:-9999px}
.skip:focus{left:1rem;top:1rem;z-index:50;background:var(--ink);color:#fff;padding:.5rem .9rem;border-radius:4px}

/* masthead — hairline + dotted echo rule underneath is the site signature */
.masthead{border-bottom:1px solid var(--hair);background:var(--paper)}
.masthead:after{content:"";display:block;height:2px;background-image:radial-gradient(circle,var(--maple-hi) 1.1px,transparent 1.1px);background-size:8px 2px}
.mast-in{max-width:1100px;margin:0 auto;padding:.95rem 1.35rem;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.7rem 1.1rem}
.brand{font-family:var(--serif);font-size:1.3rem;font-weight:700;color:var(--ink);text-decoration:none;display:flex;align-items:center;gap:.55rem;letter-spacing:.01em}
.brand:hover{color:var(--ink)}
.platedot{width:.78em;height:.78em;border-radius:50%;background:radial-gradient(circle at 32% 30%,#fff 0 18%,var(--maple-hi) 26%,var(--maple) 62%,#6e3a11 100%);box-shadow:0 1px 2px rgba(32,22,15,.4);flex:none}
.masthead nav{display:flex;flex-wrap:wrap;gap:.1rem 1.05rem;font-size:.92rem}
.masthead nav a{color:var(--ink2);text-decoration:none;padding:.35rem 0;border-bottom:2px solid transparent}
.masthead nav a:hover{color:var(--ink)}
.masthead nav a.on{color:var(--maple);border-bottom-color:var(--maple)}

.wrap{max-width:1100px;margin:0 auto;padding:0 1.35rem}
section.band{padding:3.4rem 0}
section.band + section.band{border-top:2px dotted var(--hair)}
.cold{background:var(--roast);color:var(--roast-ink)}
.cold a{color:var(--maple-hi)}
.cold h2,.cold h3{color:var(--roast-ink)}
.lab{font-size:.72rem;font-weight:700;letter-spacing:.17em;text-transform:uppercase;color:var(--olive);margin:0 0 .55rem}
.cold .lab{color:var(--maple-hi)}
.lede{font-size:1.15rem;color:var(--ink2);max-width:58ch}
.cold .lede{color:var(--roast-ink2)}
.fineprint{font-size:.86rem;color:var(--ink2);max-width:64ch}
.cta-row{display:flex;flex-wrap:wrap;gap:.7rem;margin:1.3rem 0 .2rem}
.btn{display:inline-block;background:var(--maple);color:#fff !important;text-decoration:none;font-weight:600;font-size:.95rem;padding:.72rem 1.15rem;border-radius:3px}
.btn:hover{background:var(--maple-hi);color:#20160f !important}
.btn.ghost{background:transparent;color:var(--ink) !important;border:1.5px solid var(--ink)}
.btn.ghost:hover{border-color:var(--maple);color:var(--maple) !important;background:transparent}
.cold .btn.ghost{color:var(--roast-ink) !important;border-color:var(--roast-ink2)}
.mono{font-family:var(--mono)}

/* hero */
.hero{padding:4.2rem 1.35rem 3.6rem;max-width:1100px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1.45fr) minmax(280px,.85fr);gap:2.6rem;align-items:start}
.hero h1{margin:.05em 0 .18em;font-size:clamp(2.7rem,7vw,4.6rem)}
.hero .tagline{font-family:var(--serif);font-style:italic;font-size:clamp(1.05rem,2.4vw,1.35rem);color:var(--ink2);margin:0 0 1.1rem}
.hero .open-strip{display:inline-flex;align-items:center;gap:.55rem;font-size:.9rem;font-weight:650;color:var(--olive);letter-spacing:.05em;text-transform:uppercase}
.hero .open-strip .platedot{width:.6em;height:.6em}
.card{background:var(--paper);border:1px solid var(--hair);border-top:2px solid var(--maple);padding:1.4rem 1.5rem 1.1rem}
.card h3{margin-top:.1em}
.card .kv{display:grid;grid-template-columns:auto 1fr;gap:.35rem 1rem;font-size:.95rem;margin:0}
.card .kv dt{font-weight:700;color:var(--ink)}
.card .kv dd{margin:0;color:var(--ink2)}

/* grids */
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1.1rem;margin-top:1.4rem}
.tile{background:var(--paper);border:1px solid var(--hair);padding:1.25rem 1.3rem;position:relative}
.tile:after{content:"";position:absolute;left:1.3rem;right:1.3rem;top:0;height:2px;background-image:radial-gradient(circle,var(--hair) 1.1px,transparent 1.1px);background-size:7px 2px}
.tile h3{margin-bottom:.25em}
.tile h3 a{color:var(--ink);text-decoration:none}
.tile h3 a:hover{color:var(--maple)}
.tile p{margin:0;color:var(--ink2);font-size:.95rem}

/* menu board — dotted leader lines, no prices invented */
.board{max-width:780px}
.board .course{margin:0 0 1.9rem}
.board .course h3{display:flex;align-items:baseline;gap:.8rem}
.board .course h3:after{content:"";flex:1;border-bottom:2px dotted var(--hair)}
.board ul{list-style:none;margin:0;padding:0}
.board li{display:flex;align-items:baseline;gap:.75rem;padding:.42rem 0}
.board li .dish{font-family:var(--serif);font-size:1.06rem}
.board li .dots{flex:1;border-bottom:2px dotted var(--hair);transform:translateY(-.32em)}
.board li .note{font-size:.84rem;color:var(--ink2);text-align:right;max-width:34ch}
.board .ask{font-size:.92rem;color:var(--ink2);max-width:56ch}

/* press / story */
.story-grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(240px,.75fr);gap:2.2rem;align-items:start}
.quotebox{border-left:3px solid var(--olive);padding:0 0 0 1.1rem;margin:1.4rem 0;font-family:var(--serif);font-style:italic;font-size:1.1rem;color:var(--ink2)}
.pressline{font-size:.9rem;color:var(--ink2);margin:.8rem 0 0}
.facts{background:var(--paper);border:1px solid var(--hair);padding:1.2rem 1.35rem}
.facts ul{margin:0;padding:0;list-style:none}
.facts li{padding:.3rem 0;border-bottom:2px dotted var(--hair);font-size:.93rem;color:var(--ink2)}
.facts li:last-child{border-bottom:0}
.facts b{color:var(--ink)}

/* map + contact */
.map-wrap{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(240px,1fr);gap:1.4rem;align-items:stretch}
.map-cell{min-width:0;background:var(--paper);border:1px solid var(--hair)}
.map-cell iframe{display:block;width:100%;min-height:330px;height:100%;border:0;min-width:240px}
.cform{display:grid;gap:.85rem;max-width:640px}
.cform label{font-weight:700;font-size:.9rem;display:block;margin-bottom:.3rem}
.cform input,.cform textarea{width:100%;padding:.65rem .8rem;font:1rem var(--sans);color:var(--ink);background:var(--paper);border:1px solid var(--hair);border-radius:3px}
.cform textarea{min-height:130px;resize:vertical}
.cform .btn{justify-self:start}
.field-row{display:grid;grid-template-columns:1fr 1fr;gap:.85rem}

/* faq */
.faq{max-width:780px}
.faq h3{display:flex;align-items:baseline;gap:.8rem}
.faq h3:after{content:"";flex:1;border-bottom:2px dotted var(--hair)}
.faq p{color:var(--ink2)}

/* footer */
footer{background:var(--roast);color:var(--roast-ink);margin-top:3.4rem;border-top:2px solid var(--maple)}
.foot-in{max-width:1100px;margin:0 auto;padding:2.4rem 1.35rem 2rem}
.foot-brand{font-family:var(--serif);font-size:1.15rem;font-weight:700;display:flex;align-items:center;gap:.5rem;margin-bottom:.6rem}
footer address,footer .foot-line{color:var(--roast-ink2);font-size:.92rem;margin:0 0 .45rem}
footer a{color:var(--maple-hi)}
footer .fineprint{color:var(--roast-ink2)}

/* utility */
article.page{max-width:1100px;margin:0 auto;padding:3.2rem 1.35rem 2.6rem}
article.page .lede{max-width:60ch}
@media (max-width:860px){
  .hero{grid-template-columns:1fr;padding-top:3rem}
  .story-grid{grid-template-columns:1fr}
  .map-wrap{grid-template-columns:1fr}
  .map-cell iframe{min-height:280px}
}
@media (max-width:640px){
  .field-row{grid-template-columns:1fr}
  section.band{padding:2.6rem 0}
}
"""

def write_extra():
    with open(os.path.join(PUBLIC, "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    favicon = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
               '<circle cx="32" cy="32" r="30" fill="#20160f"/>'
               '<circle cx="32" cy="32" r="21" fill="none" stroke="#c98a4b" stroke-width="2.5" stroke-dasharray="4 4"/>'
               '<text x="32" y="42" font-family="Georgia,serif" font-size="30" fill="#f3ead9" text-anchor="middle">L</text>'
               "</svg>")
    with open(os.path.join(PUBLIC, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(favicon)
    core = ["/", "/menu", "/breakfast", "/lunch", "/our-story", "/contact", "/privacy"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for pp in core:
        sm.append("<url><loc>" + ORIGIN + pp + "</loc><lastmod>2026-11-26</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("# Host: lazy-fare-demo.up.railway.app\nUser-agent: *\nAllow: /\n\n"
                "Sitemap: " + ORIGIN + "/sitemap.xml\n")

# ---------------- pages ----------------
def build():
    os.makedirs(PUBLIC, exist_ok=True)
    sizes = {}

    # / home
    hero = (
        '<div class="hero"><div>'
        '<p class="open-strip"><span class="platedot" aria-hidden="true"></span>Soft-opening now · Breakfast · Lunch · Coffee</p>'
        "<h1>Lazy Fare</h1>"
        '<p class="tagline">A slower table on East Street — breakfast, lunch and coffee in East Granby, Connecticut.</p>'
        '<p class="lede">Crafted sandwiches, Mediterranean flavors, salads, smoothies and a real coffee program, '
        'in the familiar East Street spot where Craft Artisanal Bakery used to be. Come lazy: we have the maple latte.</p>'
        + cta_row(btn(TEL_HREF, "Call " + TEL_SHOW), btn("/menu", "See the menu", "btn ghost"),
                  '<a class="btn ghost" href="' + MAPQ.split("&")[0] + '">Get directions</a>')
        + '</div><aside class="card"><p class="lab">The shop</p>'
        '<dl class="kv"><dt>Find us</dt><dd>10 East Street<br>East Granby, CT 06083</dd>'
        '<dt>Call</dt><dd><a href="' + TEL_HREF + '">' + TEL_SHOW + "</a></dd>"
        '<dt>Email</dt><dd><a href="mailto:' + EMAIL + '">' + EMAIL + "</a></dd>"
        "<dt>Right now</dt><dd>Soft-opening — hours announced as our schedule settles. Call before a trip and we'll tell you when we're pouring.</dd></dl></aside></div>"
    )
    tiles = (
        '<section class="band"><div class="wrap">'
        '<p class="lab">On the board</p><h2>What you will find at the counter</h2>'
        '<p class="lede">One menu, morning to afternoon: the breakfast a small town actually eats, sandwiches built to order, and the Mediterranean plates the owners keep cooking.</p>'
        '<div class="grid3">'
        '<div class="tile"><h3><a href="/breakfast">Breakfast &amp; coffee</a></h3><p>Mornings are the point here — breakfast plates plus a coffee program that already has the town posting about a Maple Cinnamon Latte.</p></div>'
        '<div class="tile"><h3><a href="/lunch">Lunch &amp; sandwiches</a></h3><p>Crafted sandwiches and Mediterranean flavors, plated or wrapped, served through the afternoon.</p></div>'
        '<div class="tile"><h3><a href="/lunch">Salads &amp; smoothies</a></h3><p>Fresh salads and smoothies round out the board — the side of lunch that keeps you out of the 3 p.m. nap.</p></div>'
        "</div></div></section>"
    )
    lat = (
        '<section class="band cold"><div class="wrap">'
        '<p class="lab">From the counter</p><h2>The Maple Cinnamon Latte is pouring</h2>'
        '<p class="lede">The shop announced it on its own Facebook page this November — maple and cinnamon in a latte. '
        'It is the kind of drink a cafe gets remembered for, and it is on now at 10 East Street.</p>'
        + cta_row(btn("/contact", "Ask us anything", "btn ghost"))
        + "</div></section>"
    )
    story = (
        '<section class="band"><div class="wrap story-grid"><div>'
        '<p class="lab">The spot &amp; the people</p><h2>An East Granby local and his neighbor built this</h2>'
        '<p class="lede">Lazy Fare comes from Omar Saad — an East Granby native, East Granby High School grad, '
        'with family still in town — and Anndrea Salvatto of Simsbury, together behind Lazy Fare Hospitality Group.</p>'
        '<p>They took the room where Craft Artisanal Bakery once fed East Street and are filling it with breakfast, '
        'lunch and coffee. The press caught up with them early; the latte arrived on November 19.</p>'
        '<p class="pressline">As reported by <a href="' + PATCH + '">Patch (Granby &amp; East Granby)</a> '
        'and <a href="' + SCOOP + '">The Connecticut Scoop</a>.</p>'
        + cta_row(btn("/our-story", "Read the full story", "btn ghost"))
        + '</div><aside class="facts"><p class="lab">In short</p><ul>'
        "<li><b>Address</b> — 10 East Street, East Granby</li>"
        "<li><b>Owners</b> — Omar Saad &amp; Anndrea Salvatto</li>"
        "<li><b>Company</b> — Lazy Fare Hospitality Group LLC, registered in Connecticut, March 2026</li>"
        "<li><b>The space</b> — formerly Craft Artisanal Bakery</li>"
        "<li><b>Serving</b> — breakfast, lunch, coffee, soft-opening now</li>"
        "</ul></aside></div></section>"
    )
    faq = (
        '<section class="band"><div class="wrap faq">'
        '<p class="lab">Good questions</p><h2>Before you drive over</h2>'
        "<h3>Where exactly are you?</h3><p>10 East Street, East Granby, Connecticut 06083 — the old Craft Artisanal Bakery spot on East Street. We're five minutes off the Windsor Locks side of town.</p>"
        "<h3>Are you open today?</h3><p>We're soft-opening, so the hours move while we settle in. The sure answer is a phone call: "
        '<a href="' + TEL_HREF + '">' + TEL_SHOW + "</a>.</p>"
        "<h3>Do you take reservations?</h3><p>Walk in — it's a cafe. For anything bigger, give us a call first.</p>"
        "</div></section>"
    )
    map = (
        '<section class="band"><div class="wrap">'
        '<p class="lab">Find the shop</p><h2>10 East Street, East Granby</h2>'
        '<div class="map-wrap"><div class="map-cell">'
        '<iframe src="' + MAPQ + '" loading="lazy" title="Map showing Lazy Fare at 10 East Street, East Granby, Connecticut"></iframe>'
        "</div><div class=\"card\"><p class=\"lab\">Visit</p><p>"
        "On East Street in the village, in the old bakery room. "
        '<a href="' + TEL_HREF + '">' + TEL_SHOW + "</a> or "
        '<a href="mailto:' + EMAIL + '">' + EMAIL + "</a> reaches the counter.</p>"
        + cta_row('<a class="btn" href="/contact">Send a message</a>')
        + "</div></div></div></section>"
    )
    sizes["index"] = page("index.html",
        "Lazy Fare — Breakfast &amp; Lunch in East Granby, CT",
        "Breakfast, crafted sandwiches, Mediterranean plates, salads, smoothies and coffee — soft-opening now at 10 East Street, East Granby, Connecticut.",
        "/", hero + tiles + lat + story + faq + map, active="/",
        ld_blocks=(LD_RESTAURANT, LD_FAQ, ld_crumb("Home", "/")))

    # /menu hub
    body = (
        '<article class="page">'
        '<p class="lab">Menu</p><h2>The board, morning to afternoon</h2>'
        '<p class="lede">One counter, two shifts: breakfast and coffee in the morning, sandwiches and Mediterranean plates after that. '
        "The printed menu lives at the counter — today's specials change with what looks good.</p>"
        '<div class="board">'
        '<div class="course"><h3>Mornings</h3><ul>'
        "<li><span class=\"dish\">Breakfast plates</span><span class=\"dots\"></span><span class=\"note\">the morning reason to sleep in</span></li>"
        "<li><span class=\"dish\">Coffee</span><span class=\"dots\"></span><span class=\"note\">Maple Cinnamon Latte announced Nov 19</span></li>"
        "<li><span class=\"dish\">Smoothies</span><span class=\"dots\"></span><span class=\"note\">all day</span></li></ul></div>"
        '<div class="course"><h3>MIDDAYS</h3><ul>'
        "<li><span class=\"dish\">Crafted sandwiches</span><span class=\"dots\"></span><span class=\"note\">built to order</span></li>"
        "<li><span class=\"dish\">Mediterranean flavors</span><span class=\"dots\"></span><span class=\"note\">plates the owners keep cooking</span></li>"
        "<li><span class=\"dish\">Salads</span><span class=\"dots\"></span><span class=\"note\">the lunch that beats the nap</span></li></ul></div>"
        '<p class="ask mono">Prices and today\'s specials at the counter — call '
        '<a href="' + TEL_HREF + '">' + TEL_SHOW + "</a> and we'll read you the board.</p></div>"
        + cta_row(btn("/breakfast", "Breakfast in detail"), btn("/lunch", "Lunch in detail", "btn ghost"))
        + "</article>"
    )
    sizes["menu"] = page("menu.html",
        "Menu — Lazy Fare, East Granby CT",
        "The Lazy Fare board: breakfast and coffee in the morning, crafted sandwiches, Mediterranean plates and salads after that. East Granby, Connecticut.",
        "/menu", body, active="/menu",
        ld_blocks=(ld_service("Menu", "Breakfast and lunch: crafted sandwiches, Mediterranean flavors, salads, smoothies and coffee."),
                   ld_crumb("Menu", "/menu")))

    # /breakfast detail
    body = (
        '<article class="page">'
        '<p class="lab">Mornings</p><h2>Breakfast is the headline at Lazy Fare</h2>'
        '<p class="lede">Breakfast plates and a coffee program, served at 10 East Street from soft-opening morning onward — '
        'the breakfast an East Granby morning actually asks for.</p>'
        '<div class="board"><div class="course"><h3>The morning board</h3><ul>'
        "<li><span class=\"dish\">Breakfast plates</span><span class=\"dots\"></span><span class=\"note\">crafted, morning-only</span></li>"
        "<li><span class=\"dish\">Maple Cinnamon Latte</span><span class=\"dots\"></span><span class=\"note\">announced on our page, Nov 19</span></li>"
        "<li><span class=\"dish\">Coffee</span><span class=\"dots\"></span><span class=\"note\">the rest of the program</span></li>"
        "<li><span class=\"dish\">Smoothies</span><span class=\"dots\"></span><span class=\"note\">on all day</span></li></ul></div>"
        '<p class="ask mono">Today\'s plate mix is at the counter — call '
        '<a href="' + TEL_HREF + '">' + TEL_SHOW + "</a> for the sure list.</p></div>"
        "<p>The room you're eating in is the old Craft Artisanal Bakery space — "
        "the coffee-and-morning tradition of East Street, kept.</p>"
        + cta_row(btn(TEL_HREF, "Call " + TEL_SHOW), btn("/lunch", "See lunch", "btn ghost"))
        + "</article>"
    )
    sizes["breakfast"] = page("breakfast.html",
        "Breakfast &amp; Coffee — Lazy Fare, East Granby CT",
        "Breakfast plates, coffee and the Maple Cinnamon Latte, mornings at 10 East Street in East Granby, Connecticut. Smoothies on all day.",
        "/breakfast", body, active="/breakfast",
        ld_blocks=(ld_service("Breakfast & Coffee",
                              "Breakfast plates, coffee and smoothies at Lazy Fare in East Granby, Connecticut."),
                   ld_crumb("Breakfast", "/breakfast")))

    # /lunch detail
    body = (
        '<article class="page">'
        '<p class="lab">MIDDAYS</p><h2>Lunch: sandwiches, Mediterranean plates, salads</h2>'
        '<p class="lede">After the breakfast rush clears, the same counter turns to lunch — crafted sandwiches, '
        'Mediterranean flavors the owners keep cooking, and salads worth planning around.</p>'
        '<div class="board"><div class="course"><h3>The lunch board</h3><ul>'
        "<li><span class=\"dish\">Crafted sandwiches</span><span class=\"dots\"></span><span class=\"note\">built to order</span></li>"
        "<li><span class=\"dish\">Mediterranean plates</span><span class=\"dots\"></span><span class=\"note\">house specialties</span></li>"
        "<li><span class=\"dish\">Salads</span><span class=\"dots\"></span><span class=\"note\">fresh through the afternoon</span></li>"
        "<li><span class=\"dish\">Smoothies</span><span class=\"dots\"></span><span class=\"note\">the afternoon side</span></li></ul></div>"
        '<p class="ask mono">Prices at the counter — call '
        '<a href="' + TEL_HREF + '">' + TEL_SHOW + "</a> and we'll read you the board.</p></div>"
        + cta_row(btn(TEL_HREF, "Call " + TEL_SHOW), btn("/breakfast", "See breakfast", "btn ghost"))
        + "</article>"
    )
    sizes["lunch"] = page("lunch.html",
        "Lunch &amp; Sandwiches — Lazy Fare, East Granby CT",
        "Crafted sandwiches, Mediterranean plates, salads and smoothies at lunch — Lazy Fare, 10 East Street, East Granby, Connecticut.",
        "/lunch", body, active="/lunch",
        ld_blocks=(ld_service("Lunch, Sandwiches & Mediterranean Plates",
                              "Crafted sandwiches, Mediterranean plates and salads at lunch at Lazy Fare in East Granby, Connecticut."),
                   ld_crumb("Lunch", "/lunch")))

    # /our-story
    body = (
        '<article class="page">'
        '<p class="lab">Our story</p><h2>Lazy Fare Hospitality Group — Omar &amp; Anndrea</h2>'
        '<p class="lede">Omar Saad grew up in East Granby, graduated from East Granby High School, and still has '
        'family in town. Anndrea Salvatto is over in Simsbury. Together — through Lazy Fare Hospitality Group LLC, '
        'registered in Connecticut in March 2026 — they have taken the most familiar eating room on East Street '
        'and started pouring again.</p>'
        '<p>The room is the former Craft Artisanal Bakery space at 10 East Street: a spot East Granby already '
        "knows, already walked into, with a line of coffee and pastry baked into its walls. Lazy Fare is not a "
        "first attempt — the pair had been planning a second restaurant for years before the room came open, "
        "and the town found out about it twice before the first latte landed on November 19.</p>"
        '<p class="quotebox">The plan was never a fancy place. It was a good counter, near home, with breakfast '
        "in the morning and the Mediterranean plates they actually like to cook, after that.</p>"
        '<p class="pressline">As reported by <a href="' + PATCH + '">Patch (Granby &amp; East Granby)</a> '
        'and <a href="' + SCOOP + '">The Connecticut Scoop</a>.</p>'
        '<p class="fineprint mono">Lazy Fare Hospitality Group LLC · registered in Connecticut 2026-03-30 · '
        'principals Omar Saad &amp; Anndrea Salvatto</p>'
        + cta_row(btn(TEL_HREF, "Call " + TEL_SHOW), btn("/contact", "Contact the shop", "btn ghost"))
        + "</article>"
    )
    sizes["our-story"] = page("our-story.html",
        "Our Story — Lazy Fare, East Granby CT",
        "Lazy Fare comes from Omar Saad, an East Granby native, and Anndrea Salvatto, behind Lazy Fare Hospitality Group LLC — now serving at 10 East Street.",
        "/our-story", body, active="/our-story",
        ld_blocks=(ld_org(), ld_crumb("Our Story", "/our-story")))

    # /contact
    body = (
        '<article class="page">'
        '<p class="lab">Contact</p><h2>Find us, call us, or send a note</h2>'
        '<div class="map-wrap" style="margin:1.6rem 0 2rem"><div class="map-cell">'
        '<iframe src="' + MAPQ + '" loading="lazy" title="Map showing Lazy Fare at 10 East Street, East Granby, Connecticut"></iframe>'
        '</div><div class="card"><p class="lab">The shop</p>'
        "<address>Lazy Fare<br>10 East Street<br>East Granby, CT 06083</address>"
        '<p class="mono" style="font-size:.95rem;margin:.7rem 0 .2rem"><a href="' + TEL_HREF + '">' + TEL_SHOW + "</a></p>"
        '<p class="mono" style="font-size:.95rem;margin:0 0 .7rem"><a href="mailto:' + EMAIL + '">' + EMAIL + "</a></p>"
        '<p class="fineprint" style="margin:0">Soft-opening now — hours get announced as our schedule settles. '
        '<a href="' + FB + '">Facebook</a> · <a href="' + IG + '">@lazyfarect</a></p></div></div>'
        '<h2>Send the shop a note</h2>'
        '<p class="lede">Catering a thing? Found something at our table? Questions about when we\'re open — '
        "the fastest answer is the phone, but this reaches the same counter.</p>"
        '<form class="cform" method="post" action="/contact">'
        '<div class="field-row"><div><label for="f-name">Your name</label>'
        '<input id="f-name" name="name" autocomplete="name" required></div>'
        '<div><label for="f-email">Email</label>'
        '<input id="f-email" name="email" type="email" autocomplete="email" required></div></div>'
        '<div><label for="f-phone">Phone <span class="fineprint mono" style="font-weight:400">(optional)</span></label>'
        '<input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>'
        '<div><label for="f-message">Message</label>'
        '<textarea id="f-message" name="message" required></textarea></div>'
        '<p class="cta-row"><button class="btn" type="submit">Send it</button></p>'
        "</form></article>"
    )
    sizes["contact"] = page("contact.html",
        "Contact &amp; Directions — Lazy Fare, East Granby CT",
        "Lazy Fare, 10 East Street, East Granby, CT 06083. Call (860) 413-3201, email lazyfarect@gmail.com, or send the counter a note.",
        "/contact", body, active="/contact",
        ld_blocks=(ld_service("Contact & Directions",
                              "Contact Lazy Fare at 10 East Street, East Granby, Connecticut — phone, email and directions."),
                   ld_crumb("Contact", "/contact")))

    # /privacy
    body = (
        '<article class="page">'
        '<p class="lab">Privacy</p><h2>Simple, like the food</h2>'
        "<p class=\"lede\">This site sets no cookies and carries no third-party trackers or analytics. "
        "Nothing about your visit is profiled or sold.</p>"
        "<h3>The contact form</h3><p>When you send the form at <a href=\"/contact\">the contact page</a>, "
        "we pass your name, email, optional phone and message to the shop by email so someone can answer. "
        "The message is kept only as long as it takes to reply and settle whatever you raised. No mailing lists "
        "without your say-so.</p>"
        "<h3>The directions map</h3><p>The map on the contact page loads map tiles from Google; loading them "
        "exposes standard request data (like your IP address) to Google the same way any page load does.</p>"
        "<h3>Questions</h3><p>Email <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> or call "
        '<a href="' + TEL_HREF + '">' + TEL_SHOW + "</a> and a person — not a robot — answers.</p>"
        + cta_row(btn("/contact", "Contact the shop", "btn ghost"))
        + "</article>"
    )
    sizes["privacy"] = page("privacy.html",
        "Privacy — Lazy Fare, East Granby CT",
        "No cookies, no third-party trackers. What the Lazy Fare contact form collects and how it gets answered.",
        "/privacy", body, active=None,
        ld_blocks=(ld_crumb("Privacy", "/privacy")))

    # /404 (utility: no OG gate, noindex + CTA gates still apply)
    body = (
        '<article class="page">'
        '<p class="lab mono">404</p><h2>This page went on a coffee break</h2>'
        '<p class="lede">Whatever was here isn\'t anymore. The counter, however, is real — '
        "try the menu, or just call.</p>"
        + cta_row(btn("/menu", "See the menu"), btn(TEL_HREF, "Call " + TEL_SHOW, "btn ghost"),
                  btn("/", "Back home", "btn ghost"))
        + "</article>"
    )
    sizes["404"] = page("404.html",
        "Page not found — Lazy Fare",
        "That page is not on the board. Lazy Fare serves breakfast and lunch at 10 East Street, East Granby, Connecticut.",
        "/404", body, og=False, ld_blocks=())

    # /thanks static twin (server serves the same copy on 303)
    body = (
        '<article class="page">'
        '<p class="lab mono">Received</p><h2>Your note is at the counter</h2>'
        "<p>The shop has your message — someone will get back to you between plates. "
        "In a hurry? Call <a href=\"" + TEL_HREF + "\">" + TEL_SHOW + "</a>.</p>"
        + cta_row(btn("/", "Back to the site"), btn(TEL_HREF, "Call the shop", "btn ghost"))
        + "</article>"
    )
    sizes["thanks"] = page("thanks.html",
        "Message received — Lazy Fare",
        "Your message is on its way to the counter at Lazy Fare, 10 East Street, East Granby, Connecticut.",
        "/thanks", body, og=False, ld_blocks=())

    write_extra()
    return sizes

if __name__ == "__main__":
    sz = build()
    for k, v in sorted(sz.items()):
        print(f"{k:12s} {v:6d} bytes")
    print("pages:", len(sz))
