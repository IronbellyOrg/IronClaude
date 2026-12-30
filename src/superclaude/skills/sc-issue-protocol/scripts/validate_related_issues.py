#!/usr/bin/env python3
"""Check the text a judging agent returned before it is used (issue 963).

    validate_related_issues.py --file <related-<g>.md> [--group <group-<g>.json>]
        [--description <description.md>] [--data-only]

The judging agents have no Write tool: the orchestrator saves each judge's reply as
``related-<g>.md`` and runs this check on it. It verifies the shape of the file (the
three sections, one ruling row per issue with a known kind, the quotes each kind
needs, at most 200 characters per quote) and refuses secret-like text. At least one
completed ruling row is required: the unfilled template is not a reply. The top
heading ``# Related issues`` may be left out (the reply then starts at
``## Rulings``): the merge writes its own.

With ``--group`` (the records of the judge's group, written by
``build_shortlist.py``) every issue of the group needs exactly one ruling and a
ruling about any other issue is refused, so a crafted issue cannot steer a
dependency write to an unrelated issue and no flagged issue goes unjudged. Every
line of ``## Dependencies`` must name an issue that has a completed ruling of the
same kind (Blocks or Blocked by) in the rulings table, and a ``comment on #<M> instead``
line of ``## Recommendation`` must name an issue that the same reply rules Overlap
(issue 1051). With ``--description`` every
quote about the new description must occur in it, and every quote about an existing
issue must occur in that issue's title or body in the group records (compared
without case and with the whitespace collapsed), so a fabricated quote is refused.

With ``--data-only`` (the brainstorm's reuse scan) a reply may hold nothing but issue
numbers and ruling kinds: any other line or filled cell is refused and no quote is needed.

It prints one summary line, then one ``line <n>: <reason>`` line per problem, and
never prints file text. Exit 0 means ok, 1 means problems, 2 means a file could not
be read. Standard library only.
"""

from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

KINDS = ("Duplicate", "Overlap", "Related", "Blocked by", "Blocks", "None")
TWO_QUOTES = ("Duplicate", "Overlap", "Blocked by", "Blocks")
SECTIONS = ("## Rulings", "## Recommendation", "## Dependencies")
MAX_QUOTE = 200
MAX_WHY = 400
MAX_CHARS = 30000
DEPENDENCY_RE = re.compile(r"(Blocked by|Blocks) #(\d+)(?::.*)?")
COMMENT_RE = re.compile(r"comment on #(\d+) instead")
DATA_ROW = re.compile(rf"\| #\d+ \| (?:{'|'.join(KINDS)}) \| - \| - \| - \|")
DATA_LINES = (
    "",
    "None",
    "# Related issues",
    *SECTIONS,
    "| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |",
    "|---|---|---|---|---|",
)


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


_PLACEHOLDER = re.compile(r"[-–—\s]*|none|n/a", re.I)  # dashes, None, N/A


def _quote(cell: str) -> str:
    # A judge escapes a double quote or a pipe inside its quote: compare the plain text.
    text = cell.strip().strip('"').strip()
    if _PLACEHOLDER.fullmatch(text):
        return ""  # judges fill an unused quote cell with a dash, None or N/A
    return text.replace('\\"', '"').replace("\\|", "|")


def _norm(text: str) -> str:
    # The orchestrator can receive the reply with &lt; &gt; &amp; for < > &; compare both as text.
    return " ".join(html.unescape(text).lower().split())


def problems_of(
    text: str,
    members: set[int] | None = None,
    description: str | None = None,
    candidates: dict[int, str] | None = None,
    data_only: bool = False,
) -> list[tuple[int, str]]:
    """Problems of a reply; ``members`` are the issues of the judge's group."""
    found: list[tuple[int, str]] = []
    if len(text) > MAX_CHARS:
        found.append((0, f"the file is longer than {MAX_CHARS} characters"))
    lines = text.splitlines()
    body = [(i + 1, ln) for i, ln in enumerate(lines) if ln.strip()]
    if not body:
        return [(0, "the file is empty")]
    start = 0
    # The top heading carries nothing the merge needs (it writes its own), so a reply
    # that starts at its first section, or at the rulings table itself (seen in the
    # tier measurement), is accepted; any other first line is not.
    table_first = body[start][1].strip().startswith("| Issue |")
    if (
        body[start][1].strip() not in ("# Related issues", SECTIONS[0])
        and not table_first
    ):
        found.append((body[start][0], "the first heading is not '# Related issues'"))
    positions = {}
    for number, line in body:
        if line.strip() in SECTIONS:
            positions[line.strip()] = number
    for name in SECTIONS:
        if name not in positions and not (table_first and name == SECTIONS[0]):
            found.append((0, f"the section '{name}' is missing"))
    if list(positions.values()) != sorted(positions.values()):
        found.append((0, "the sections are out of order"))
    if "```" in text:
        found.append((0, "the file holds a code fence"))
    kinds = _scan_kinds(text)
    if kinds:
        found.append((0, "secret-like text (" + ", ".join(kinds) + ")"))
    norm_description = _norm(description) if description is not None else None
    if data_only:
        found += [
            (number, "the line holds more than an issue number and a kind")
            for number, line in enumerate(lines, start=1)
            if line.strip() not in DATA_LINES and not DATA_ROW.fullmatch(line.strip())
        ]
    ruled_numbers: set[int] = set()
    kind_of: dict[int, str] = {}
    dependencies: list[tuple[int, str, int]] = []
    comments: list[tuple[int, int]] = []  # (line, target)
    completed = 0
    in_rulings = table_first
    in_dependencies = False
    in_recommendation = False
    for number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped in SECTIONS:
            in_rulings = stripped == "## Rulings"
            in_dependencies = stripped == "## Dependencies"
            in_recommendation = stripped == "## Recommendation"
            continue
        if stripped.startswith("#"):
            in_recommendation = False  # the merge also ends the section at any '#' line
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
        if in_recommendation and stripped and not stripped.startswith("<!--"):
            # same normalisation as _line_text of merge_related_issues.py
            comment = COMMENT_RE.match(stripped.removeprefix("- ").strip("`* ").strip())
            if comment:
                comments.append((number, int(comment[1])))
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
            ruled_numbers.add(issue_number)
            kind_of[issue_number] = kind
            if members is not None and issue_number not in members:
                found.append(
                    (number, "the ruling is about an issue that is not in the group")
                )
        if len(why) > MAX_WHY:
            found.append((number, f"the Why cell is longer than {MAX_WHY} characters"))
        quotes = [_quote(new_quote), _quote(old_quote)]
        if any(len(q) > MAX_QUOTE for q in quotes):
            found.append((number, f"a quote is longer than {MAX_QUOTE} characters"))
        have = [bool(q) for q in quotes]
        if not data_only and kind in TWO_QUOTES and not all(have):
            found.append((number, f"{kind} needs a quote from both texts"))
        if not data_only and kind == "Related" and not any(have):
            found.append((number, "Related needs one quote naming the shared area"))
        if norm_description is not None and quotes[0]:
            if _norm(quotes[0]) not in norm_description:
                found.append((number, "the quote of the new description is not in it"))
        if candidates is not None and quotes[1] and issue_number is not None:
            source = candidates.get(issue_number)
            if source is None or _norm(quotes[1]) not in _norm(source):
                found.append((number, "the quote of the existing issue is not in it"))
    if completed == 0:
        found.append((0, "the file holds no completed ruling row"))
    for number, kind, target in dependencies:
        if members is not None and target not in members:
            found.append(
                (number, "the dependency names an issue that is not in the group")
            )
        elif kind_of.get(target) != kind:
            found.append(
                (
                    number,
                    f"the dependency has no completed {kind} ruling for that issue",
                )
            )
    for number, target in comments:
        if kind_of.get(target) != "Overlap":
            found.append(
                (
                    number,
                    "the comment recommendation has no completed Overlap ruling for that issue",
                )
            )
    if completed and members is not None:
        missing = members - ruled_numbers
        if missing:
            found.append((0, f"{len(missing)} issues of the group have no ruling"))
    return found


def _read(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--file", required=True)
    parser.add_argument("--group")
    parser.add_argument("--description")
    parser.add_argument("--data-only", action="store_true")
    args = parser.parse_args(argv)
    try:
        text = _read(args.file)
        description = _read(args.description) if args.description else None
        members = candidates = None
        if args.group:
            records = json.loads(_read(args.group))
            candidates = {
                int(r["number"]): f"{r.get('title', '')}\n{r.get('body', '')}"
                for r in records
            }
            members = set(candidates)
    except (OSError, UnicodeDecodeError, ValueError, KeyError, TypeError):
        print("related-issues check: could not read a file")
        return 2
    found = problems_of(text, members, description, candidates, args.data_only)
    if not found:
        print("related-issues check: ok")
        return 0
    print(f"related-issues check: {len(found)} problem(s)")
    for number, reason in found[:20]:
        print(f"line {number}: {reason}" if number else f"file: {reason}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
