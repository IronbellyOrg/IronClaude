#!/usr/bin/env python3
"""Check the text a judging agent returned before it is used (issue 963 review).

    validate_related_issues.py --file <related-issues.md> --depth quick|standard|deep
        [--scout <scout.md>] [--description <description.md>]
        [--candidates <candidates.json>]

The judging agents have no Write tool: the orchestrator saves their reply as
``related-issues.md`` and runs this check on it. It verifies the shape of the file
(the four sections, one ruling row per candidate with a known kind, the quotes each
kind needs, at most 200 characters per quote, no more rulings than the depth's
budget, the ``unjudged`` lines) and refuses secret-like text. At least one completed
ruling row is required: the unfilled template is not a reply.

With ``--scout`` the shortlisted candidates are read from the ``Shortlisted`` column
of ``### Related issue candidates``: a ruling about any other issue number is
refused (a crafted issue must not steer a dependency write to an unrelated issue),
and each shortlisted candidate, up to the budget, needs its ruling. The shortlist is
read best score first; when it is longer than the depth's budget the judged
candidates must be its first ones. One ruling per issue number: a second row for the
same issue is refused. Every line of ``## Dependencies`` must name a shortlisted
issue that has a completed ruling of the same kind (Blocks or Blocked by) in the
rulings table, so a dependency write cannot target an issue the judge did not rule. With
``--description`` every quote about the new description must occur in it, and with
``--candidates`` every quote about the existing issue must occur in that issue's
title or body (compared without case and with the whitespace collapsed), so a
fabricated quote is refused.

It prints one summary line, then one ``line <n>: <reason>`` line per problem, and
never prints file text. Exit 0 means ok, 1 means problems, 2 means a file could not
be read. Standard library only.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

BUDGET = {"quick": 5, "standard": 10, "deep": 15}
KINDS = ("Duplicate", "Overlap", "Related", "Blocked by", "Blocks", "None")
TWO_QUOTES = ("Duplicate", "Overlap", "Blocked by", "Blocks")
SECTIONS = ("## Rulings", "## Recommendation", "## Dependencies", "## Unjudged")
MAX_QUOTE = 200
MAX_WHY = 400
MAX_CHARS = 30000
MARKER = "Handled by issue-judge-t2 (tier 2): tier1b is not available to this user."


def _scan_kinds(text: str) -> list[str]:
    """Secret-like kinds of the sibling comment_scan.py, or [] when it is absent."""
    path = Path(__file__).with_name("comment_scan.py")
    if not path.is_file():
        return []
    spec = importlib.util.spec_from_file_location("comment_scan", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.kinds_found(text)


def _cells(line: str) -> list[str]:
    parts = re.split(r"(?<!\\)\|", line.strip())
    return [p.strip() for p in parts[1:-1]]


def _quote(cell: str) -> str:
    return cell.strip().strip('"').strip()


def _norm(text: str) -> str:
    return " ".join(text.lower().split())


def _score(cells: list[str]) -> float:
    """The Score cell (fifth column) of a candidate row, 0 when it is not a number."""
    try:
        return float(cells[4]) if len(cells) > 4 else 0.0
    except ValueError:
        return 0.0


def shortlist_of(scout_text: str) -> list[int]:
    """Shortlisted numbers of scout.md, best score first (table order breaks ties)."""
    rows: list[tuple[float, int, int]] = []
    inside = False
    for line in scout_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            inside = stripped == "### Related issue candidates"
            continue
        if inside and stripped.startswith("|"):
            cells = _cells(stripped)
            if len(cells) >= 2 and re.fullmatch(r"#\d+", cells[0]):
                if cells[-1].strip().lower() == "yes":
                    rows.append((-_score(cells), len(rows), int(cells[0][1:])))
    return [number for _, _, number in sorted(rows)]


DEPENDENCY_RE = re.compile(r"(Blocked by|Blocks) #(\d+)(?::.*)?")


def problems_of(
    text: str,
    depth: str,
    shortlist: list[int] | set[int] | None = None,
    description: str | None = None,
    candidates: dict[int, str] | None = None,
) -> list[tuple[int, str]]:
    """Problems of a reply. A ``shortlist`` given as a list is best score first, so the
    judged candidates must be its first ones; a set only fixes membership."""
    found: list[tuple[int, str]] = []
    ranked = list(shortlist) if isinstance(shortlist, (list, tuple)) else None
    members = set(shortlist) if shortlist is not None else None
    if len(text) > MAX_CHARS:
        found.append((0, f"the file is longer than {MAX_CHARS} characters"))
    lines = text.splitlines()
    body = [(i + 1, ln) for i, ln in enumerate(lines) if ln.strip()]
    if not body:
        return [(0, "the file is empty")]
    start = 1 if body[0][1].strip() == MARKER else 0
    if start >= len(body):
        return [(0, "the file holds only the fallback marker line")]
    if body[start][1].strip() != "# Related issues":
        found.append((body[start][0], "the first heading is not '# Related issues'"))
    positions = {}
    for number, line in body:
        if line.strip() in SECTIONS:
            positions[line.strip()] = number
    for name in SECTIONS:
        if name not in positions:
            found.append((0, f"the section '{name}' is missing"))
    if list(positions.values()) != sorted(positions.values()):
        found.append((0, "the sections are out of order"))
    if "```" in text:
        found.append((0, "the file holds a code fence"))
    kinds = _scan_kinds(text)
    if kinds:
        found.append((0, "secret-like text (" + ", ".join(kinds) + ")"))
    norm_description = _norm(description) if description is not None else None
    ruled = 0
    ruled_numbers: set[int] = set()
    kind_of: dict[int, str] = {}
    unjudged: set[int] = set()
    dependencies: list[tuple[int, str, int]] = []
    completed = 0
    in_rulings = False
    in_unjudged = False
    in_dependencies = False
    for number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped in SECTIONS:
            in_rulings = stripped == "## Rulings"
            in_unjudged = stripped == "## Unjudged"
            in_dependencies = stripped == "## Dependencies"
            continue
        if in_dependencies and stripped and not stripped.startswith("<!--"):
            entry = stripped.removeprefix("- ").strip("`").strip()
            match = DEPENDENCY_RE.fullmatch(entry)
            if entry != "None" and not match:
                found.append(
                    (
                        number,
                        "a dependency line is not 'Blocked by #<M>' or 'Blocks #<M>'",
                    )
                )
            elif match:
                dependencies.append((number, match[1], int(match[2])))
        if in_unjudged and stripped and not stripped.startswith("<!--"):
            match = re.fullmatch(r"unjudged: #(\d+)", stripped)
            if stripped != "None" and not match:
                found.append((number, "an unjudged line is not 'unjudged: #<M>'"))
            elif match:
                unjudged.add(int(match[1]))
                if members is not None and int(match[1]) not in members:
                    found.append((number, "an unjudged candidate is not shortlisted"))
        if not (in_rulings and stripped.startswith("|")):
            continue
        cells = _cells(stripped)
        if cells and (cells[0] == "Issue" or set("".join(cells)) <= set("-: ")):
            continue
        if len(cells) != 5:
            found.append((number, "a ruling row does not have five cells"))
            continue
        issue, kind, why, new_quote, old_quote = cells
        if issue.startswith("#<") or kind.startswith("<"):
            continue  # an unfilled template row is not a ruling (see "completed")
        if kind not in KINDS:
            found.append((number, "the kind is not one of the six kinds"))
            continue
        if not (re.fullmatch(r"#\d+", issue) or (kind == "None" and issue == "None")):
            found.append((number, "the issue cell is not '#<number>'"))
            continue
        completed += 1
        issue_number = int(issue[1:]) if issue != "None" else None
        if issue_number is not None:
            if issue_number in ruled_numbers:
                found.append((number, "a second ruling about the same issue"))
                continue
            ruled += 1
            ruled_numbers.add(issue_number)
            kind_of[issue_number] = kind
            if members is not None and issue_number not in members:
                found.append(
                    (number, "the ruling is about an issue that is not shortlisted")
                )
        if len(why) > MAX_WHY:
            found.append((number, f"the Why cell is longer than {MAX_WHY} characters"))
        quotes = [_quote(new_quote), _quote(old_quote)]
        if any(len(q) > MAX_QUOTE for q in quotes):
            found.append((number, f"a quote is longer than {MAX_QUOTE} characters"))
        have = [bool(q) for q in quotes]
        if kind in TWO_QUOTES and not all(have):
            found.append((number, f"{kind} needs a quote from both texts"))
        if kind == "Related" and not any(have):
            found.append((number, "Related needs one quote naming the shared area"))
        if norm_description is not None and quotes[0]:
            if _norm(quotes[0]) not in norm_description:
                found.append((number, "the quote of the new description is not in it"))
        if candidates is not None and quotes[1] and issue_number is not None:
            source = candidates.get(issue_number)
            if source is None or _norm(quotes[1]) not in _norm(source):
                found.append((number, "the quote of the existing issue is not in it"))
    if ruled > BUDGET[depth]:
        found.append(
            (0, f"{ruled} rulings exceed the {depth} budget of {BUDGET[depth]}")
        )
    if completed == 0:
        found.append((0, "the file holds no completed ruling row"))
    for number, kind, target in dependencies:
        if members is not None and target not in members:
            found.append(
                (number, "the dependency names an issue that is not shortlisted")
            )
        elif kind_of.get(target) != kind:
            found.append(
                (
                    number,
                    f"the dependency has no completed {kind} ruling for that issue",
                )
            )
    if completed and members is not None:
        if ranked is not None and len(ranked) > BUDGET[depth]:
            best = set(ranked[: BUDGET[depth]])
            if ruled_numbers != best:
                found.append(
                    (
                        0,
                        "the judged candidates are not the best-scored shortlisted ones",
                    )
                )
        missing = members - ruled_numbers - unjudged
        if missing:
            found.append(
                (
                    0,
                    f"{len(missing)} shortlisted candidates have no ruling and are not listed as unjudged",
                )
            )
        if unjudged and ruled < BUDGET[depth]:
            found.append(
                (0, "a candidate is unjudged before the judging budget is used")
            )
    return found


def _read(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--file", required=True)
    parser.add_argument("--depth", required=True, choices=sorted(BUDGET))
    parser.add_argument("--scout")
    parser.add_argument("--description")
    parser.add_argument("--candidates")
    args = parser.parse_args(argv)
    try:
        text = _read(args.file)
        shortlist = shortlist_of(_read(args.scout)) if args.scout else None
        description = _read(args.description) if args.description else None
        candidates = None
        if args.candidates:
            records = json.loads(_read(args.candidates))
            candidates = {
                int(r["number"]): f"{r.get('title', '')}\n{r.get('body', '')}"
                for r in records
            }
    except (OSError, UnicodeDecodeError, ValueError, KeyError, TypeError):
        print("related-issues check: could not read a file")
        return 2
    found = problems_of(text, args.depth, shortlist, description, candidates)
    if not found:
        print("related-issues check: ok")
        return 0
    print(f"related-issues check: {len(found)} problem(s)")
    for number, reason in found[:20]:
        print(f"line {number}: {reason}" if number else f"file: {reason}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
