#!/usr/bin/env python3
"""Check the private manifest of the complexity test set (issue 1548). Read-only.

It fails when a listed input file is missing or changed, when a work group sits on both sides of the split, or when a
case on a held side (sealed or out-of-sample) is exposed or already has an answer. It prints counts, never a case id.

Manifest (kept outside version control):
  {"files": {"<path relative to the manifest>": "<sha256>"},
   "cases": [{"id": "", "group": "", "side": "development" | "sealed" | "out-of-sample", "exposed": false, "answered": false}]}

Usage:
  uv run python scripts/complexity_manifest_check.py <manifest.json>
"""

from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HELD = ("sealed", "out-of-sample")
SIDES = ("development", *HELD)


def problems(manifest: dict, root: Path) -> list[str]:
    cases = manifest.get("cases") or []
    files = manifest.get("files") or {}
    if not cases or not files:
        return ["the manifest lists no cases or no files"]
    out = []
    changed = sum(
        not (root / name).is_file()
        or hashlib.sha256((root / name).read_bytes()).hexdigest() != digest
        for name, digest in files.items()
    )
    if changed:
        out.append(f"{changed} input file(s) missing or changed")
    if len({c["id"] for c in cases}) != len(cases):
        out.append("a case is listed twice")
    if any(c["side"] not in SIDES for c in cases):
        out.append("a case has an unknown side")
    sides: dict[str, set[str]] = {}
    for c in cases:
        sides.setdefault(c["group"], set()).add(c["side"])
    crossing = sum(len(v) > 1 for v in sides.values())
    if crossing:
        out.append(f"{crossing} work group(s) cross the split")
    held = [c for c in cases if c["side"] in HELD]
    for key, label in (("exposed", "exposed"), ("answered", "already answered")):
        count = sum(c[key] is not False for c in held)
        if count:
            out.append(f"{count} held case(s) are {label}")
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    path = Path(argv[0])
    manifest = json.loads(path.read_text(encoding="utf-8"))
    found = problems(manifest, path.parent)
    print(
        "files:",
        len(manifest.get("files") or {}),
        "| cases by side:",
        dict(Counter(c["side"] for c in manifest.get("cases") or [])),
    )
    for line in found:
        print("FAIL:", line)
    if not found:
        print("OK")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
