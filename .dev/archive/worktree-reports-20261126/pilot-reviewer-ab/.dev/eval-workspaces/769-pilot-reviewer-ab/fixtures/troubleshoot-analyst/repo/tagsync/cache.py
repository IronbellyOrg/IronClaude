"""On-disk cache of uploaded tags (format 1)."""
import json
from pathlib import Path

CACHE_FORMAT = 1


class SeenCache:
    def __init__(self, path):
        self.path = Path(path)
        self.keys = set()
        if self.path.exists():
            data = json.loads(self.path.read_text())
            self.keys = set(data["keys"])

    def has(self, key):
        return key in self.keys

    def add(self, key):
        self.keys.add(key)

    def save(self):
        self.path.write_text(json.dumps({"format": CACHE_FORMAT, "keys": sorted(self.keys)}))
