"""The only TSV reader and writer (design section 8 "Library modules", REQ 8.4).

Every run-folder TSV has a header row and a schema in data/tsv-schemas.json. A file is read and written only through
that schema: the header must equal the schema's columns (a file made before a column of the schema's `added` list existed may lack
that column, and `lacked` names it), every row must have exactly those columns, and a closed column accepts only its listed
values. No other code opens a TSV.
"""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path

_SCHEMAS = Path(__file__).resolve().parents[2] / "data" / "tsv-schemas.json"
with open(_SCHEMAS, encoding="utf-8") as _fh:
    SCHEMAS: dict = json.load(_fh)["schemas"]


class TablesError(Exception):
    def __init__(self, message: str):
        self.message = message
        self.exit_code = 1
        super().__init__(message)


def schema(name: str) -> dict:
    """The schema of a TSV by file name (`selection.tsv`) or by run-relative path (`plan/selection.tsv`)."""
    base = os.path.basename(name)
    if base not in SCHEMAS:
        raise TablesError(f"no schema for {name}")
    return SCHEMAS[base]


def _cell(value, column: str) -> str:
    text = "" if value is None else str(value)
    if "\t" in text or "\n" in text or "\r" in text:
        raise TablesError(f"column {column}: a value holds a tab or a line break")
    return text


def check_row(name: str, row: dict) -> dict:
    """Return the row as strings, in schema order; refuse a missing or unknown column or a value outside a closed list."""
    sc = schema(name)
    cols = sc["columns"]
    for k in row:
        if k not in cols:
            raise TablesError(f"{os.path.basename(name)}: unknown column {k}")
    out = {}
    for c in cols:
        if c not in row:
            raise TablesError(f"{os.path.basename(name)}: column {c} is missing")
        text = _cell(row[c], c)
        closed = sc["closed"].get(c)
        if closed is not None and text not in closed:
            raise TablesError(
                f"{os.path.basename(name)}: column {c}: {text!r} is not one of {closed}"
            )
        out[c] = text
    return out


def read(path: str | os.PathLike, name: str | None = None) -> list[dict]:
    p = Path(path)
    sc = schema(name or p.name)
    lines = p.read_text(encoding="utf-8").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if not lines:
        raise TablesError(f"{p.name}: the file is empty (no header row)")
    header = lines[0].split("\t")
    # A file made before a column was added (the schema's `added` list) has the header without it: it is read with that column empty,
    # and the next write gives it the full header. Any other header is refused.
    added = sc.get("added", [])
    expected = [c for c in sc["columns"] if c not in added or c in header]
    if header != expected:
        raise TablesError(
            f"{p.name}: the header differs from the schema: {header} against {sc['columns']}"
        )
    rows = []
    for n, line in enumerate(lines[1:], 2):
        cells = line.split("\t")
        if len(cells) != len(header):
            raise TablesError(
                f"{p.name} line {n}: {len(cells)} columns, expected {len(header)}"
            )
        have = dict(zip(header, cells))
        row = {c: have.get(c, "") for c in sc["columns"]}
        check_row(name or p.name, row)
        rows.append(row)
    return rows


def lacked(path: str | os.PathLike, name: str | None = None) -> list[str]:
    """The columns of the schema's `added` list that the header of this file lacks, in schema order (a file made before they existed).
    `read` fills such a column with an empty value, so a caller that must tell "empty" from "the file did not have it" asks here.
    Reads only the first line; a file that does not exist lacks nothing."""
    p = Path(path)
    if not p.is_file():
        return []
    with p.open(encoding="utf-8") as fh:
        header = fh.readline().rstrip("\n").split("\t")
    return [c for c in schema(name or p.name).get("added", []) if c not in header]


def _text(sc: dict, rows: list[dict]) -> str:
    out = ["\t".join(sc["columns"])]
    for r in rows:
        out.append("\t".join(r[c] for c in sc["columns"]))
    return "\n".join(out) + "\n"


def render(name: str, rows: list[dict]) -> str:
    """The text `write` would put in a file of this schema, rows checked; nothing is written."""
    return _text(schema(name), [check_row(name, r) for r in rows])


def write(path: str | os.PathLike, rows: list[dict], name: str | None = None) -> bool:
    """Write the whole file atomically. Returns False and touches nothing when the bytes would not change."""
    p = Path(path)
    sc = schema(name or p.name)
    checked = [check_row(name or p.name, r) for r in rows]
    data = _text(sc, checked)
    if p.exists() and p.read_text(encoding="utf-8") == data:
        return False
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=p.parent, prefix=".tmp-", suffix=".tsv")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(data)
        os.replace(tmp, p)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    return True


def append(path: str | os.PathLike, row: dict, name: str | None = None) -> None:
    """Append one row to an append-only file; the file is created with its header when absent."""
    p = Path(path)
    sc = schema(name or p.name)
    checked = check_row(name or p.name, row)
    if not p.exists():
        write(p, [checked], name)
        return
    existing = read(p, name)  # refuses a file whose header or rows are wrong
    del existing
    with open(p, "a", encoding="utf-8") as fh:
        fh.write("\t".join(checked[c] for c in sc["columns"]) + "\n")
