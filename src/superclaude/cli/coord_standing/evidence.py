"""Read-only evidence readers of ``superclaude coordinator-standing`` (issue 1399, Task 2).

Three readers, none of which writes anything:

* the ccsession tab records under ``${XDG_STATE_HOME:-~/.local/state}/ccsession/orca-tabs/``: one file per
  Orca tab, line 1 the session id, line 2 the worktree folder, line 3 the terminal handle (``term_...``).
  The format is written by ``src/superclaude/skills/ccsession-tag/ccsession`` (``orca_tab_session``);
* the saved conversations of the Coordinator folder: ``<projects dir>/<folder name>/<session id>.jsonl``;
* the reply files of ``orca terminal list --json`` and ``orca worktree list --json``. Field names, as
  ``skills/sc-issue-protocol/scripts/orca_worktree.py`` (``handle``) and
  ``docs/designs/peer-coordinator-discovery-check.md`` (``agentIdentity``, ``connected``, ``title``,
  ``worktreeId``, ``worktreePath``; worktree rows ``repoId``, ``displayName``, ``path``) read them.

An unreadable file or folder and a malformed reply raise ``StandingStateError`` (the answer layer maps it
to ``unknown``). A terminal row with no ``handle`` field is not an error: its ``handle`` is None and the
list reports it in ``missing_handle``.
"""

from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from .store import StandingStateError

TABS_SUBPATH = Path("ccsession") / "orca-tabs"


# --- tab records -----------------------------------------------------------------------------


@dataclass(frozen=True)
class TabRecord:
    path: Path
    session_id: str
    folder: str
    handle: str | None


def default_tab_records_dir() -> Path:
    state = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
    return Path(state) / TABS_SUBPATH


def read_tab_records(tab_dir: str | os.PathLike | None = None) -> list[TabRecord]:
    """Every tab record of the folder (dot files skipped). A missing folder gives an empty list.

    A file with fewer than two lines holds no session or folder and is skipped; a missing line 3 gives
    ``handle=None``. A folder or file that cannot be read raises ``StandingStateError``.
    """
    folder = Path(tab_dir) if tab_dir else default_tab_records_dir()
    try:
        names = sorted(p for p in folder.iterdir() if not p.name.startswith("."))
    except FileNotFoundError:
        return []
    except OSError as exc:
        raise StandingStateError(
            f"tab records folder is unreadable ({type(exc).__name__})"
        ) from exc
    records: list[TabRecord] = []
    for path in names:
        try:
            if not path.is_file():
                continue
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError) as exc:
            raise StandingStateError(
                f"tab record {path.name} is unreadable ({type(exc).__name__})"
            ) from exc
        if len(lines) < 2 or not lines[0].strip() or not lines[1].strip():
            continue
        handle = lines[2].strip() if len(lines) > 2 and lines[2].strip() else None
        records.append(TabRecord(path, lines[0].strip(), lines[1].strip(), handle))
    return records


def tab_records_for_folder(
    records: list[TabRecord], repo: str, worktree_path: str | None
) -> list[TabRecord]:
    """The records of the Coordinator folder: line 2 equals ``worktree_path``, else ends in ``/<repo>/Coordinator``."""
    if worktree_path:
        return [r for r in records if r.folder == worktree_path]
    suffix = f"/{repo}/Coordinator"
    return [r for r in records if r.folder.endswith(suffix)]


# --- saved conversations ---------------------------------------------------------------------


@dataclass(frozen=True)
class Conversation:
    session_id: str
    last_activity: datetime
    project_folder: str


def default_projects_dir() -> Path:
    return Path.home() / ".claude" / "projects"


def project_folder_names(worktree_path: str) -> set[str]:
    """The folder names a worktree path can have: ``/`` as ``-``, and every other non-alphanumeric character as ``-``."""
    return {
        worktree_path.replace("/", "-"),
        re.sub(r"[^A-Za-z0-9-]", "-", worktree_path),
    }


def read_conversations(
    projects_dir: str | os.PathLike | None,
    repo: str,
    worktree_path: str | None = None,
) -> list[Conversation]:
    """Saved conversations of the Coordinator folder, newest first.

    With ``worktree_path`` only the folders named for that path match. Without it a folder matches when its
    name is ``<anything>-<repo>-Coordinator`` or continues with ``-<more>`` (``IronClaude`` does not match
    ``IronClaudeTools``). A missing projects folder gives an empty list; an unreadable one raises.
    """
    base = Path(projects_dir) if projects_dir else default_projects_dir()
    try:
        folders = sorted(p for p in base.iterdir() if p.is_dir())
    except FileNotFoundError:
        return []
    except OSError as exc:
        raise StandingStateError(
            f"projects folder is unreadable ({type(exc).__name__})"
        ) from exc
    if worktree_path:
        wanted = project_folder_names(worktree_path)
        matched = [p for p in folders if p.name in wanted]
    else:
        pattern = re.compile(rf"(?:.*-)?{re.escape(repo)}-Coordinator(?:-.*)?")
        matched = [p for p in folders if pattern.fullmatch(p.name)]
    found: list[Conversation] = []
    for folder in matched:
        try:
            for item in folder.iterdir():
                if item.suffix != ".jsonl" or not item.is_file():
                    continue
                mtime = datetime.fromtimestamp(item.stat().st_mtime, tz=timezone.utc)
                found.append(Conversation(item.stem, mtime, folder.name))
        except OSError as exc:
            raise StandingStateError(
                f"conversation folder {folder.name} is unreadable ({type(exc).__name__})"
            ) from exc
    found.sort(key=lambda c: c.last_activity, reverse=True)
    return found


# --- Orca reply files ------------------------------------------------------------------------


@dataclass(frozen=True)
class Terminal:
    handle: str | None
    title: str | None
    connected: bool
    agent_identity: str | None
    worktree_id: str | None
    worktree_path: str | None


@dataclass(frozen=True)
class TerminalList:
    terminals: tuple[Terminal, ...]
    missing_handle: tuple[int, ...]  # indexes of rows with no ``handle`` field


def _load_reply(path: str | os.PathLike, key: str) -> list[dict]:
    """``result.<key>`` of an ok reply file, as a list of objects; anything else raises."""
    name = Path(path).name
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise StandingStateError(
            f"{name} is unreadable ({type(exc).__name__})"
        ) from exc
    try:
        data = json.loads(text)
    except (ValueError, RecursionError) as exc:
        raise StandingStateError(f"{name} is not JSON") from exc
    result = data.get("result") if isinstance(data, dict) else None
    rows = result.get(key) if isinstance(result, dict) else None
    if (
        not isinstance(data, dict)
        or data.get("ok") is not True
        or not isinstance(rows, list)
        or not all(isinstance(r, dict) for r in rows)
    ):
        raise StandingStateError(f"{name} is not an ok reply with result.{key}")
    if result.get("truncated") is True:
        # An incomplete listing cannot prove that a coordinator is absent (it could allow a duplicate launch).
        raise StandingStateError(f"{name} was cut short, so it cannot prove absence")
    return rows


def _text(row: dict, key: str) -> str | None:
    value = row.get(key)
    return value if isinstance(value, str) and value else None


def read_terminals(path: str | os.PathLike) -> TerminalList:
    """The terminals of an ``orca terminal list --json`` reply file."""
    rows = _load_reply(path, "terminals")
    terminals: list[Terminal] = []
    missing: list[int] = []
    for index, row in enumerate(rows):
        handle = _text(row, "handle")
        if handle is None:
            missing.append(index)
        terminals.append(
            Terminal(
                handle=handle,
                title=_text(row, "title"),
                connected=row.get("connected") is True,
                agent_identity=_text(row, "agentIdentity"),
                worktree_id=_text(row, "worktreeId"),
                worktree_path=_text(row, "worktreePath"),
            )
        )
    return TerminalList(tuple(terminals), tuple(missing))


@dataclass(frozen=True)
class WorktreeRef:
    worktree_id: str
    path: str


def find_coordinator_worktree(
    path: str | os.PathLike, repo: str, worktree_path: str | None = None
) -> WorktreeRef | None:
    """The Coordinator worktree in an ``orca worktree list --json`` reply file, or None when it is not listed.

    With ``worktree_path`` the row whose ``path`` equals it; without, the row whose ``path`` ends in
    ``/<repo>/Coordinator``. Several matching rows, or a row with neither an ``id`` nor a ``repoId`` to
    build the ``<repoId>::<path>`` id from, raise ``StandingStateError``.
    """
    rows = _load_reply(path, "worktrees")
    suffix = f"/{repo}/Coordinator"
    hits = [
        r
        for r in rows
        if isinstance(r.get("path"), str)
        and (
            r["path"] == worktree_path if worktree_path else r["path"].endswith(suffix)
        )
    ]
    if not hits:
        return None
    if len(hits) > 1:
        raise StandingStateError("several worktree rows match the Coordinator folder")
    row = hits[0]
    wid = _text(row, "id") or _text(row, "worktreeId")
    if wid is None and _text(row, "repoId"):
        wid = f"{row['repoId']}::{row['path']}"
    if wid is None:
        raise StandingStateError("the Coordinator worktree row has no id")
    return WorktreeRef(wid, row["path"])
