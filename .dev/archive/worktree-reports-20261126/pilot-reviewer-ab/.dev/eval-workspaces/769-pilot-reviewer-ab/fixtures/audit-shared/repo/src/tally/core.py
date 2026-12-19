"""Core pipeline for tally."""
from typing import Callable, Optional

from tally.util import slugify


class Pipeline:
    def __init__(self, name: str, on_done: Optional[Callable[[dict], None]] = None):
        self.name = slugify(name)
        self.on_done = on_done
        self.rows: list = []

    def add(self, row: dict) -> None:
        self.rows.append(row)

    def run(self) -> dict:
        totals = {"name": self.name, "count": len(self.rows)}
        return totals
