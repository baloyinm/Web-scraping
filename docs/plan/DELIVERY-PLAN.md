# Delivery plan: Web-scraping

Updated 2026-11-26. This repo is PUBLIC: no secrets, no personal data, no account details in git.

## What it is for
A web scraping repo. It now holds a polite fetcher that obeys robots.txt and site terms and redacts personal data. Nothing is scraped by default.

## Done on 2026-11-26
| Item | Acceptance check | Status |
| --- | --- | --- |
| `PoliteFetcher`: robots.txt (RFC 9309 rules for 4xx and 5xx), Crawl-delay, rate limit, identified user agent, size cap, http(s) only | pytest against a local test server: 6 checks | Verified |
| HTML parsing: links and title (`extract_links`, `extract_title`) | pytest | Verified |
| Personal data redaction (`redact`): emails, phones, SA ID numbers | pytest (best effort, patterns only) | Verified |
| CI: pytest, pip-audit, gitleaks | Actions run green (46559345756 on 2026-12-01) | Verified |

## Unfinished (each with its acceptance check)
1. Pick the first real target. Before any run, record the site's terms and robots.txt result in `docs/targets/<site>.md`. Check: the file exists and says allowed. Waiting on Ntsakisi to name the site.
2. On-disk cache with ETag/If-Modified-Since so pages are not refetched. Check: a second run makes zero requests.
3. Per-site extractors (CSS-like selectors) with fixture HTML tests. Check: fixture passes.
4. Output store (CSV/SQLite) that runs `redact` on free text. Check: no email or phone pattern in output.

## Checked 2026-12-01
- 8 tests pass; CI green. No code change needed.
- Overlap and which engine to keep: this is the only generic fetch engine (robots.txt, Crawl-delay, rate limit, size cap, redaction). `bizscout` does not fetch (browser capture by hand, because its site blocks scripts); the tender scanner in the procurement repo reads the National Treasury eTenders API and its own municipal pages. Recommendation: keep `polite_scraper` as the one fetcher for any plain HTML source, and let the tender scanner's municipal-page fetching use it instead of its own (the tender owner decides; TO CONFIRM, tender code not touched here). Not yet in the shared library: add a line to `LIBRARY-TODO.md` when a second project adopts it.


## Closed 2026-12-02 (demo wave)
Decision: one scraper engine. The unfinished items above were built in the library component instead: 2 (disk cache with ETag and a max age; second run makes zero requests), 3 (selector extractor, tested on a fixture page), 4 (CSV writer that redacts text columns) and 1 (the per-site record check `check_target_record`; records live in bizscout `docs/targets/`). Four sites had their robots.txt read once on 2 Dec; terms are still to-confirm, so live scraping is NOT VERIFIED. This repo stays as a pointer; archiving it is the owner's call.
