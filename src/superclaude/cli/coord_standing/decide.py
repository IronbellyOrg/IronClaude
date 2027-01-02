"""The answer of ``superclaude coordinator-standing decide`` (issue 1399).

Parts: the matching rule (which saved session a connected terminal runs) and the identity check (does the
terminal title look like the coordinator of this repo); ``gather``, which reads every input once; and the
answer function for a connected coordinator terminal (``answer_connected``). The answer for a worktree with
no connected terminal and the waiting state are added next to them. Nothing here calls Orca, and the only
file the answer functions ever write is the standing record (first seen, or moved to a fork).
"""

from __future__ import annotations

import json
import os
import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from superclaude.cli.engine.clock import iso_utc

from . import store
from .evidence import (
    Conversation,
    TabRecord,
    Terminal,
    default_projects_dir,
    find_coordinator_worktree,
    read_conversations,
    read_tab_records,
    read_terminals,
    tab_records_for_folder,
)

ANSWERS = ("keep", "wait", "ambiguous", "unknown", "create")
# The closed set of reason codes of interface version 1. ``several-connected-terminals`` is the one the
# plan's list leaves out: two matched connected terminals and no record need a code of their own.
REASONS = (
    "standing-connected",
    "first-seen-recorded",
    "record-no-terminal",
    "unmatched-terminals",
    "marker-spent",
    "saved-evidence-blocks-create",
    "identity-check-failed",
    "no-match-for-connected-terminal",
    "worktree-missing",
    "session-id-changed",
    "unreadable-input",
    "no-prior-session",
    "several-connected-terminals",
)
SCHEMA = "coordinator-standing/1"


def identity_ok(title: str | None, repo: str) -> bool:
    """True when ``title`` is ``COORD-<Repo>`` or ``COORD-<Repo>-<digits>``.

    Orca shows a Claude terminal as ``<name> · Claude Code``; that exact ending is dropped, once,
    before the match. The repo part is compared case-insensitively and the rest of the title is
    anchored at both ends, so ``COORD-Ironclaude-2`` matches and ``COORD-IronClaude-tools`` and
    ``COORD-IronClaudeX`` do not.
    """
    if not isinstance(title, str):
        return False
    name = title.removesuffix(" · Claude Code")
    return re.fullmatch(rf"COORD-(?i:{re.escape(repo)})(?:-\d+)?", name) is not None


def connected_claude_terminals(
    terminals: Iterable[Terminal], worktree_id: str | None
) -> list[Terminal]:
    """Rows of the Coordinator worktree that are connected Claude terminals."""
    if not worktree_id:
        return []
    return [
        t
        for t in terminals
        if t.worktree_id == worktree_id
        and t.agent_identity == "claude"
        and t.connected is True
    ]


@dataclass(frozen=True)
class Classified:
    terminal: Terminal
    session_id: str | None  # the matched tab record's line 1; None when unmatched
    matched: bool
    no_handle: (
        bool  # the row has no ``handle`` field: the answer layer returns ``unknown``
    )
    identity: bool


def match_terminal(
    terminal: Terminal, records: Sequence[TabRecord], worktree_path: str | None
) -> tuple[str | None, bool]:
    """``(session id, no_handle)`` for one terminal.

    The terminal's session is line 1 of the tab record whose line 3 equals its handle and whose line 2
    equals the Coordinator worktree path (``worktree_path``, else the row's own ``worktreePath``). No such
    record, several records that name different sessions, or a row with no handle give ``(None, ...)``:
    the terminal is unmatched and never yields ``keep``.
    """
    if terminal.handle is None:
        return None, True
    folder = worktree_path or terminal.worktree_path
    if not folder:
        return None, False
    sessions = {
        r.session_id
        for r in records
        if r.handle == terminal.handle and r.folder == folder
    }
    return (sessions.pop() if len(sessions) == 1 else None), False


def classify(
    terminals: Iterable[Terminal],
    records: Sequence[TabRecord],
    repo: str,
    worktree_path: str | None,
) -> list[Classified]:
    """Matching rule and identity check for each terminal, in the order given."""
    out: list[Classified] = []
    for terminal in terminals:
        session, no_handle = match_terminal(terminal, records, worktree_path)
        out.append(
            Classified(
                terminal=terminal,
                session_id=session,
                matched=session is not None,
                no_handle=no_handle,
                identity=identity_ok(terminal.title, repo),
            )
        )
    return out


# --- the answer ----------------------------------------------------------------------------------


@dataclass(frozen=True)
class Answer:
    answer: str
    reason: str
    session: str | None = None
    extras: tuple[str, ...] = ()
    candidates: tuple[dict, ...] = ()
    alert: bool = False

    def as_dict(self, repo: str) -> dict:
        """The output object of ``decide`` (schema ``coordinator-standing/1``)."""
        return {
            "schema": SCHEMA,
            "repo": repo,
            "answer": self.answer,
            "session": self.session,
            "extras": list(self.extras),
            "candidates": list(self.candidates),
            "reason": self.reason,
            "alert": self.alert,
        }


def unknown(reason: str = "unreadable-input") -> Answer:
    return Answer("unknown", reason)


@dataclass(frozen=True)
class Evidence:
    """Everything the answer needs, read once by ``gather``."""

    repo: str
    worktree_path: str | None
    worktree_id: str | None
    worktree_missing: bool
    state_dir: str | os.PathLike | None
    connected: tuple[
        Terminal, ...
    ]  # connected Claude terminals of the Coordinator worktree
    tab_records: tuple[TabRecord, ...]  # tab records of the Coordinator folder
    record: dict | None
    # None: could not be read. Only the idle answer needs them; a connected coordinator never does.
    conversations: tuple[Conversation, ...] | None = None
    marker_spent: bool | None = None
    projects_dir: str | os.PathLike | None = None


def _soft(read):
    try:
        return read()
    except store.StandingStateError:
        return None


def gather(
    repo: str,
    *,
    worktree_path: str | None = None,
    worktree_id: str | None = None,
    worktree_missing: bool = False,
    terminals_json: str | os.PathLike | None = None,
    worktrees_json: str | os.PathLike | None = None,
    state_dir: str | os.PathLike | None = None,
    tab_records_dir: str | os.PathLike | None = None,
    projects_dir: str | os.PathLike | None = None,
) -> Evidence | Answer:
    """Read every input once. An unreadable input gives the answer ``unknown`` and nothing is written.

    The record, the tab records and the terminal list must be readable. The saved conversations and the
    marker are read softly (None when unreadable): only the answer for a worktree with no connected
    terminal needs them, and a connected standing session is never made ``unknown`` by them.
    """
    try:
        record = store.read_record(repo, state_dir)
        all_tabs = read_tab_records(tab_records_dir)
        path, wid, missing = worktree_path, worktree_id, worktree_missing
        if not missing and wid is None:
            if worktrees_json is None:
                return unknown()
            ref = find_coordinator_worktree(worktrees_json, repo, worktree_path)
            if ref is None:
                missing = True
            else:
                wid, path = ref.worktree_id, path or ref.path
        connected: tuple[Terminal, ...] = ()
        if not missing:
            if terminals_json is None:
                return unknown()
            connected = tuple(
                connected_claude_terminals(
                    read_terminals(terminals_json).terminals, wid
                )
            )
            if any(t.handle is None for t in connected):
                return unknown()  # a row with no handle field cannot be matched
    except store.StandingStateError:
        return unknown()
    return Evidence(
        repo=repo,
        worktree_path=path,
        worktree_id=wid,
        worktree_missing=missing,
        state_dir=state_dir,
        connected=connected,
        tab_records=tuple(tab_records_for_folder(all_tabs, repo, path)),
        record=record,
        conversations=_soft(
            lambda: tuple(read_conversations(projects_dir, repo, path))
        ),
        marker_spent=_soft(lambda: store.marker_spent(repo, state_dir)),
        projects_dir=projects_dir,
    )


def _activity(ev: Evidence, session_id: str | None) -> datetime | None:
    for c in ev.conversations or ():
        if c.session_id == session_id:
            return c.last_activity
    return None


def sorted_candidates(
    rows: Iterable[tuple[str, datetime | None, str]],
) -> tuple[dict, ...]:
    """Candidate objects ``{session_id, last_activity, label}``, newest first, unknown times last."""
    ordered = sorted(
        rows, key=lambda r: (r[1] is None, -(r[1].timestamp() if r[1] else 0.0))
    )
    return tuple(
        {
            "session_id": sid,
            "last_activity": iso_utc(when) if when else None,
            "label": label,
        }
        for sid, when, label in ordered
    )


def _forked_from(log: Path, session_id: str) -> bool:
    """True when a line in the first 1 MiB of ``log`` was copied from ``session_id`` (a fork of it).

    Only the top-level ``forkedFrom`` field counts, so text inside a message cannot claim it.
    """
    try:
        with log.open("rb") as handle:
            head = handle.read(1024 * 1024)
    except OSError:
        return False
    for line in head.split(b"\n"):
        try:
            origin = json.loads(line).get("forkedFrom")
        except (ValueError, RecursionError, AttributeError):
            continue
        if isinstance(origin, dict) and origin.get("sessionId") == session_id:
            return True
    return False


def _continues(ev: Evidence, heir: str, standing_id: str) -> bool:
    """True when ``heir`` is a fork of ``standing_id`` and was active after it (or its log is gone)."""
    if ev.conversations is None:
        return False
    log = next((c for c in ev.conversations if c.session_id == heir), None)
    if log is None:
        return False
    old = _activity(ev, standing_id)
    if old is not None and log.last_activity <= old:
        return False
    base = Path(ev.projects_dir) if ev.projects_dir else default_projects_dir()
    return _forked_from(base / log.project_folder / f"{heir}.jsonl", standing_id)


def answer_connected(ev: Evidence, now: datetime | None = None) -> Answer:
    """The answer when at least one coordinator terminal is connected.

    Order: a matched terminal that runs the record's session is ``keep``; with a record and no such
    terminal, when every terminal is matched and exactly one titled for this repo runs a newer fork of
    the recorded session, the record moves to it (``keep``), else ``wait``; with no record, an unmatched connected terminal gives ``unknown``,
    several matched ones ``ambiguous``, and one matched terminal ``ambiguous`` when its title fails the
    identity check and ``keep`` (the first-seen record is written) when it passes. Saved evidence is never
    read here: a connected coordinator always has its own saved conversation.
    """
    classified = classify(ev.connected, ev.tab_records, ev.repo, ev.worktree_path)
    matched = [c for c in classified if c.matched]
    if ev.record is not None:
        standing_id = ev.record["session_id"]
        standing = next((c for c in classified if c.session_id == standing_id), None)
        if standing is not None:
            extras = tuple(
                c.terminal.handle
                for c in classified
                if c is not standing  # type: ignore[misc]
            )
            return Answer("keep", "standing-connected", standing_id, extras)
        # An unmatched terminal may be the recorded session itself, so it blocks the move.
        if len(matched) == len(classified):
            heirs = [
                c
                for c in matched
                if c.identity and _continues(ev, c.session_id, standing_id)
            ]
            if len(heirs) == 1:
                heir = heirs[0]
                store.write_record(ev.repo, heir.session_id, "fork", ev.state_dir, now)
                extras = tuple(c.terminal.handle for c in classified if c is not heir)
                return Answer("keep", "standing-connected", heir.session_id, extras)
        if matched:
            return Answer("wait", "session-id-changed")
        return Answer("wait", "unmatched-terminals")
    if any(not c.matched for c in classified):
        return unknown("no-match-for-connected-terminal")
    candidates = sorted_candidates(
        (
            c.session_id,
            _activity(ev, c.session_id),
            c.terminal.title or c.terminal.handle or "",
        )
        for c in matched
        if c.session_id
    )
    if len(matched) > 1:
        return Answer("ambiguous", "several-connected-terminals", candidates=candidates)
    only = matched[0]
    if not only.identity:
        return Answer("ambiguous", "identity-check-failed", candidates=candidates)
    store.write_record(ev.repo, only.session_id, "first-seen", ev.state_dir, now)
    return Answer("keep", "first-seen-recorded", only.session_id)


def _saved_evidence_candidates(ev: Evidence) -> tuple[dict, ...]:
    """One candidate per saved session of the Coordinator folder: its conversation, its tab record, or both."""
    labels: dict[str, set[str]] = {}
    when: dict[str, datetime | None] = {}
    for c in ev.conversations or ():
        labels.setdefault(c.session_id, set()).add("saved conversation")
        when[c.session_id] = c.last_activity
    for r in ev.tab_records:
        labels.setdefault(r.session_id, set()).add("tab record")
        when.setdefault(r.session_id, None)
    return sorted_candidates(
        (sid, when[sid], " + ".join(sorted(kinds))) for sid, kinds in labels.items()
    )


def answer_idle(ev: Evidence) -> Answer:
    """The answer when no coordinator terminal is connected, or the Coordinator worktree is missing.

    It writes nothing. In order: a record with a missing worktree is ``wait`` (``worktree-missing``); a record
    with nothing connected is ``wait`` (``record-no-terminal``); a spent marker is ``wait`` (``marker-spent``),
    before any saved-evidence answer; saved evidence for the Coordinator folder is ``ambiguous``
    (``saved-evidence-blocks-create``) and never ``create``; otherwise ``create``. A marker or saved
    conversations that could not be read give ``unknown``, because ``create`` must never rest on a guess.
    """
    if ev.record is not None:
        if ev.worktree_missing:
            return Answer("wait", "worktree-missing")
        return Answer("wait", "record-no-terminal")
    if ev.marker_spent is None:
        return unknown()
    if ev.marker_spent:
        return Answer("wait", "marker-spent")
    if ev.conversations is None:
        return unknown()
    if ev.conversations or ev.tab_records:
        return Answer(
            "ambiguous",
            "saved-evidence-blocks-create",
            candidates=_saved_evidence_candidates(ev),
        )
    return Answer("create", "no-prior-session")


def answer(repo: str, *, now: datetime | None = None, **inputs) -> Answer:
    """The whole answer: ``gather`` the inputs, then the connected or the idle rules.

    ``inputs`` are the keyword arguments of ``gather``. The alert step (``waiting``) is separate and is
    not called here.
    """
    ev = gather(repo, **inputs)
    if isinstance(ev, Answer):
        return ev
    return answer_connected(ev, now) if ev.connected else answer_idle(ev)
