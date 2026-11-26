"""A polite fetcher: obeys robots.txt, rate-limits, identifies itself, redacts personal data."""
from .fetcher import PoliteFetcher, RobotsDisallowed, FetchError
from .parse import extract_links, extract_title
from .pii import redact

__all__ = ["PoliteFetcher", "RobotsDisallowed", "FetchError", "extract_links", "extract_title", "redact"]
