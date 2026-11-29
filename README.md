# ProNetGear site

Static site served by Cloudflare. Files in `public/` are deployed as-is (staging build, noindex).

## Sell-to-us pages

`tools/sell_pages/` (not deployed) generates the "Sell to us" hub and 11 category pages:

- `content.py`: page data (models, FAQs, links)
- `build.py`: patches nav/footer/CSS version sitewide, builds the pages from `public/about.html`, adds cross-links and sitemap entries. Idempotent. Needs `beautifulsoup4` and `minify-html`.
- `validate.py`: parser-based checks (links, assets, JSON-LD, titles, sitemap, near-duplicate similarity).

Run from the repo root: `python3 tools/sell_pages/build.py && python3 tools/sell_pages/validate.py`
