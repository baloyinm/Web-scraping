import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import pytest
from polite_scraper import PoliteFetcher, RobotsDisallowed, FetchError, extract_links, extract_title, redact

ROBOTS = "User-agent: *\nDisallow: /private\nCrawl-delay: 3\n"
PAGE = '<html><title> Hello\n World </title><a href="/a#x">A</a><a href="/a">dup</a><a href="mailto:x@y.z">m</a></html>'


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path == "/robots.txt":
            body, code = ROBOTS, 200
        elif self.path == "/big":
            body, code = "x" * 5000, 200
        else:
            body, code = PAGE, 200
        self.send_response(code)
        self.end_headers()
        self.wfile.write(body.encode())


@pytest.fixture(scope="module")
def server():
    s = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{s.server_port}"
    s.shutdown()


UA = "test-bot/1.0 (contact: nobody@example.com)"


def test_requires_descriptive_user_agent():
    with pytest.raises(ValueError):
        PoliteFetcher("")
    with pytest.raises(ValueError):
        PoliteFetcher("Python-urllib/3.12")


def test_obeys_robots(server):
    f = PoliteFetcher(UA, delay=0)
    with pytest.raises(RobotsDisallowed):
        f.get(server + "/private/x")
    assert f.requests_made == 0
    assert "Hello" in extract_title(f.get(server + "/ok"))


def test_honours_crawl_delay_over_default(server):
    slept = []
    t = [0.0]
    f = PoliteFetcher(UA, delay=1, clock=lambda: t[0], sleep=slept.append)
    f.get(server + "/one")
    t[0] = 1.0
    f.get(server + "/two")
    assert slept == [pytest.approx(2.0)]


def test_max_bytes(server):
    f = PoliteFetcher(UA, delay=0, max_bytes=100)
    with pytest.raises(FetchError):
        f.get(server + "/big")


def test_unreachable_robots_means_disallow():
    f = PoliteFetcher(UA, delay=0, timeout=1)
    with pytest.raises(RobotsDisallowed):
        f.get("http://127.0.0.1:9/page")


def test_unsupported_scheme():
    with pytest.raises(FetchError):
        PoliteFetcher(UA).get("file:///etc/passwd")


def test_parse():
    assert extract_links(PAGE, "http://h/base/") == ["http://h/a"]
    assert extract_title(PAGE) == "Hello World"


def test_redact():
    s = redact("Mail jo@example.com or call +27 82 123 4567, id 8001015009087.")
    assert "jo@example.com" not in s and "123 4567" not in s and "8001015009087" not in s
