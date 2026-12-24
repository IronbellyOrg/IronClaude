#!/usr/bin/env python3
"""Check the finder's allowed-files list and write it into the claim summary.

Standard library only. `/sc:issue --claim` runs ``check`` and ``append`` on the table
that the ``issue-allowed-files`` agent returns (the format is `refs/allowed-files.md`);
the allowed-files eval imports ``parse_list`` and ``CATEGORIES`` from here, so the claim
and the eval read one grammar.

Usage:
    issue_allowed_files.py check --list <file> [--root <dir>]
        Parse the table. Prints ``ok entries=<n>`` and exits 0, or prints
        ``refused:<code>`` and exits 1. With ``--root`` a path that does not exist under
        the root is refused unless its category is ``touched`` (the work may create it).
    issue_allowed_files.py append --list <file> --to <summary> [--root <dir>]
        Run the same check, then write ``SCOPE_NOTE`` and the table between the marker
        lines ``<!-- allowed-files:begin -->`` and ``<!-- allowed-files:end -->`` at the
        end of the summary (an existing marked block is replaced in place; every other
        byte of the summary stays as it was). A refusal writes nothing.

Refusal codes: ``no-table``, ``bad-row:<line>``, ``bad-path:<path>``,
``bad-category:<category>``, ``empty-reason:<path>``, ``duplicate-path:<path>``,
``missing-path:<path>``, ``unreadable:<name>`` and, for ``append``, ``summary-block``
(the summary holds an unpaired or repeated marker).

Exit codes: 0 success, 1 refused, 2 bad arguments (argparse).
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

CATEGORIES = (
    "touched",
    "copy",
    "byte-copy-pin",
    "wording-pin-test",
    "wording-pin-doc",
)

SCOPE_NOTE = (
    "This list is a guide for planning and implementing, not a boundary. A file outside "
    "it may be changed when the plan or the result records the file and the reason in "
    "one line (an exception); a change outside the list never halts the work by itself."
)

BEGIN = "<!-- allowed-files:begin -->"
END = "<!-- allowed-files:end -->"
HEADING = "## Allowed files (a guide, not a boundary)"
HEADER_CELLS = ["Path", "Category", "Reason"]

_UNESCAPED_PIPE = re.compile(r"(?<!\\)\|")
_SEPARATOR_CELL = re.compile(r"^:?-{3,}:?$")


@dataclass(frozen=True)
class Entry:
    path: str
    category: str
    reason: str


class ListError(Exception):
    """A refusal; ``code`` is the text printed after ``refused:``."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


def _cells(line: str) -> list[str]:
    parts = _UNESCAPED_PIPE.split(line.strip())
    if parts and not parts[0].strip():
        parts = parts[1:]
    if parts and not parts[-1].strip():
        parts = parts[:-1]
    return [part.replace("\\|", "|").strip() for part in parts]


def _is_row(line: str) -> bool:
    return line.strip().startswith("|")


def _clean_path(cell: str) -> str:
    path = cell.strip().strip("`").strip()
    return path[2:] if path.startswith("./") else path


def parse_list(text: str, root: str | os.PathLike[str] | None = None) -> list[Entry]:
    """Read the table of ``refs/allowed-files.md``; raise ``ListError`` on any refusal."""
    lines = text.splitlines()
    start = next(
        (
            i
            for i, line in enumerate(lines)
            if _is_row(line) and _cells(line) == HEADER_CELLS
        ),
        None,
    )
    if (
        start is None
        or start + 1 >= len(lines)
        or not _is_row(lines[start + 1])
        or not all(_SEPARATOR_CELL.match(c) for c in _cells(lines[start + 1]))
    ):
        raise ListError("no-table")
    entries: list[Entry] = []
    seen: set[str] = set()
    for number, raw in enumerate(lines[start + 2 :], start + 3):
        if not _is_row(raw):
            break
        cells = _cells(raw)
        if len(cells) != 3:
            raise ListError(f"bad-row:{number}")
        path = _clean_path(cells[0])
        category = cells[1].strip("`").strip()
        reason = cells[2].strip()
        if not path or path.startswith("/") or ".." in path.split("/"):
            raise ListError(f"bad-path:{path or cells[0]}")
        if category not in CATEGORIES:
            raise ListError(f"bad-category:{category}")
        if not reason:
            raise ListError(f"empty-reason:{path}")
        if path in seen:
            raise ListError(f"duplicate-path:{path}")
        seen.add(path)
        if (
            root is not None
            and category != "touched"
            and not (Path(root) / path).exists()
        ):
            raise ListError(f"missing-path:{path}")
        entries.append(Entry(path, category, reason))
    if not entries:
        raise ListError("no-table")
    return entries


def render_block(entries: list[Entry]) -> str:
    """The marked block: heading, ``SCOPE_NOTE`` and the canonical table."""
    rows = [
        "| "
        + " | ".join(
            (e.path.replace("|", "\\|"), e.category, e.reason.replace("|", "\\|"))
        )
        + " |"
        for e in entries
    ]
    lines = [
        BEGIN,
        HEADING,
        "",
        SCOPE_NOTE,
        "",
        "| Path | Category | Reason |",
        "|---|---|---|",
        *rows,
        END,
    ]
    return "\n".join(lines) + "\n"


def _block_span(lines: list[str]) -> tuple[int, int] | None:
    begins = [i for i, line in enumerate(lines) if line.rstrip("\r\n") == BEGIN]
    ends = [i for i, line in enumerate(lines) if line.rstrip("\r\n") == END]
    if not begins and not ends:
        return None
    if len(begins) != 1 or len(ends) != 1 or ends[0] < begins[0]:
        raise ListError("summary-block")
    return begins[0], ends[0]


def merge_into_summary(summary: str, entries: list[Entry]) -> str:
    """Return ``summary`` with the one marked block written (replaced in place or added)."""
    block = render_block(entries)
    lines = summary.splitlines(keepends=True)
    span = _block_span(lines)
    if span is not None:
        begin, end = span
        return "".join(lines[:begin]) + block + "".join(lines[end + 1 :])
    out = summary
    if out and not out.endswith("\n"):
        out += "\n"
    if out.strip():
        out += "\n"
    return out + block


def _read(path: str) -> str:
    try:
        return Path(path).read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise ListError(f"unreadable:{Path(path).name}") from exc


def _atomic_write(path: Path, text: str) -> None:
    handle, temp = tempfile.mkstemp(
        dir=path.parent, prefix=f".{path.name}.", suffix=".tmp"
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
            stream.write(text)
        shutil.copymode(path, temp)  # mkstemp made it owner-only
        os.replace(temp, path)
    except BaseException:
        Path(temp).unlink(missing_ok=True)
        raise


def cmd_check(args: argparse.Namespace) -> int:
    entries = parse_list(_read(args.list), args.root)
    print(f"ok entries={len(entries)}")
    return 0


def cmd_append(args: argparse.Namespace) -> int:
    entries = parse_list(_read(args.list), args.root)
    target = Path(args.to)
    _atomic_write(target, merge_into_summary(_read(args.to), entries))
    print(f"appended entries={len(entries)}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0], allow_abbrev=False
    )
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="parse the finder's table", allow_abbrev=False)
    check.add_argument("--list", required=True, help="file that holds the table")
    check.add_argument(
        "--root", help="repository root; a missing non-touched path is refused"
    )
    check.set_defaults(func=cmd_check)
    append = sub.add_parser(
        "append", help="write the table into issue-summary.md", allow_abbrev=False
    )
    append.add_argument("--list", required=True, help="file that holds the table")
    append.add_argument(
        "--to", required=True, help="the summary that receives the block"
    )
    append.add_argument(
        "--root", help="repository root; same check as the check command"
    )
    append.set_defaults(func=cmd_append)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(sys.argv[1:] if argv is None else argv)
    try:
        return args.func(args)
    except ListError as exc:
        print(f"refused:{exc.code}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
