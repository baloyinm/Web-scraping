from html.parser import HTMLParser
from urllib.parse import urljoin, urldefrag


class _P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.title, self._in_title = [], "", False

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)
        elif tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def extract_links(html, base_url):
    """Absolute http(s) links, fragments removed, order kept, duplicates dropped."""
    p = _P()
    p.feed(html)
    seen, out = set(), []
    for h in p.links:
        u = urldefrag(urljoin(base_url, h))[0]
        if u.startswith(("http://", "https://")) and u not in seen:
            seen.add(u)
            out.append(u)
    return out


def extract_title(html):
    p = _P()
    p.feed(html)
    return " ".join(p.title.split())
