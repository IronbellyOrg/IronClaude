#!/usr/bin/env python3
"""Join the checked judge replies of /sc:issue --create into related-issues.md (issue 963).

    merge_related_issues.py --shortlist <D>/shortlist.json --out <D>/related-issues.md
        [<D>/related-1.md ...]

Create Wave 1b judges every flagged issue, in groups, one judge per group; each
reply is saved as ``related-<g>.md`` and passes ``validate_related_issues.py``
first. This script joins them into the one ``related-issues.md`` that Waves 4 and 5
read: every ruling row (sorted by issue number), every recommendation line and
every dependency line. It refuses to write when a flagged issue in
``shortlist.json`` has no ruling, has two, or a ruling names an issue that was not
flagged, so the joined file always rules every flagged issue exactly once. With no
flagged issue (and no reply) it writes the file with one ``None`` row. The fallback
marker line of the T2 judge, found first in a reply or in a saved ``screen-<k>.md``
next to ``--out``, is carried to the top of the joined file.

It prints ``related issues: <n> rulings merged`` or one ``merge: <reason>`` line per
problem (exit 1), and never prints file text. Exit 2 when a file cannot be read.
Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

MARKER = "Handled by issue-judge-t2 (tier 2): tier1b is not available to this user."
HEADER = (
    "| Issue | Kind | Why | Evidence in the new description "
    "| Evidence in the existing issue |"
)
NONE_ROW = "| None | None | the screen flagged no issue | | |"
_ROW = re.compile(r"\|\s*#(\d+)\s*\|")


def parse(text: str) -> tuple[bool, list[str], list[str], list[str]]:
    """Marker present, ruling rows, recommendation lines and dependency lines."""
    marker = any(line.strip() == MARKER for line in text.splitlines()[:3])
    rows: list[str] = []
    sections: dict[str, list[str]] = {"rec": [], "dep": []}
    where = "rows"  # a reply may start at its rulings table, with no heading above it
    for line in text.splitlines():
        stripped = line.strip()
        if stripped == "## Rulings":
            where = "rows"
            continue
        if stripped == "## Recommendation":
            where = "rec"
            continue
        if stripped == "## Dependencies":
            where = "dep"
            continue
        if stripped.startswith("#"):
            where = None
            continue
        if not stripped or stripped.startswith("<!--") or stripped == "None":
            continue
        if where == "rows" and _ROW.match(stripped):
            rows.append(stripped)
        elif where in sections:
            sections[where].append(stripped)
    return marker, rows, sections["rec"], sections["dep"]


def merge(shortlist: list[int], parts: list[str]) -> tuple[list[str], str]:
    """Problems, and the joined text (empty when there are problems)."""
    marker = False
    rows: dict[int, str] = {}
    recs: list[str] = []
    deps: list[str] = []
    problems: list[str] = []
    for text in parts:
        has_marker, part_rows, part_recs, part_deps = parse(text)
        marker = marker or has_marker
        for row in part_rows:
            number = int(_ROW.match(row)[1])
            if number in rows:
                problems.append(f"merge: issue #{number} has two rulings")
            rows[number] = row
        recs += part_recs
        deps += part_deps
    flagged = set(shortlist)
    if set(rows) - flagged:
        problems.append(
            f"merge: {len(set(rows) - flagged)} rulings name an issue that was not flagged"
        )
    if flagged - set(rows):
        problems.append(
            f"merge: {len(flagged - set(rows))} flagged issues have no ruling"
        )
    if problems:
        return problems, ""
    out = [MARKER, ""] if marker else []
    out += ["# Related issues", "", "## Rulings", "", HEADER, "|---|---|---|---|---|"]
    out += [rows[n] for n in sorted(rows)] or [NONE_ROW]
    out += ["", "## Recommendation", "", *(recs or ["None"])]
    out += ["", "## Dependencies", "", *(deps or ["None"]), ""]
    return [], "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--shortlist", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("parts", nargs="*")
    args = parser.parse_args(argv)
    try:
        records = json.loads(Path(args.shortlist).read_text(encoding="utf-8"))
        shortlist = [int(r["number"]) for r in records]
        parts = [Path(p).read_text(encoding="utf-8") for p in args.parts]
        # A screen that fell back to T2 must show in related-issues.md even when it
        # flagged nothing and no judge ran, so its marker line counts as a part's.
        screens = sorted(Path(args.out).parent.glob("screen-*.md"))
        parts += [
            MARKER
            for s in screens
            if s.read_text(encoding="utf-8").lstrip().startswith(MARKER)
        ][:1]
    except (OSError, UnicodeDecodeError, ValueError, KeyError, TypeError):
        print("merge: could not read a file")
        return 2
    problems, text = merge(shortlist, parts)
    if problems:
        for line in problems:
            print(line)
        return 1
    Path(args.out).write_text(text, encoding="utf-8")
    print(f"related issues: {len(shortlist)} rulings merged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
