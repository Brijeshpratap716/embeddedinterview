#!/usr/bin/env python3
"""Check grouped problem index and individual priority metadata."""
import pathlib
import re
import sys
from html.parser import HTMLParser
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from build import load_problems, PROBLEM_TOPICS, slugify


class Index(HTMLParser):
    def __init__(self):
        super().__init__()
        self.groups = {}
        self.current = None
        self.controls = set()
        self.numbers = []
        self.in_number = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.controls.add(a["id"])
        if tag == "tbody" and "data-practice-topic" in a:
            self.current = a["data-practice-topic"]
            assert self.current not in self.groups
            self.groups[self.current] = []
        if tag == "tr" and "data-id" in a:
            assert self.current
            self.groups[self.current].append((a["data-id"], a["data-priority"], a["data-t"]))

        if tag == "td" and a.get("class") == "n" and self.current:
            self.in_number = True

    def handle_data(self, data):
        if self.in_number:
            self.numbers.append(int(data.strip()))

    def handle_endtag(self, tag):
        if tag == "td":
            self.in_number = False
        if tag == "tbody":
            self.current = None


def main():
    p = load_problems()
    assert len({x["slug"] for x in p}) == len(p)
    parser = Index()
    parser.feed(pathlib.Path("site/problems/index.html").read_text(encoding="utf-8"))
    assert {"bankT", "bankP", "bankD", "bankTodo", "bankQ", "bankReset"} <= parser.controls
    expected = {}
    for cat in PROBLEM_TOPICS:
        items = sorted((x for x in p if x["category"] == cat), key=lambda x: (-int(x["priority"]), int(x["order"])))
        if items:
            expected[slugify(cat)] = [("p/" + x["slug"], x["priority"], slugify(cat)) for x in items]
    assert list(parser.groups) == list(expected), "wrong topic order"
    assert parser.groups == expected, "missing, duplicated, wrongly grouped or incorrectly sorted exercises"
    assert parser.numbers == list(range(1, len(p) + 1)), "Index numbers must follow displayed order"
    number_by_slug = {row[0][2:]: i for i, row in enumerate((row for group in expected.values() for row in group), 1)}
    for x in p:
        assert x["priority"] in ("1", "2", "3")
        html = pathlib.Path("site/problems", x["slug"], "index.html").read_text(encoding="utf-8")
        assert f'<h1>{number_by_slug[x["slug"]]}. ' in html, x["slug"]
        assert f'Problem {number_by_slug[x["slug"]]} / {len(p)}' in html, x["slug"]
        assert f'problem-stars priority-{x["priority"]}' in html, x["slug"]
        assert f'?topic={slugify(x["category"])}' in html, x["slug"]
    print(f"{len(p)} individual priority labels and grouped rows verified across {len(expected)} topic sections.")


if __name__ == "__main__":
    main()
