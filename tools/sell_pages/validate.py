#!/usr/bin/env python3
"""Validate the site with a real parser: links, assets, meta, JSON-LD, sitemap."""
import glob, json, os, re, sys, itertools
from bs4 import BeautifulSoup
PUB = os.path.join(os.path.dirname(__file__), "..", "..", "public")
PUB = os.path.abspath(PUB)
BASE = "https://www.pronetgear.com"
errs = []
files = sorted(glob.glob(PUB + "/*.html") + glob.glob(PUB + "/products/*.html"))
def exists(path):
    path = path.split("#")[0].split("?")[0]
    if path in ("", "/"): return True
    p = PUB + path
    return os.path.isfile(p) or os.path.isfile(p + ".html")
slugs = {}
for fp in files:
    rel = os.path.relpath(fp, PUB)
    soup = BeautifulSoup(open(fp, encoding="utf-8").read(), "lxml")
    for a in soup.find_all("a", href=True):
        h = a["href"]
        if h.startswith("/") and not exists(h): errs.append((rel, "broken link", h))
    for t in soup.find_all(["img", "source", "link", "script"]):
        for attr in ("src", "href", "srcset"):
            v = t.get(attr)
            if v and v.startswith("/") and not exists(v.split()[0]): errs.append((rel, "broken asset", v))
    for sc in soup.find_all("script", type="application/ld+json"):
        try: json.loads(sc.string)
        except Exception as e: errs.append((rel, "bad jsonld", str(e)))
    c = soup.find("link", rel="canonical")
    if rel.startswith("sell-"):
        slug = rel[:-5]
        t = soup.title.string; d = soup.find("meta", attrs={"name": "description"})["content"]
        if len(t) > 60: errs.append((rel, "title>60", len(t)))
        if len(d) > 160: errs.append((rel, "desc>160", len(d)))
        if c["href"] != f"{BASE}/{slug}": errs.append((rel, "canonical", c["href"]))
        if len(soup.find_all("h1")) != 1: errs.append((rel, "h1 count", len(soup.find_all("h1"))))
        ids = [x["id"] for x in soup.find_all(id=True)]
        if len(ids) != len(set(ids)): errs.append((rel, "dup ids", ""))
        # FAQ JSON-LD == visible FAQ
        faq = [json.loads(s.string) for s in soup.find_all("script", type="application/ld+json") if '"FAQPage"' in s.string][0]
        vis = [(d.summary.get_text(strip=True)[:len(d.summary.get_text(strip=True))], ) for d in soup.select(".faq details")]
        qs = [q["name"] for q in faq["mainEntity"]]
        vq = [d.find("summary").find(string=True, recursive=False).strip() for d in soup.select(".faq details")]
        if qs != vq: errs.append((rel, "faq mismatch", ""))
        slugs[slug] = (t, d, soup.h1.get_text(), soup.find("article").get_text(" "))
# titles/descs/h1 unique
for i, k in enumerate(("title", "desc", "h1"), 0):
    vals = [v[i] for v in slugs.values()]
    if len(vals) != len(set(vals)): errs.append(("sell pages", "duplicate " + k, ""))
# sitemap vs disk
sm = open(PUB + "/sitemap.xml").read()
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
disk = {BASE + "/"} | {BASE + "/" + os.path.relpath(f, PUB)[:-5] for f in files if os.path.relpath(f, PUB) != "index.html" and os.path.relpath(f, PUB) != "404.html"}
if set(locs) != disk: errs.append(("sitemap", "mismatch", sorted(set(locs) ^ disk)[:8]))
if len(locs) != len(set(locs)): errs.append(("sitemap", "dupes", ""))
# near-duplicate check (word 5-gram shingles jaccard)
def sh(t):
    w = re.findall(r"[a-z0-9+]+", t.lower()); return {" ".join(w[i:i+5]) for i in range(len(w)-4)}
S = {k: sh(v[3]) for k, v in slugs.items()}
worst = []
for a, b in itertools.combinations(S, 2):
    j = len(S[a] & S[b]) / len(S[a] | S[b]); worst.append((j, a, b))
worst.sort(reverse=True)
print("pages:", len(files), "sell pages:", len(slugs), "sitemap urls:", len(locs))
print("top similarity:", [(round(j, 2), a[10:], b[10:]) for j, a, b in worst[:4]])
for j, a, b in worst:
    if j > 0.35: errs.append(("similarity", a + " ~ " + b, round(j, 2)))
print("ERRORS:", len(errs))
for e in errs[:40]: print(e)
sys.exit(1 if errs else 0)
