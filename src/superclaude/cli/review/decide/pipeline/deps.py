"""`review decide deps`: the dependency edges of the cards (spec section 5).

`edges.json` in the run folder: `{"edges": [{"card", "depends_on", "premise"}]}`, each edge
pointing from the dependent card to the card it depends on. A cycle is an open prerequisite and
never proves itself.

Exit 0: valid. Exit 20: `E-DEPS-CYCLE`. Exit 1: `E-DEPS-UNKNOWN-ID`. Exit 2: bad input.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.pipeline import legend as lg

EDGES_FILE = "edges.json"
FIELDS = ("card", "depends_on", "premise")


def read_edges(data: Any) -> list[dict[str, str]]:
    rows = data.get("edges") if isinstance(data, dict) else None
    if not isinstance(rows, list) or not all(
        isinstance(r, dict) and all(isinstance(r.get(k), str) and r[k] for k in FIELDS)
        for r in rows
    ):
        raise lg.BadInput(f"{EDGES_FILE} needs `edges` rows with " + ", ".join(FIELDS))
    return rows


def find_cycle(edges: list[dict[str, str]]) -> list[str]:
    """One cycle as the ids along it, the first repeated at the end; empty when there is none."""
    after: dict[str, list[str]] = {}
    for edge in edges:
        after.setdefault(edge["card"], []).append(edge["depends_on"])
    done: set[str] = set()
    for start in after:
        path, stack = [start], [iter(after[start])]
        while stack:
            node = next(stack[-1], None)
            if node is None:
                done.add(path.pop())
                stack.pop()
            elif node in path:
                return [*path[path.index(node) :], node]
            elif node not in done:
                path.append(node)
                stack.append(iter(after.get(node, [])))
    return []


def deps_main(args: list[str]) -> None:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide deps", allow_abbrev=False
    )
    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
    parser.add_argument("--request", type=Path, required=True)
    ns = parser.parse_args(args)
    try:
        edges = read_edges(lg.read_json(ns.dir / EDGES_FILE))
        ids = {d["id"] for d in lg.read_json(ns.request)["decisions"]}
    except (lg.BadInput, KeyError, TypeError) as exc:
        print(f"bad input: {exc}", file=sys.stderr)
        sys.exit(2)
    unknown = sorted({e[k] for e in edges for k in FIELDS[:2]} - ids)
    if unknown:
        print("E-DEPS-UNKNOWN-ID: " + ", ".join(unknown), file=sys.stderr)
        sys.exit(1)
    cycle = find_cycle(edges)
    if cycle:
        print("E-DEPS-CYCLE: " + " -> ".join(cycle), file=sys.stderr)
        sys.exit(20)
    print(json.dumps({"edges": len(edges)}))
    sys.exit(0)
