"""The action journal `apply-journal.tsv` (design section 11): one row for every state change of every write action, never rewritten.

This module is the only writer of the file. An `intent` row goes in before each call; the row that settles the action follows it
(`verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed` or `left-alone`). A journal that ends on an `intent`
row is an interrupted run: `open_intents` names those actions so `apply` can read them again. Standard library only.
"""

from __future__ import annotations

from datetime import datetime

from . import render, state, tables

NAME = "apply-journal.tsv"
KEYS = ("action id", "story key", "kind", "state")
OPTIONAL = ("observed before", "desired", "observed after", "detail")


def rows(run: state.Run) -> list[dict]:
    p = run.p(NAME)
    return tables.read(p, NAME) if p.is_file() else []


def append(run: state.Run, row: dict, now: datetime | None = None) -> dict:
    """Add one row at the end and return it as written.

    The caller gives the action id, story key, kind and state, and may give the observed before, desired and observed after values
    and a detail. The row's number and time are set here. The three values keep their real text but may hold no tab or line break
    (`tables.TablesError` otherwise). `detail` may carry text from GitHub (an error line, a login, a title), so it goes through
    `render.untrusted_title` (at most 300 characters).
    """
    unknown = [k for k in row if k not in KEYS + OPTIONAL]
    if unknown:
        raise tables.TablesError(f"{NAME}: unknown column {unknown[0]}")
    missing = [k for k in KEYS if k not in row]
    if missing:
        raise tables.TablesError(f"{NAME}: column {missing[0]} is missing")
    out = {k: row.get(k, "") for k in KEYS + OPTIONAL}
    out["detail"] = render.untrusted_title(out["detail"], 300)
    out["seq"] = str(len(rows(run)) + 1)
    out["time"] = state.iso(now or state.utc_now())
    tables.append(run.p(NAME), out, NAME)
    return out


def _each_row(run: state.Run):
    """Every complete row of the file in order, as text; a journal without the `action id` and `state` columns gives none."""
    p = run.p(NAME)
    if not p.is_file():
        return
    lines = p.read_text(encoding="utf-8").splitlines()
    head = lines[0].split("\t") if lines else []
    if "action id" not in head or "state" not in head:
        return
    for ln in lines[1:]:
        cells = ln.split("\t")
        if len(cells) >= len(head):
            yield dict(zip(head, cells))


def last_rows(run: state.Run) -> dict[str, dict]:
    """The last row of each action id (the columns the file holds, as text), in the order the actions first appear.

    The reader needs only the `action id` and `state` columns, so a journal with fewer columns than the schema is read too."""
    last: dict[str, dict] = {}
    for row in _each_row(run):
        last[row["action id"]] = row
    return last


def ever_in(run: state.Run, states: tuple[str, ...]) -> set[str]:
    """The action ids that any row of the journal holds in one of `states`.

    A later `already-correct` or `drift` row (a repeat run that read the value again) does not take that back: an action that was once
    settled stays known as settled, whatever the rows after it say."""
    return {r["action id"] for r in _each_row(run) if r["state"] in states}


def ever_verified(run: state.Run) -> set[str]:
    """The action ids that any row of the journal holds as `verified` (an approval this skill wrote, for instance)."""
    return ever_in(run, ("verified",))


def ever_settled(run: state.Run) -> set[str]:
    """The action ids that any row of the journal holds as `verified` or `already-correct`: an earlier run settled them."""
    return ever_in(run, ("verified", "already-correct"))


def last_states(run: state.Run) -> dict[str, str]:
    """The last state of each action id, in the order the actions first appear."""
    return {a: r["state"] for a, r in last_rows(run).items()}


def open_intents(run: state.Run) -> list[str]:
    """The action ids whose last row is `intent`: a call may have been made and was never settled."""
    return [a for a, s in last_states(run).items() if s == "intent"]


def final(run: state.Run, action_id: str) -> str | None:
    """The settled state of one action, or None when it has no row or its last row is still `intent`."""
    s = last_states(run).get(action_id)
    return None if s in (None, "intent") else s
