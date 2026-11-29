#!/usr/bin/env python3
"""Build the "sell to us" pages for ProNetGear.com and wire them into the site.

Run from the repo root:  python3 tools/sell_pages/build.py
Idempotent: safe to re-run. Needs: beautifulsoup4, minify-html.
Reads page data from content.py, writes into public/.
"""
import glob, html, json, os, re, sys
from urllib.parse import quote
import minify_html
from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(__file__))
import content as C

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PUB = os.path.join(ROOT, "public")
BASE = "https://www.pronetgear.com"
CSS_OLD = "<link href=/assets/css/global.css rel=stylesheet>"
CSS_NEW = '<link href="/assets/css/global.css?v=20261129" rel=stylesheet>'
CSS_MID = "<link href=/assets/css/global.css?v=20261129 rel=stylesheet>"  # unquoted form (invalid-ish, normalised)
HUB = "sell-used-networking-equipment"
WA = "https://wa.me/919818406080?text="


def rd(p):
    with open(os.path.join(PUB, p), encoding="utf-8") as f:
        return f.read()


def wr(p, s):
    with open(os.path.join(PUB, p), "w", encoding="utf-8") as f:
        f.write(s)


def mini(s):
    out = minify_html.minify(s, keep_closing_tags=True)
    assert out and out.startswith("<!doctype html>"), "minify failed"
    return out


def wa_btn(text, label="WhatsApp Us"):
    return ('<a class="btn btn-wa" href="%s%s" rel=noopener><svg aria-hidden=true focusable=false>'
            '<use href=/assets/img/icons.svg#wa /></svg>%s</a>') % (WA, quote(text, safe=""), label)


CALL = ('<a class="btn btn-ghost-dark" href=tel:+919818406080><svg aria-hidden=true focusable=false>'
        '<use href=/assets/img/icons.svg#phone /></svg>Call</a>')
MAIL = ('<a class="btn btn-ghost-dark" href=mailto:goyalamit5@gmail.com><svg aria-hidden=true focusable=false>'
        '<use href=/assets/img/icons.svg#mail /></svg>Email</a>')

NEW_CSS = """
/* sell-to-us pages */
.page-hero .btn-row{margin-top:22px}
.two-col>*{min-width:0}
.table-wrap{overflow-x:auto;margin:18px 0;max-width:100%}
table.spec.models{min-width:560px}
table.spec.models th,table.spec.models td{padding:11px 16px 11px 0}
table.spec.models tbody th{width:22%}
table.spec.models thead th{width:auto;color:var(--ink);border-bottom:2px solid var(--line);font-size:.8rem;text-transform:uppercase;letter-spacing:.04em}
.sell-links p{margin:0 0 12px}
.legal-note{font-size:.85rem;margin-top:22px}
.crumbs [aria-current]{display:inline-block;padding:12px 0}
.site-nav>a,.nav-drop{white-space:nowrap}
@media (min-width:941px) and (max-width:1180px){.site-nav>a,.nav-drop{padding:0 9px;font-size:.9rem}.site-nav>a.btn-accent{padding:0 14px}.site-nav .btn{margin-left:4px}}
.hub-tiles .grid+h3{margin-top:30px}
""".strip()

# ------------------------------------------------------------------ sitewide patch
NAV_ANCHOR = "<a href=/used-wifi-access-points-buying-guide>Buying guide</a>"
NAV_NEW = NAV_ANCHOR + "<a href=/%s>Sell to us</a>" % HUB
FOOT_ANCHOR = "<a href=/bulk-lots>Bulk lots</a>"
FOOT_NEW = FOOT_ANCHOR + "<a href=/%s>Sell to us</a>" % HUB


def sitewide():
    n = 0
    for fp in sorted(glob.glob(os.path.join(PUB, "*.html")) + glob.glob(os.path.join(PUB, "products", "*.html"))):
        if os.path.basename(fp).startswith("sell-used-"):
            continue  # generated below from the patched about.html
        s = open(fp, encoding="utf-8").read()
        o = s
        if "<a href=/%s>Sell to us</a>" % HUB not in s:
            assert s.count(NAV_ANCHOR) == 1 and s.count(FOOT_ANCHOR) == 1, fp
            s = s.replace(NAV_ANCHOR, NAV_NEW).replace(FOOT_ANCHOR, FOOT_NEW)
        s = s.replace(CSS_OLD, CSS_NEW).replace(CSS_MID, CSS_NEW)
        assert CSS_NEW in s, fp
        if s != o:
            open(fp, "w", encoding="utf-8").write(s)
            n += 1
    css_p = os.path.join(PUB, "assets/css/global.css")
    css = open(css_p, encoding="utf-8").read()
    css = css.split("/* sell-to-us pages */")[0].rstrip("\n")  # re-append so edits to NEW_CSS apply
    open(css_p, "w", encoding="utf-8").write(css + "\n" + NEW_CSS + "\n")
    print("sitewide patched files:", n)


# ------------------------------------------------------------------ page generation
def jld(obj):
    return '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def body_html(pg):
    slug = pg["slug"]
    hub = pg.get("hub", False)
    wa_text = pg["wa"]
    out = []
    crumbs = '<li><a href=/>Home</a></li>'
    if hub:
        crumbs += '<li><span aria-current=page>%s</span></li>' % html.escape(pg["label"])
    else:
        crumbs += '<li><a href=/%s>Sell to us</a></li><li><span aria-current=page>%s</span></li>' % (HUB, html.escape(pg["label"]))
    out.append('<section class=page-hero><div class=wrap><nav aria-label=Breadcrumb class=crumbs><ol>%s</ol></nav>'
               '<h1>%s</h1><p class=lead>%s</p><div class=btn-row>%s%s</div></div></section>'
               % (crumbs, html.escape(pg["h1"]), html.escape(pg["lead"]), wa_btn(wa_text), CALL))

    art = []
    tl = []
    hub_tiles = ""
    top = ""
    if not hub:
        for p in pg["intro"]:
            art.append("<p>%s</p>" % p)
    if hub:
        top = '<section class=section><div class=wrap><div class=prose>%s%s</div></div></section>' % (
            "".join("<p>%s</p>" % p for p in pg["intro"]),
            "".join("<h2>%s</h2>%s" % (h, body) for h, body in pg["sections"]))
        for gname, tiles in pg["hub_groups"]:
            tl.append("<h3>%s</h3><div class=\"grid g-3\">" % html.escape(gname))
            for icon, s2, t, d in tiles:
                tl.append('<a class=tile href=/%s><svg aria-hidden=true focusable=false><use href=/assets/img/icons.svg#%s /></svg><b>%s</b><span>%s</span></a>'
                           % (s2, icon, html.escape(t), html.escape(d)))
            tl.append("</div>")
        hub_tiles = '<section class="section alt hub-tiles"><div class=wrap>%s</div></section>' % "".join(tl)
    else:
        art.append("<h2 id=models>What we buy</h2><p>These are examples of the models we look for. The list is not complete: if your model is not here, send it anyway.</p>")
        rows = "".join("<tr><th scope=row>%s<td>%s<td>%s</tr>" % (html.escape(a), html.escape(b), html.escape(c)) for a, b, c in pg["models"])
        art.append('<div class=table-wrap><table class="spec models"><thead><tr><th scope=col>Brand or series<th scope=col>Examples<th scope=col>Notes</thead><tbody>%s</tbody></table></div>' % rows)
        for h, body in pg["sections"]:
            art.append("<h2>%s</h2>%s" % (h, body))
    art.append("<h2 id=offer>What affects our offer</h2><ul class=ticks>%s</ul>" % "".join("<li>%s</li>" % html.escape(x) for x in pg["factors"]))
    art.append("<h2 id=send>What to send us</h2><ul class=ticks>%s</ul>" % "".join("<li>%s</li>" % html.escape(x) for x in pg["send"]))
    art.append("<p class=note>%s</p>" % C.SOURCING)
    aside = ('<aside class=side-cta><h3>Ready to sell?</h3><p>Send us the model, quantity and photos. We reply with whether we can buy and a proposed price.</p>'
             '<div class=btn-row>%s%s%s</div></aside>' % (wa_btn(wa_text), CALL, MAIL))
    if hub:
        out.append(top + hub_tiles)
    out.append('<section class=section><div class="wrap two-col"><article class=prose>%s</article>%s</div></section>' % ("".join(art), aside))

    steps = "".join("<div class=step><h3>%s</h3><p>%s</p></div>" % (html.escape(a), html.escape(b)) for a, b in C.STEPS)
    out.append('<section class="section alt"><div class=wrap><div class=section-head><div><h2>How selling to us works</h2>'
               '<p>No listing fees and no auction. You talk directly to the team that buys.</p></div></div><div class=steps>%s</div></div></section>' % steps)

    faq = "".join("<details><summary>%s<p>%s</p></details>" % (html.escape(q), html.escape(a)) for q, a in pg["faq"])
    out.append('<section class=section><div class=wrap><div class=section-head><div><h2 id=faq>Frequently asked questions</h2></div></div><div class=faq>%s</div></div></section>' % faq)

    rel = "".join("<p>%s</p>" % r[0] for r in pg["related"])
    out.append('<section class="section alt"><div class="wrap sell-links"><div class=section-head><div><h2>Related pages</h2></div></div>%s</div></section>' % rel)

    out.append('<section class=section><div class=wrap><div class=cta-band><div><h2>Have %s to sell?</h2>'
               '<p>Message us the model and quantity. We are based in Delhi NCR.</p></div><div class=btn-row>%s%s</div></div>'
               '<p class="muted legal-note">%s</p></div></section>'
               % (html.escape(pg["label"].lower() if not hub else "equipment"), wa_btn(wa_text), CALL, html.escape(C.DISCLAIMER)))
    return "".join(out)


def build_page(pg, tmpl):
    soup = BeautifulSoup(tmpl, "html.parser")
    url = "%s/%s" % (BASE, pg["slug"])
    soup.title.string = pg["title"]
    def setmeta(attr, key, val):
        t = soup.find("meta", attrs={attr: key})
        assert t is not None, key
        t["content"] = val
    setmeta("name", "description", pg["desc"])
    setmeta("name", "keywords", pg["kw"])
    setmeta("property", "og:title", pg["title"])
    setmeta("property", "og:description", pg["desc"])
    setmeta("property", "og:url", url)
    for k in ("twitter:title", "twitter:description"):
        t = soup.find("meta", attrs={"name": k})
        if t is not None:
            t["content"] = pg["title"] if k.endswith("title") else pg["desc"]
    soup.find("link", rel="canonical")["href"] = url
    for sc in soup.find_all("script", type="application/ld+json"):
        sc.decompose()
    ld = []
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}]
    if pg.get("hub"):
        items.append({"@type": "ListItem", "position": 2, "name": pg["label"], "item": url})
    else:
        items.append({"@type": "ListItem", "position": 2, "name": "Sell to us", "item": "%s/%s" % (BASE, HUB)})
        items.append({"@type": "ListItem", "position": 3, "name": pg["label"], "item": url})
    ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    ld.append({"@context": "https://schema.org", "@type": "WebPage", "name": pg["title"].replace(" | ProNetGear", ""),
               "url": url, "description": pg["desc"], "inLanguage": "en-IN",
               "publisher": {"@id": BASE + "/#org", "@type": "Organization", "name": "ProNetGear"}})
    ld.append({"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pg["faq"]]})
    for o in ld:
        soup.head.append(BeautifulSoup(jld(o), "html.parser"))
    main = soup.find("main")
    main.clear()
    main.append(BeautifulSoup(body_html(pg), "html.parser"))
    return mini(str(soup))


# ------------------------------------------------------------------ wiring into existing pages
def sell_panel(h, p, link_text, extra=""):
    return ('<section class="section alt" id=sell-cta><div class=wrap><div class=prose><h2>%s</h2><p>%s</p></div></div></section>' % (h, p))


def patch_once(fp, marker, new_html):
    s = rd(fp)
    if marker in s:
        return False
    assert s.count("</main>") == 1, fp
    wr(fp, s.replace("</main>", new_html + "</main>"))
    return True


def wire():
    # home: CTA band
    home = ('<section class=section id=sell-cta><div class=wrap><div class=cta-band><div><h2>Have surplus networking equipment to sell?</h2>'
            '<p>We buy working Wi-Fi access points, controllers, switches, firewalls and routers. Based in Delhi NCR.</p></div>'
            '<div class=btn-row><a class="btn btn-wa" href=/%s>See what we buy</a></div></div></div></section>' % HUB)
    patch_once("index.html", "id=sell-cta", home)
    panels = {
        "wifi-access-points.html": ("Selling instead of buying?",
            'If you have surplus access points, we also buy them. See our pages on <a href=/sell-used-ruckus-access-points>Ruckus access points</a>, <a href=/sell-used-wifi-access-points>other-brand access points</a> and <a href=/sell-used-wlan-controllers>WLAN controllers</a>.'),
        "network-switches.html": ("Selling instead of buying?",
            'We buy surplus managed switches too. Read about selling <a href=/sell-used-poe-switches>gigabit PoE switches</a>, <a href=/sell-used-10g-switches>10G switches</a> and <a href=/sell-used-40g-switches>40G switches</a>.'),
        "routers-and-firewalls.html": ("Selling instead of buying?",
            'If you are clearing out your own routers or firewalls, see how to <a href=/sell-used-routers>sell used routers</a> and <a href=/sell-used-firewalls>sell used firewalls</a> to us.'),
        "sfp-and-fibre-optics.html": ("Selling instead of buying?",
            'Optics often go with the switches they were fitted to. If you are selling a 10G or 40G switch, see our pages on <a href=/sell-used-10g-switches>10G switches</a> and <a href=/sell-used-40g-switches>40G switches</a>.'),
        "poe-and-network-adapters.html": ("Selling instead of buying?",
            'Selling a PoE switch rather than an injector? Read about <a href=/sell-used-poe-switches>selling gigabit PoE switches</a> to us.'),
        "contact.html": ("Selling to us?",
            'If you want to sell surplus networking equipment rather than buy, start at our <a href=/%s>sell to us page</a>, which lists what we buy and what to send.' % HUB),
    }
    for fp, (h, p) in panels.items():
        patch_once(fp, "id=sell-cta", sell_panel(h, p, ""))
    # inventory-wide: nothing more


def sitemap(pages):
    p = "sitemap.xml"
    s = rd(p)
    add = ""
    for pg in pages:
        loc = "%s/%s" % (BASE, pg["slug"])
        if "<loc>%s</loc>" % loc not in s:
            add += "<url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (loc, C.DATE)
    if add:
        s = s.replace("</urlset>", add + "</urlset>")
    # bump lastmod only for pages whose own content changed
    for path in ("/", "/wifi-access-points", "/network-switches", "/routers-and-firewalls", "/sfp-and-fibre-optics", "/poe-and-network-adapters", "/contact"):
        s = re.sub(r"(<loc>%s%s</loc><lastmod>)[^<]*(</lastmod>)" % (re.escape(BASE), re.escape(path)), r"\g<1>%s\g<2>" % C.DATE, s)
    wr(p, s)


def main():
    sitewide()
    wire()
    tmpl = rd("about.html")
    for pg in C.PAGES:
        wr(pg["slug"] + ".html", build_page(pg, tmpl))
    sitemap(C.PAGES)
    print("built", len(C.PAGES), "pages")


if __name__ == "__main__":
    main()
