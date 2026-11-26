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
| CI: pytest, pip-audit, gitleaks | workflow present | NOT VERIFIED until the Actions result is read |

## Unfinished (each with its acceptance check)
1. Pick the first real target. Before any run, record the site's terms and robots.txt result in `docs/targets/<site>.md`. Check: the file exists and says allowed. Waiting on Ntsakisi to name the site.
2. On-disk cache with ETag/If-Modified-Since so pages are not refetched. Check: a second run makes zero requests.
3. Per-site extractors (CSS-like selectors) with fixture HTML tests. Check: fixture passes.
4. Output store (CSV/SQLite) that runs `redact` on free text. Check: no email or phone pattern in output.
