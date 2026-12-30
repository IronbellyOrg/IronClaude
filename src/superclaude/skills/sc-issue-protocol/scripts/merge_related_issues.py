#!/usr/bin/env python3
"""Join the checked judge replies of /sc:issue --create into related-issues.md (issue 963).

    merge_related_issues.py --shortlist <D>/shortlist.json --out <D>/related-issues.md
        [<D>/related-1.md ...]

Create Wave 1b judges every flagged issue, in groups, one judge per group; each
reply is saved as ``related-<g>.md`` and passes ``validate_related_issues.py``
first. This script joins them into the one ``related-issues.md`` that Waves 4 and 5
read: every ruling row (sorted by issue number), every recommendation and every
dependency. It refuses to write when a flagged issue in ``shortlist.json`` has no
ruling, has two, or a ruling names an issue that was not flagged, so the joined file
always rules every flagged issue exactly once. With no flagged issue (and no reply)
it writes the file with one ``None`` row.

A judge reads text that other people wrote, and a worker that holds a shell reads
the joined file, so the joined file is rebuilt, never copied: a ruling keeps its issue number and its
kind, and only the four kinds that reach the issue, the question or the output
(Duplicate, Overlap, Blocked by, Blocks) keep the quote of the new description (the
person's own words, already checked to occur in the description by
``validate_related_issues.py``). The quote of the existing issue is never kept, for any
kind: the judge, which holds no shell, is the only reader of that text, so no text of an
existing issue reaches a worker that holds a shell through a ruling (issue 1080). A None
or Related ruling is never posted, so it keeps no quote at all (both cells become
``-``). The judge's free text is dropped: the Why cell becomes ``(closed)`` for a closed
issue or ``-`` and, for a record of type ``pr`` (a search hit), ``(PR merged)``,
``(PR closed)`` or ``(PR open)`` (state and type come from ``shortlist.json``), a
recommendation keeps only
the phrase ``post with the overlap stated`` or ``comment on #<M> instead`` (``<M>`` a
ruled Overlap), and a dependency keeps only ``Blocked by #<M>`` or ``Blocks #<M>`` of a
ruling of the same kind. A comment phrase named by more than one reply also keeps that
number of replies, as ``comment on #<M> instead (recommended by <N> replies)`` (issue
1051); the number is built from an integer, so a judge's free text still never reaches
the merged file.

shortcut: the joined file keeps its fifth column ("Evidence in the existing issue"),
always ``-``, so its shape stays the one of the judge replies. Drop the column when no
reader or test depends on that shape.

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

sys.path.insert(0, str(Path(__file__).resolve().parent))

import atomic_file  # noqa: E402

HEADER = (
    "| Issue | Kind | Why | Evidence in the new description "
    "| Evidence in the existing issue |"
)
NONE_ROW = "| None | None | the screen flagged no issue | | |"
_ROW = re.compile(r"\|\s*#(\d+)\s*\|")
KINDS = ("Duplicate", "Overlap", "Related", "Blocked by", "Blocks", "None")
QUOTED = (
    "Duplicate",
    "Overlap",
    "Blocked by",
    "Blocks",
)  # the kinds that reach the issue
_REC = re.compile(r"post with the overlap stated|comment on #(\d+) instead")
_DEP = re.compile(r"(Blocked by|Blocks) #(\d+)")


def parse(text: str) -> tuple[list[str], list[str], list[str]]:
    """Ruling rows, recommendation lines and dependency lines."""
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
    return rows, sections["rec"], sections["dep"]


def _cells(row: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip())[1:-1]]


def _rebuilt_row(row: str, state: str | None, kind: str | None = None) -> str | None:
    """The row as issue and kind, plus the quote of the new description for a kind that
    reaches the issue (a None or Related row keeps no quote); the existing-issue cell is
    always ``-``; None when it is not well formed."""
    cells = _cells(row)
    if len(cells) != 5 or cells[1] not in KINDS:
        return None
    if kind == "pr" and str(state).upper() in ("MERGED", "CLOSED", "OPEN"):
        why = f"(PR {str(state).lower()})"
    else:
        why = "(closed)" if str(state).upper() == "CLOSED" else "-"
    new = cells[3] if cells[1] in QUOTED else "-"
    return f"| {cells[0]} | {cells[1]} | {why} | {new} | - |"


def _line_text(line: str) -> str:
    return line.strip().removeprefix("- ").strip("`* ").strip()


def merge(
    shortlist: list[int],
    parts: list[str],
    states: dict[int, str] | None = None,
    types: dict[int, str] | None = None,
) -> tuple[list[str], str]:
    """Problems, and the joined text (empty when there are problems)."""
    rows: dict[int, str] = {}
    recs: list[list[str]] = []  # one list of recommendation lines per reply
    deps: list[str] = []
    problems: list[str] = []
    for text in parts:
        part_rows, part_recs, part_deps = parse(text)
        for row in part_rows:
            number = int(_ROW.match(row)[1])
            if number in rows:
                problems.append(f"merge: issue #{number} has two rulings")
            rows[number] = row
        recs.append(part_recs)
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
    rebuilt: dict[int, str] = {}
    for number, row in rows.items():
        fresh = _rebuilt_row(row, (states or {}).get(number), (types or {}).get(number))
        if fresh is None:
            problems.append(f"merge: the ruling of issue #{number} is not well formed")
        else:
            rebuilt[number] = fresh
    if problems:
        return problems, ""
    kind_of = {n: _cells(r)[1] for n, r in rebuilt.items()}
    overlaps = {n for n, kind in kind_of.items() if kind == "Overlap"}
    counts: dict[str, int] = {}  # phrase -> replies that named it, first seen first
    for reply in recs:
        named: list[str] = []
        for line in reply:
            found = _REC.match(_line_text(line))
            if not found:
                continue
            if found[1] is None:
                phrase = "post with the overlap stated"
            elif int(found[1]) in overlaps:
                phrase = f"comment on #{found[1]} instead"
            else:
                continue
            if phrase not in named:
                named.append(phrase)
        for phrase in named:
            counts[phrase] = counts.get(phrase, 0) + 1
    phrases = [
        f"{p} (recommended by {n} replies)" if n > 1 and p.startswith("comment") else p
        for p, n in counts.items()
    ]
    pairs: list[str] = []
    for line in deps:
        found = _DEP.match(_line_text(line))
        if found and kind_of.get(int(found[2])) == found[1]:
            pair = f"{found[1]} #{found[2]}"
            if pair not in pairs:
                pairs.append(pair)
    out = ["# Related issues", "", "## Rulings", "", HEADER, "|---|---|---|---|---|"]
    out += [rebuilt[n] for n in sorted(rebuilt)] or [NONE_ROW]
    out += ["", "## Recommendation", "", *(phrases or ["None"])]
    out += ["", "## Dependencies", "", *(pairs or ["None"]), ""]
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
        states = {int(r["number"]): str(r.get("state", "")) for r in records}
        types = {int(r["number"]): r["type"] for r in records if "type" in r}
        parts = [Path(p).read_text(encoding="utf-8") for p in args.parts]
    except (OSError, UnicodeDecodeError, ValueError, KeyError, TypeError):
        print("merge: could not read a file")
        return 2
    problems, text = merge(shortlist, parts, states, types)
    if problems:
        for line in problems:
            print(line)
        return 1
    atomic_file.write_text(args.out, text)
    print(f"related issues: {len(shortlist)} rulings merged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
