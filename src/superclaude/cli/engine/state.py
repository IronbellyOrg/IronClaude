"""State helpers of the sweep engine (issue 1210, Stage 1).

``LockTimeout``, ``locked`` and ``write_atomic`` were moved here from ``cli/sweep/ledger.py``; the
bodies are unchanged except that ``locked`` takes a required ``lock_name`` (the sweep's wrapper in
``ledger.py`` supplies its own). The per-module state record (``ModuleState``) and its reader and
writer are new: one ``state.json`` per module and checkout, written only by ``engine tick`` while
it holds the tick lock.
"""

from __future__ import annotations

import contextlib
import dataclasses
import hashlib
import json
import os
import re
import time
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

from .clock import iso_utc, parse_time

LOCK_TIMEOUT_SECONDS = 10


class LockTimeout(Exception):
    """The ledger lock was not free within the timeout."""


@contextlib.contextmanager
def locked(
    path: Path, lock_name: str, timeout: float = LOCK_TIMEOUT_SECONDS
) -> Iterator[None]:
    """Exclusive ``flock`` on the sidecar ``run-ledger.lock``; ``LockTimeout`` after ``timeout`` s.

    ``lock_name`` picks another sidecar in the same folder: the ask ledger of issue 980 takes
    its own lock (``asks.lock``) and so never waits on this ledger's.
    """
    # Imported here, not at module level: ``main`` imports this module for every command, so a
    # platform without fcntl must still import the CLI.
    import fcntl  # shortcut: fcntl is Linux and macOS only, add msvcrt locking if Windows is ever needed

    lock_file = Path(path).parent / lock_name
    lock_file.parent.mkdir(parents=True, exist_ok=True)
    with open(lock_file, "a") as handle:
        deadline = time.monotonic() + timeout
        while True:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise LockTimeout(
                        f"lock {lock_file} not free within {timeout} s"
                    ) from None
                time.sleep(0.05)
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def write_atomic(path: Path, data: dict) -> None:
    """Temp file in the same folder, ``fsync``, ``os.replace``; the temp file never survives a failure."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.tmp.{os.getpid()}")
    try:
        with open(tmp, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=1)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise


# --- The per-module state record (section 5.2 of the design) ---------------------------------

STATE_SCHEMA_VERSION = 1
STATUSES = ("running", "success", "degraded", "failed", "interrupted")
_REASON_RE = re.compile(r"[a-z][a-z0-9_]{0,63}")  # a bounded token, never raw output


@dataclass(frozen=True)
class ModuleState:
    """One ``state.json``. Timestamps are ``YYYY-MM-DDTHH:MM:SSZ`` strings."""

    module_id: str
    root_key: str
    attempt_id: str
    started_at: str
    cycle_started_at: str  # the ``started_at`` of the last attempt that was not a retry
    status: str
    finished_at: str | None = None
    last_success_at: str | None = None
    last_complete_scan_at: str | None = None
    failure_count: int = 0  # consecutive
    reason_code: str | None = None
    last_attempt_was_retry: bool = False
    degraded_since: str | None = (
        None  # first ``degraded`` end with no ``success`` since
    )
    schema_version: int = STATE_SCHEMA_VERSION


@contextlib.contextmanager
def private_umask() -> Iterator[None]:
    """Set the process umask to 0o077 and restore the old value in a ``finally``.

    ``write_atomic`` makes its folder and temporary file with default modes and is shared with
    ``asks/store.py``, so it is not edited; ``write_module_state`` runs inside this instead, and the
    files come out 0o600 in 0o700 folders whatever the caller's umask. The umask is process wide:
    use it from the main thread only, never around module work, and start no child process inside.
    """
    old = os.umask(0o077)
    try:
        yield
    finally:
        os.umask(old)


def root_key(root: str | os.PathLike) -> str:
    """SHA-256 hex digest of the resolved checkout root: two worktrees never share state."""
    return hashlib.sha256(str(Path(root).resolve()).encode("utf-8")).hexdigest()


def state_base(state_home: str | os.PathLike | None = None) -> Path:
    """The absolute folder that holds ``superclaude/engine``: ``state_home``, else ``$XDG_STATE_HOME``, else ``~/.local/state``.

    A relative value is made absolute against the process's own cwd. No tilde is expanded (no
    reader of ``XDG_STATE_HOME`` expands one) and nothing is read from disk.
    """
    home = state_home or os.environ.get("XDG_STATE_HOME")
    return Path(os.path.abspath(home or Path.home() / ".local" / "state"))


def engine_dir(key: str, state_home: str | os.PathLike | None = None) -> Path:
    """``$XDG_STATE_HOME/superclaude/engine/<root-key>/`` (the engine writes nowhere else)."""
    return state_base(state_home) / "superclaude" / "engine" / key


def module_state_path(
    key: str, module_id: str, state_home: str | os.PathLike | None = None
) -> Path:
    return engine_dir(key, state_home) / module_id / "state.json"


def _is_time(value: object) -> bool:
    return isinstance(value, str) and parse_time(value) is not None


def _problem(data: dict) -> str | None:
    """The first reason ``data`` is not a usable record, or None."""
    version = data.get("schema_version")
    if type(version) is not int or version != STATE_SCHEMA_VERSION:
        return "unknown schema_version"
    for key in ("module_id", "root_key", "attempt_id"):
        if not isinstance(data.get(key), str) or not data[key]:
            return f"{key} is missing or not a string"
    if data.get("status") not in STATUSES:
        return "status is not one of the five values"
    if type(data.get("last_attempt_was_retry")) is not bool:
        return "last_attempt_was_retry is not a boolean"
    for key in ("started_at", "cycle_started_at"):
        if not _is_time(data.get(key)):
            return f"{key} is missing or not a time"
    for key in (
        "finished_at",
        "last_success_at",
        "last_complete_scan_at",
        "degraded_since",
    ):
        if data.get(key) is not None and not _is_time(data[key]):
            return f"{key} is neither null nor a time"
    count = data.get("failure_count")
    if type(count) is not int or count < 0:
        return "failure_count is not a non-negative integer"
    reason = data.get("reason_code")
    if reason is not None and not (
        isinstance(reason, str) and _REASON_RE.fullmatch(reason)
    ):
        return "reason_code is not a bounded token"
    return None


def read_module_state(path: str | os.PathLike) -> tuple[ModuleState | None, str]:
    """``(state, "")`` for a usable file, else ``(None, problem)``. Never raises for content.

    An absent, unreadable, non-object or unknown-version file, and a record with a field out of
    range, all read as absent: the module is then due and unhealthy, with the problem text.
    """
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None, "no state file"
    except (OSError, ValueError, RecursionError) as exc:
        return None, f"state file unreadable ({type(exc).__name__})"
    if not isinstance(data, dict):
        return None, "state file is not a JSON object"
    problem = _problem(data)
    if problem is not None:
        return None, problem
    names = {f.name for f in dataclasses.fields(ModuleState)}
    return ModuleState(**{k: v for k, v in data.items() if k in names}), ""


def write_module_state(path: str | os.PathLike, state: ModuleState) -> None:
    """Write ``state`` with ``write_atomic`` inside ``private_umask``: file 0o600, folders 0o700.

    Call it only while the root ``tick.lock`` is held. A record that ``read_module_state`` would
    refuse is a programming error and raises ``ValueError`` before anything is written.
    """
    data = dataclasses.asdict(state)
    problem = _problem(data)
    if problem is not None:
        raise ValueError(f"not a usable state record: {problem}")
    with private_umask():
        write_atomic(Path(path), data)


def start_attempt(
    previous: ModuleState | None,
    *,
    module_id: str,
    key: str,
    attempt_id: str,
    started_at: str,
    retry: bool,
) -> ModuleState:
    """The ``running`` record written before module work.

    It copies ``last_success_at``, ``last_complete_scan_at``, ``failure_count`` and
    ``degraded_since`` from the previous record unchanged. A non-retry attempt starts a new cycle (``cycle_started_at`` is its own
    ``started_at``); a retry leaves the cycle start of the previous record.
    """
    cycle = (
        previous.cycle_started_at if (retry and previous is not None) else started_at
    )
    return ModuleState(
        module_id=module_id,
        root_key=key,
        attempt_id=attempt_id,
        started_at=started_at,
        cycle_started_at=cycle,
        status="running",
        last_success_at=previous.last_success_at if previous else None,
        last_complete_scan_at=previous.last_complete_scan_at if previous else None,
        failure_count=previous.failure_count if previous else 0,
        last_attempt_was_retry=retry,
        degraded_since=previous.degraded_since if previous else None,
    )


def finish_attempt(
    running: ModuleState, status: str, reason: str | None, now
) -> ModuleState:
    """The final record of an attempt (N1): the two stamps move only on ``success``.

    ``success`` sets ``last_success_at`` and ``last_complete_scan_at`` to ``now`` and the failure
    count to 0. ``failed`` and ``degraded`` keep both stamps and add 1 to ``failure_count``.
    ``reason`` is the bounded ``reason_code`` (None on success).

    ``degraded_since`` starts at the first ``degraded`` end and only ``success`` clears it. A
    ``failed`` attempt keeps it (the module still has not worked) and never starts one.
    """
    if status == "success":
        stamp = iso_utc(now)
        return dataclasses.replace(
            running,
            status="success",
            finished_at=stamp,
            last_success_at=stamp,
            last_complete_scan_at=stamp,
            failure_count=0,
            reason_code=None,
            degraded_since=None,
        )
    if status not in ("degraded", "failed"):
        raise ValueError(f"an attempt cannot end {status!r}")
    stamp = iso_utc(now)
    since = running.degraded_since
    if status == "degraded":
        since = since or stamp
    return dataclasses.replace(
        running,
        status=status,
        finished_at=stamp,
        failure_count=running.failure_count + 1,
        reason_code=reason,
        degraded_since=since,
    )


def interrupt_leftover(state: ModuleState | None, now) -> ModuleState | None:
    """A leftover ``running`` becomes ``interrupted`` before another attempt.

    The rewrite keeps ``last_success_at`` and ``last_complete_scan_at`` and adds 1 to
    ``failure_count``. Any other record (or None) is returned unchanged.
    """
    if state is None or state.status != "running":
        return state
    return dataclasses.replace(
        state,
        status="interrupted",
        finished_at=iso_utc(now),
        failure_count=state.failure_count + 1,
        reason_code="interrupted",
    )
