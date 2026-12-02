# Web-scraping

> **Moved (2 Dec 2026): this repo is a pointer.** There is one scraper engine. The generic part (polite fetcher, robots.txt, crawl delay, disk cache with ETag, selector extractor, redacting CSV writer, terms-record check) is the library component `integrations/polite-web-fetcher` 1.1.0 in the Re-usable-Component library (it started here). The listing screen and its web demo are in the `bizscout` repo. The code below still works and its tests still pass, but new work goes to the library and bizscout. Archiving this repo is the owner's decision.
This is a web scraping  repo


## Use
```
pip install -e ".[dev]"
python -m pytest
```
```python
from polite_scraper import PoliteFetcher
f = PoliteFetcher("my-bot/1.0 (contact: you@example.org)", delay=2)
html = f.get("https://example.org/")   # raises RobotsDisallowed if robots.txt says no
```
Respect each site's terms. Never scrape personal data. See `docs/plan/DELIVERY-PLAN.md`.
