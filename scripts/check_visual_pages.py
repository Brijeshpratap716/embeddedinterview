#!/usr/bin/env python3
"""Verify that every generated problem page includes both full visual players."""
import json
import pathlib
from html.parser import HTMLParser


class TraceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.players = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        if "dr-player" in classes:
            self.current = {"slug": attrs.get("data-dr-slug"), "frames": 0,
                            "visible": 0, "dots": 0, "actions": set(), "diagrams": 0}
            self.players.append(self.current)
        if self.current is None:
            return
        if "dr-frame" in classes:
            self.current["frames"] += 1
            self.current["visible"] += "hidden" not in attrs
        if "dr-diagram" in classes:
            self.current["diagrams"] += 1
        if "dr-dot" in classes:
            self.current["dots"] += 1
        if "data-dr-action" in attrs:
            self.current["actions"].add(attrs["data-dr-action"])


def main():
    traces = json.loads(pathlib.Path("content/visual_traces.json").read_text())
    for slug, frames in traces.items():
        parser = TraceParser()
        parser.feed(pathlib.Path(f"site/problems/{slug}/index.html").read_text())
        assert len(parser.players) == 2, (slug, "missing Solution/Explanation visual player")
        for player in parser.players:
            assert player["slug"] == slug, (slug, player)
            assert player["frames"] == player["diagrams"] == player["dots"] == len(frames), (slug, player)
            assert player["visible"] == 1, (slug, "initial visibility")
            assert player["actions"] == {"restart", "prev", "play", "next"}, (slug, player)
    print(f"{len(traces)} generated problem pages verified; {2 * len(traces)} visual players and {sum(map(len, traces.values()))} unique authored frames.")


if __name__ == "__main__":
    main()
