# Web-scraping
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
