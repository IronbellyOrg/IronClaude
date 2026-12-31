"""Current score evidence for every current row of the tier page's table 2a.

For review after an edition change. It reads; it changes no tier, score or hold.
"""

from __future__ import annotations

import re
from collections.abc import Callable

from superclaude.cli.model_policy import lookup, policy

SCHEMA = "model-edition-refresh/1"
_MARKER = re.compile(r"\s*\[([a-z0-9]+)\]")
_EFFORT = re.compile(r"\s*\((max|xhigh|high|medium|low|minimal)\)$", re.IGNORECASE)
_PAGE_LINK = re.compile(re.escape(lookup.PAGE_BASE) + r"([a-z0-9-]+)")
_STATUSES = (
    ("**Tier", "placed"),
    ("Candidate", "candidate"),
    ("Excluded", "excluded"),
    ("Removed", "removed"),
)


def _footnotes(text: str) -> dict[str, set[str]]:
    """The model page addresses each ``- **[x]**`` footnote block names."""
    blocks = re.findall(r"^- \*\*\[([a-z0-9]+)\]\*\*(.*(?:\n  .*)*)", text, re.M)
    return {marker: set(_PAGE_LINK.findall(body)) for marker, body in blocks}


def _status(cell: str) -> str:
    for prefix, status in _STATUSES:
        if cell.startswith(prefix):
            return status
    raise policy.TierPageError(f"unknown row status: {cell}")


def _link(entry: dict | None, markers: list[str], base: str, notes: dict) -> tuple:
    """The page address part and where it came from."""
    if entry:
        return entry["slug"], "published"
    named = set().union(*(notes.get(marker, set()) for marker in markers))
    if len(named) == 1:
        return named.pop(), "footnote"
    return re.sub(r"[\s.]+", "-", base.lower()), "derived"


def _row(cells: list[str], edition: str, notes: dict, read_page: Callable) -> dict:
    name = _MARKER.sub("", cells[0]).strip()
    named_effort = _EFFORT.search(name)
    base = _EFFORT.sub("", name)
    entry = next((e for e in lookup.ADDRESSES if e["name"] == base), None)
    slug, source = _link(entry, _MARKER.findall(cells[0]), base, notes)
    looked = {
        "outcome": "unreadable",
        "link": lookup.PAGE_BASE + slug,
        "link_source": source,
        "note": "",
    }
    row = {
        "name": name,
        "model_id": entry["model_id"] if entry else None,
        "status": _status(cells[2]),
        "row_edition": edition,
        "lookup": looked,
        "edition": None,
        "effort": None,
        "scores": None,
        "price_per_million": None,
        "context_window_tokens": None,
    }
    try:
        if not re.fullmatch(r"[a-z0-9-]+", slug):
            raise lookup.LookupFailed("the name cannot be a page address")
        page = read_page(slug)
    except lookup.LookupFailed as exc:
        looked["note"] = str(exc)
        return row
    values, notes_on_row = page.default, []
    if named_effort:
        wanted = named_effort[1].lower()
        found = [e for k, e in page.by_effort.items() if k.lower() == wanted]
        if found:
            values = found[0]
        else:
            notes_on_row.append(f"no {wanted} entry; the page's own effort was read")
    # What the chosen effort does not publish may still be published for the page.
    price = dict(values.price_per_million)
    for key, value in price.items():
        if value == "n/a" and page.default.price_per_million[key] != "n/a":
            price[key] = page.default.price_per_million[key]
            notes_on_row.append(f"{key} price from the page's own effort")
    window = values.context_window_tokens
    if window == "n/a" and policy._window(page) != "n/a":
        window = policy._window(page)
        notes_on_row.append("context window from another effort")
    looked.update(outcome="read", note="; ".join(notes_on_row))
    row.update(
        edition=page.edition,
        effort=values.effort,
        scores=values.scores,
        price_per_million=price,
        context_window_tokens=window,
    )
    return row


def build(text: str, read_page: Callable[[str], lookup.ModelPage], read: str) -> dict:
    """The ``model-edition-refresh/1`` document for the tier page ``text``.

    ``read_page`` takes a page address part and raises ``LookupFailed``.
    """
    table = policy._section(text, "### 2a.")
    heading = re.search(r"v(\d+(?:\.\d+)*)", table[0]) if table else None
    notes = _footnotes(text)
    rows, historical = [], []
    for cells in policy._rows(table):
        if len(cells) < 4:
            raise policy.TierPageError(f"unreadable score row: {cells}")
        mark = re.search(r"\(v(\d+(?:\.\d+)*)\)", cells[3])
        found = mark or heading
        if not found:
            raise policy.TierPageError(f"no index edition for row {cells[0]}")
        edition = f"v{found[1]}"
        if _status(cells[2]) == "removed":
            name = _MARKER.sub("", cells[0]).strip()
            historical.append({"name": name, "row_edition": edition})
        else:
            rows.append(_row(cells, edition, notes, read_page))
    if not rows:
        raise policy.TierPageError("no current score row")
    editions = sorted({row["edition"] for row in rows if row["edition"]})
    return {
        "schema": SCHEMA,
        "parent": policy.PARENT,
        "read": read,
        "table_editions": sorted({row["row_edition"] for row in rows}),
        "page_editions": editions,
        "rows": rows,
        "historical": historical,
        "complete": len(editions) == 1
        and all(row["lookup"]["outcome"] == "read" for row in rows),
    }
