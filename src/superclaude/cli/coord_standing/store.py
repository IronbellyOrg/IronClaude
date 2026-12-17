"""The files of ``superclaude coordinator-standing`` (issue 1399, Task 1).

Three small files per project live in one state directory (default ``${HOME}/.aidev/coordinator-ensure``):

* ``standing-<repo>.record.json``: the standing record (session id, who started it, when);
* ``standing-<repo>.marker``: the creation marker. It is made with an exclusive create, so exactly one
  caller wins, and only a person removes it (``clear --marker``);
* ``standing-<repo>.state.json``: ``waiting_since`` and ``last_alert``, the only state of the alert step.

A record, marker or state file that cannot be read raises ``StandingStateError``; the decision code maps
it to the answer ``unknown``. The readers write nothing. A repo name that could leave the state directory
raises ``StandingUsageError`` (a refused argument).
"""

from __future__ import annotations

import json
import os
import re
import stat
from datetime import datetime
from pathlib import Path

from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
from superclaude.cli.engine.state import private_umask, write_atomic

RECORD_SCHEMA = "coordinator-standing-record/1"
STATE_SCHEMA = "coordinator-standing-state/1"
_REPO_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")


class StandingStateError(Exception):
    """A record, marker or state file (or the folder that holds them) is unreadable, corrupt or not writable."""


class StandingWriteError(StandingStateError):
    """A write, create or remove failed: the state folder is not writable. The commands answer exit 3 with no answer."""


class StandingUsageError(ValueError):
    """A refused argument, for example a repo name that is not a plain name."""


def default_state_dir() -> Path:
    """``${HOME}/.aidev/coordinator-ensure``."""
    return Path.home() / ".aidev" / "coordinator-ensure"


def _dir(state_dir: str | os.PathLike | None) -> Path:
    return Path(state_dir) if state_dir else default_state_dir()


def _name(repo: str) -> str:
    if not isinstance(repo, str) or _REPO_RE.fullmatch(repo) is None:
        raise StandingUsageError(f"not a plain repo name: {repo!r}")
    return repo


def record_path(repo: str, state_dir: str | os.PathLike | None = None) -> Path:
    return _dir(state_dir) / f"standing-{_name(repo)}.record.json"


def marker_path(repo: str, state_dir: str | os.PathLike | None = None) -> Path:
    return _dir(state_dir) / f"standing-{_name(repo)}.marker"


def state_path(repo: str, state_dir: str | os.PathLike | None = None) -> Path:
    return _dir(state_dir) / f"standing-{_name(repo)}.state.json"


def _read_json(path: Path) -> dict | None:
    """The JSON object in ``path``; None when the file does not exist; the typed error for anything else."""
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    except (OSError, UnicodeDecodeError) as exc:
        raise StandingStateError(
            f"{path.name} is unreadable ({type(exc).__name__})"
        ) from exc
    try:
        data = json.loads(text)
    except (ValueError, RecursionError) as exc:
        raise StandingStateError(f"{path.name} is not JSON") from exc
    if not isinstance(data, dict):
        raise StandingStateError(f"{path.name} is not a JSON object")
    return data


def _write(path: Path, data: dict) -> None:
    try:
        with private_umask():
            write_atomic(path, data)
    except OSError as exc:
        raise StandingWriteError(
            f"{path.name} could not be written ({type(exc).__name__})"
        ) from exc


# --- the standing record ---------------------------------------------------------------------


def read_record(repo: str, state_dir: str | os.PathLike | None = None) -> dict | None:
    """The standing record (``session_id``, ``started_by``, ``recorded_at``), or None when there is none."""
    path = record_path(repo, state_dir)
    data = _read_json(path)
    if data is None:
        return None
    if data.get("schema") != RECORD_SCHEMA:
        raise StandingStateError(f"{path.name} has an unknown schema")
    for key in ("session_id", "started_by"):
        if not isinstance(data.get(key), str) or not data[key]:
            raise StandingStateError(f"{path.name}: {key} is missing or not a string")
    if parse_time(data.get("recorded_at")) is None:
        raise StandingStateError(f"{path.name}: recorded_at is not a time")
    return data


def write_record(
    repo: str,
    session_id: str,
    started_by: str,
    state_dir: str | os.PathLike | None = None,
    now: datetime | None = None,
) -> dict:
    """Write the standing record atomically (file 0o600) and return it."""
    if not isinstance(session_id, str) or not session_id.strip():
        raise StandingUsageError("session id is empty")
    data = {
        "schema": RECORD_SCHEMA,
        "session_id": session_id.strip(),
        "started_by": started_by,
        "recorded_at": iso_utc(now or utc_now()),
    }
    _write(record_path(repo, state_dir), data)
    return data


def remove_record(repo: str, state_dir: str | os.PathLike | None = None) -> bool:
    """Remove only the record. True when a file was removed."""
    return _remove(record_path(repo, state_dir))


# --- the creation marker ---------------------------------------------------------------------


def marker_spent(repo: str, state_dir: str | os.PathLike | None = None) -> bool:
    """True when the creation marker exists. An unreadable folder or a marker that is not a plain file raises."""
    path = marker_path(repo, state_dir)
    try:
        mode = os.lstat(path).st_mode
    except FileNotFoundError:
        return False
    except OSError as exc:
        raise StandingStateError(
            f"{path.name} cannot be checked ({type(exc).__name__})"
        ) from exc
    if not stat.S_ISREG(mode):
        raise StandingStateError(f"{path.name} is not a plain file")
    return True


def try_create_marker(
    repo: str, state_dir: str | os.PathLike | None = None, now: datetime | None = None
) -> bool:
    """Create the marker with ``O_CREAT | O_EXCL``. True when this call wrote it, False when it was already spent."""
    path = marker_path(repo, state_dir)
    try:
        with private_umask():
            path.parent.mkdir(parents=True, exist_ok=True)
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        return False
    except OSError as exc:
        raise StandingWriteError(
            f"{path.name} could not be created ({type(exc).__name__})"
        ) from exc
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(iso_utc(now or utc_now()) + "\n")
    except (
        OSError
    ) as exc:  # the marker exists (it is spent) even if its time could not be written
        raise StandingWriteError(
            f"{path.name} could not be written ({type(exc).__name__})"
        ) from exc
    return True


def remove_marker(repo: str, state_dir: str | os.PathLike | None = None) -> bool:
    """Remove only the marker. True when a file was removed."""
    return _remove(marker_path(repo, state_dir))


def _remove(path: Path) -> bool:
    try:
        path.unlink()
    except FileNotFoundError:
        return False
    except OSError as exc:
        raise StandingWriteError(
            f"{path.name} could not be removed ({type(exc).__name__})"
        ) from exc
    return True


# --- the waiting state ------------------------------------------------------------------------


def read_times(
    repo: str, state_dir: str | os.PathLike | None = None
) -> tuple[datetime | None, datetime | None]:
    """``(waiting_since, last_alert)`` as aware datetimes; ``(None, None)`` when there is no state file."""
    path = state_path(repo, state_dir)
    data = _read_json(path)
    if data is None:
        return None, None
    if data.get("schema") != STATE_SCHEMA:
        raise StandingStateError(f"{path.name} has an unknown schema")
    found: list[datetime | None] = []
    for key in ("waiting_since", "last_alert"):
        value = data.get(key)
        if value is None:
            found.append(None)
            continue
        parsed = parse_time(value)
        if parsed is None:
            raise StandingStateError(f"{path.name}: {key} is neither null nor a time")
        found.append(parsed)
    return found[0], found[1]


def write_times(
    repo: str,
    waiting_since: datetime | None,
    last_alert: datetime | None,
    state_dir: str | os.PathLike | None = None,
) -> None:
    """Write ``waiting_since`` and ``last_alert`` atomically (file 0o600); None is written as null."""
    data = {
        "schema": STATE_SCHEMA,
        "waiting_since": iso_utc(waiting_since) if waiting_since else None,
        "last_alert": iso_utc(last_alert) if last_alert else None,
    }
    _write(state_path(repo, state_dir), data)
