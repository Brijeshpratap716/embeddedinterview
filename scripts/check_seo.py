#!/usr/bin/env python3
"""Validate search landing pages, canonical URLs, sitemap and breadcrumb markup."""
import json
import pathlib
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, unquote

ROOT = pathlib.Path("site")
DOMAIN = "https://embeddedinterview.com"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.title = ""
        self.desc = ""
        self.canonical = []
        self.robots = ""
        self.h1 = []
        self.links = []
        self.schemas = []
        self.capture = None
        self.in_head = False
        self.buf = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "head":
            self.in_head = True
        # Inline SVGs can have their own <title> tooltips; only the HTML head title is SEO metadata.
        if (tag == "title" and self.in_head) or tag == "h1" or (tag == "script" and a.get("type") == "application/ld+json"):
            self.capture = tag
            self.buf = []
        if tag == "meta":
            if a.get("name") == "description":
                self.desc = a.get("content", "")
            elif a.get("name") == "robots":
                self.robots = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical.append(a.get("href"))
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])

    def handle_data(self, data):
        if self.capture:
            self.buf.append(data)

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False
        if tag == self.capture:
            value = "".join(self.buf).strip()
            if tag == "title":
                self.title = value
            elif tag == "h1":
                self.h1.append(value)
            elif tag == "script":
                self.schemas.extend(json.loads(value).get("@graph", []))
            self.capture = None


def local_path(url):
    path = unquote(urlsplit(url).path).lstrip("/")
    return ROOT / (path + "index.html" if path.endswith("/") or not path else path)


def main():
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [e.text for e in ET.parse(ROOT / "sitemap.xml").findall("s:url/s:loc", ns)]
    assert len(urls) == len(set(urls)), "Duplicate sitemap URLs"
    assert DOMAIN + "/problems/set-clear-toggle-bits/" not in urls
    assert DOMAIN + "/admin/" not in urls
    assert "noindex" in Page(ROOT / "admin/index.html").robots
    pages = {}
    for url in urls:
        assert url.startswith(DOMAIN + "/"), url
        file = local_path(url)
        assert file.is_file(), url
        page = Page(file)
        assert page.canonical == [url], (url, page.canonical)
        assert page.title and page.desc, (url, "missing title/description")
        assert "noindex" not in page.robots, (url, page.robots)
        if url != DOMAIN + "/":
            crumb = next((s for s in page.schemas if s.get("@type") == "BreadcrumbList"), None)
            assert crumb and crumb["itemListElement"][-1]["item"] == url, (url, "missing breadcrumb")
            assert all(x["item"].startswith(DOMAIN + "/") for x in crumb["itemListElement"])
        pages[url] = page
    targets = {
        "/": "embedded interview questions",
        "/questions/": "embedded systems interview questions",
        "/topics/embedded-c/": "embedded c interview questions",
        "/problems/": "embedded c and c++ coding interview questions",
        "/topics/embedded-linux/": "embedded linux interview questions",
        "/topics/rtos/": "rtos interview questions",
        "/topics/linux-device-drivers/": "linux device driver interview questions",
    }
    for path, keyword in targets.items():
        url = DOMAIN + path
        page = pages[url]
        assert keyword in page.title.lower(), (url, page.title)
        assert len(page.h1) == 1, (url, page.h1)
        for href in page.links:
            resolved = urljoin(url, href)
            if urlsplit(resolved).netloc == "embeddedinterview.com":
                assert local_path(resolved).is_file(), (url, href)
    bank = (ROOT / "questions/index.html").read_text()
    assert bank.count('class="qa seo-sample"') == 12
    assert bank.index('id="common-questions"') < bank.index('id="question-bank"') < bank.index('id="bank"')
    assert 'id="more-common-questions"' in bank
    assert "interview preparation" in pages[DOMAIN + "/"].h1[0].lower()
    coding = (ROOT / "problems/index.html").read_text()
    assert 'id="coding-starter-challenges"' not in coding
    for slug in ("count-set-bits", "swap-nibbles-endian", "register-field", "reverse-bits-32"):
        assert f'href="{slug}/"' in coding
    for topic in ("embedded-linux", "rtos", "linux-device-drivers"):
        assert 'topic-debug-scenario' in (ROOT / "topics" / topic / "index.html").read_text()
    print(f"{len(urls)} sitemap pages validated for canonical URLs, metadata and breadcrumbs; seven keyword landing pages checked.")


if __name__ == "__main__":
    main()
