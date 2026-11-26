import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser


class RobotsDisallowed(Exception):
    """robots.txt does not allow this URL for our user agent."""


class FetchError(Exception):
    pass


class PoliteFetcher:
    """Fetch pages one at a time. Checks robots.txt first and waits `delay` seconds between requests
    to the same host (or the site's Crawl-delay if larger). Identify yourself in `user_agent`.
    """

    def __init__(self, user_agent, delay=2.0, timeout=15, max_bytes=2_000_000, clock=time.monotonic, sleep=time.sleep):
        if not user_agent or "python-urllib" in user_agent.lower():
            raise ValueError("set a descriptive user_agent that says who you are")
        self.ua, self.delay, self.timeout, self.max_bytes = user_agent, delay, timeout, max_bytes
        self._clock, self._sleep = clock, sleep
        self._robots, self._last = {}, {}
        self.requests_made = 0

    def _origin(self, url):
        s = urlsplit(url)
        if s.scheme not in ("http", "https") or not s.netloc:
            raise FetchError(f"unsupported URL {url!r}")
        return f"{s.scheme}://{s.netloc}"

    def _open(self, url):
        req = urllib.request.Request(url, headers={"User-Agent": self.ua})
        return urllib.request.urlopen(req, timeout=self.timeout)

    def _load_robots(self, origin):
        rp = RobotFileParser()
        try:
            with self._open(origin + "/robots.txt") as r:
                rp.parse(r.read(self.max_bytes).decode("utf-8", "replace").splitlines())
        except urllib.error.HTTPError as e:
            # RFC 9309: 4xx means no rules (allow), 5xx means unavailable (disallow).
            if 400 <= e.code < 500:
                rp.parse([])
            else:
                rp.parse(["User-agent: *", "Disallow: /"])
        except (urllib.error.URLError, OSError):
            rp.parse(["User-agent: *", "Disallow: /"])
        self._robots[origin] = rp
        return rp

    def allowed(self, url):
        origin = self._origin(url)
        rp = self._robots.get(origin) or self._load_robots(origin)
        return rp.can_fetch(self.ua, url)

    def get(self, url):
        origin = self._origin(url)
        if not self.allowed(url):
            raise RobotsDisallowed(url)
        wait = max(self.delay, float(self._robots[origin].crawl_delay(self.ua) or 0))
        last = self._last.get(origin)
        if last is not None:
            remaining = wait - (self._clock() - last)
            if remaining > 0:
                self._sleep(remaining)
        try:
            with self._open(url) as r:
                body = r.read(self.max_bytes + 1)
        except (urllib.error.URLError, OSError) as e:
            raise FetchError(str(e)) from e
        finally:
            self._last[origin] = self._clock()
            self.requests_made += 1
        if len(body) > self.max_bytes:
            raise FetchError("response larger than max_bytes")
        return body.decode("utf-8", "replace")
