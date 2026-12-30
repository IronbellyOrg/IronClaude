"""`review decide legend`: each record's own legend, checked word for word (spec section 3).

`legend-map.json` in the run folder holds what the collector read:
`{"records": [{"record": path, "digest": sha256, "entries": [{"state_word", "legend_line",
"label"}]}]}`. A row counts only when its line is in the record as written, the line names the
state word, and the label is one of the seven. Every other state word is Unverified.

Exit 0: every row holds. Exit 20: a row is rejected. Exit 2: the input cannot be read.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

from superclaude.cli.engine.digest import sha256_hex
from superclaude.cli.review import findings

LABELS = (
    "Owner answer",
    "Owner ruling",
    "Owner direction",
    "Agent-accepted default",
    "Agent triage",
    "Inference",
    "Unverified",
)
OWNER_LABELS = LABELS[:3]  # only these may establish "decided"
UNVERIFIED = "Unverified"
MAP_FILE = "legend-map.json"


class BadInput(Exception):
    pass


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise BadInput(f"cannot read {path}: {exc}") from None


def in_folder(run_dir: Path, name: str) -> Path:
    """A path a run file names, absolute or relative to the run folder."""
    path = Path(name)
    return (path if path.is_absolute() else run_dir / path).resolve()


def check_legend(data: Any, run_dir: Path) -> tuple[dict[Path, dict[str, str]], list]:
    """`({record: {state word: label}}, rejected rows with their reason)`."""
    records = data.get("records") if isinstance(data, dict) else None
    if not isinstance(records, list):
        raise BadInput(f"{MAP_FILE} has no `records` list")
    maps: dict[Path, dict[str, str]] = {}
    rejected: list[str] = []
    for record in records:
        try:
            path = in_folder(run_dir, record["record"])
            raw = path.read_bytes()
            rows = list(record["entries"])
        except (KeyError, TypeError, OSError):
            rejected.append(f"a record cannot be read: {record!r:.200}")
            continue
        if record.get("digest") != sha256_hex(raw):
            rejected.append(f"{path}: the record changed since it was mapped")
            continue
        lines = raw.decode("utf-8", errors="replace").splitlines()
        words = maps.setdefault(path, {})
        for row in rows:
            got = row if isinstance(row, dict) else {}
            word, quote, label = (
                got.get(k) for k in ("state_word", "legend_line", "label")
            )
            if not all(isinstance(v, str) and v.strip() for v in (word, quote, label)):
                rejected.append(f"{path}: a row is incomplete")
            elif label not in LABELS:
                rejected.append(f"{path}: {word}: {label!r} is not a label")
            elif quote.strip().startswith("|") or quote.strip() not in (
                line.strip() for line in lines
            ):  # a fragment or a table row is data, not the record's legend
                rejected.append(f"{path}: {word}: the legend line is not a whole line")
            elif not holds(quote, word):
                rejected.append(f"{path}: {word}: the legend line does not name it")
            elif words.setdefault(word, label) != label:
                words[word] = UNVERIFIED
                rejected.append(f"{path}: {word}: mapped twice with two labels")
    return maps, rejected


def holds(text: str, quote: str) -> bool:
    """`quote` is in `text`: the same words in the same order, any spacing, never part of a word
    (`allowed` is not in `disallowed` or `not-allowed`)."""
    needle = re.escape(findings.flat(quote))
    pattern = rf"(?<!\w)(?<!\w['’-]){needle}(?!\w)(?!['’-]\w)"
    return bool(needle) and re.search(pattern, findings.flat(text)) is not None


_HEAD = r"[\W_]*(?:[A-Za-z]*\d[\w.]*[\W_]+){0,4}"  # list marker, item id, date
_DELIMITER = re.compile(r"^\s*\|?(\s*:?-+:?\s*\|)+\s*(:?-+:?\s*)?$")
_LIST = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
_HEADING = re.compile(r"^\s*#{1,6}\s")
_STRUCK = re.compile(r"~~.*?~~")


def leads(text: str, word: str) -> bool:
    """The text opens with the state word, after an optional list marker, item id or date.
    Struck-through words are superseded and do not count."""
    needle = re.escape(findings.flat(word))
    pattern = rf"{_HEAD}{needle}(?!\w)(?!['’-]\w)"
    stands = findings.flat(_STRUCK.sub(" ", text))
    return bool(needle) and re.match(pattern, stands) is not None


def _cells(line: str) -> list[str]:
    return [c.strip(" *`") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def record_entries(text: str, words: dict[str, str]) -> list[tuple[int, int, str, str]]:
    """The entries of a record as `(first line, last line, text, state text)`.

    A state is read only from a table row, list item, paragraph or heading that starts in the
    first column: a table row's from its State (or Status) cell only, a list item's or
    paragraph's (wrapped lines joined) where it opens. Indented or quoted text belongs to
    something else and gets no state; such a quotation can still be kept as Unverified. The
    state text is also empty when it cannot be told."""
    lines = text.splitlines()
    out: list[tuple[int, int, str, str]] = []
    first, parts, unclear = 0, [], False

    def close() -> None:
        nonlocal parts, unclear
        if parts:
            state = "" if unclear else parts[0]
            out.append((first, first + len(parts) - 1, " ".join(parts), state))
        parts, unclear = [], False

    i = 0
    while i < len(lines):
        line = lines[i]
        own = bool(line) and not line[0].isspace() and line[0] not in ">|"
        if "|" in line and i + 1 < len(lines) and _DELIMITER.match(lines[i + 1]):
            # straight after a list item or a quote, the table is that entry's own text
            inside = bool(parts) and (unclear or bool(_LIST.match(parts[0])))
            close()
            header = [c.lower() for c in _cells(line)]
            column = next(
                (k for k, c in enumerate(header) if c in ("state", "status")), None
            )
            readable = line.startswith("|") and not inside and column is not None
            i += 2
            while i < len(lines) and lines[i].strip():
                cells = _cells(lines[i])
                state = ""
                if readable and lines[i].startswith("|") and len(cells) == len(header):
                    state = cells[column]
                if len({words[w] for w in words if holds(state, w)}) > 1:
                    state = ""
                out.append((i + 1, i + 1, lines[i], state))
                i += 1
            continue
        if not line.strip():
            close()
        elif _HEADING.match(line):
            close()
            out.append((i + 1, i + 1, line, line if own else ""))
        elif _LIST.match(line) or not parts or line.lstrip()[0] in ">|":
            close()
            first, parts, unclear = i + 1, [line], not own
        else:
            # a wrapped line that opens with a state word could be read as a new entry
            unclear = unclear or any(leads(line, w) for w in words)
            parts.append(line)
        i += 1
    close()
    return out


def label_of(maps: dict[Path, dict[str, str]], record: Path, word: Any) -> str:
    return maps.get(record, {}).get(word, UNVERIFIED)


def legend_main(args: list[str]) -> None:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide legend", allow_abbrev=False
    )
    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
    ns = parser.parse_args(args)
    try:
        maps, rejected = check_legend(read_json(ns.dir / MAP_FILE), ns.dir)
    except BadInput as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
    for reason in rejected:
        print(f"rejected: {reason}", file=sys.stderr)
    print(json.dumps({"records": len(maps), "rejected": len(rejected)}))
    sys.exit(20 if rejected else 0)
