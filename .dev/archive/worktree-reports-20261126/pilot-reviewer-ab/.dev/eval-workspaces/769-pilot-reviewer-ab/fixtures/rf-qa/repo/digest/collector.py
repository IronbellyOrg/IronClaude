"""Collect items for the daily digest."""
import json
from pathlib import Path

MAX_ITEMS = 50
SOURCES_FILE = Path("sources.json")


def load_sources(path=SOURCES_FILE):
    with open(path) as fh:
        return json.load(fh)


def fetch_items(source):
    items = []
    for entry in source["entries"]:
        if entry.get("draft"):
            continue
        items.append({"title": entry["title"], "url": entry["url"]})
    return items


def collect(path=SOURCES_FILE):
    result = []
    for source in load_sources(path):
        result.extend(fetch_items(source))
    return result[:MAX_ITEMS]
