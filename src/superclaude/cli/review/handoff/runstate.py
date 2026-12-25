"""Run state for /sc:handoff (design sections 4.1, 4.3, 6.1 and DD-10).

This module is the only writer of ``run.json``. Every file the core writes under
the run folder goes through ``atomic_write`` and is read back with ``read_json``,
which checks the schema id. Files are mode 0600, folders this module creates are
mode 0700.
"""

from __future__ import annotations

import json
import os
import tempfile
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.review.manifest import COMPLETIONS

RUN_SCHEMA = "handoff-run/1"
RUN_FILE = "run.json"
FILE_MODE = 0o600
DIR_MODE = 0o700

# Section 4.3: state -> allowed next states.
TRANSITIONS: dict[str, tuple[str, ...]] = {
    "prepared": ("mapping", "failed"),
    "mapping": ("assembling", "failed"),
    "assembling": ("reviewing", "degraded", "failed"),
    "reviewing": ("revising", "reviewed", "degraded", "failed"),
    "revising": ("reviewing", "degraded"),
    "reviewed": ("publishing",),
    "publishing": ("published", "degraded", "failed"),
    "published": (),
    "degraded": (),
    "failed": (),
}
CHUNK_STATES = ("pending", "running", "accepted", "failed", "stand_in")


class RunStateError(Exception):
    """Base class of the errors raised here."""


class SchemaError(RunStateError):
    """A JSON file is unreadable, or its first key ``schema`` is not the one asked for."""


class StaleRevisionError(RunStateError):
    """``save`` was given a state whose ``rev`` is not the one on disk."""


class TransitionError(RunStateError):
    """A state change that section 4.3 does not list."""


@dataclass
class RunState:
    """The keys of the ``run.json`` table (section 6.1), plus ``redactions``."""

    rev: int = 0
    run_id: str = ""
    state: str = "prepared"
    out: str = ""
    out_at_prepare: dict[str, Any] = field(default_factory=dict)
    source: dict[str, Any] = field(default_factory=dict)
    policy_sha256: str = ""
    tiers_sha256: str = ""
    template_sha256: str = ""
    roles_sha256: str = ""
    briefs: dict[str, str] = field(default_factory=dict)
    budget: dict[str, Any] = field(default_factory=dict)
    n_max: int = 0
    started_at: str = ""
    deadline_at: str = ""
    chunks: list[dict[str, Any]] = field(default_factory=list)
    attempts: list[dict[str, Any]] = field(default_factory=list)
    skeleton: dict[str, int] | None = None
    assembler: dict[str, Any] = field(default_factory=dict)
    rounds: list[dict[str, Any]] = field(default_factory=list)
    budget_events: list[dict[str, Any]] = field(default_factory=list)
    status: str | None = None
    publishing_sha256: str | None = None
    output_sha256: str | None = None
    tail_pending: bool = False
    size_at_finish: int | None = None
    reused: bool = False
    redactions: dict[str, int] = field(default_factory=dict)


def _fsync_dir(path: Path) -> None:
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _make_dirs(folder: Path) -> None:
    missing = [p for p in (folder, *folder.parents) if not p.exists()]
    for path in reversed(missing):
        path.mkdir(mode=DIR_MODE, exist_ok=True)
        path.chmod(DIR_MODE)  # mkdir's mode is cut by the umask


def atomic_write(path: Path, data: bytes | str, mode: int = FILE_MODE) -> None:
    """Write ``path`` through a same-folder temporary file, fsync, rename, fsync."""
    path = Path(path)
    _make_dirs(path.parent)
    raw = data.encode("utf-8") if isinstance(data, str) else data
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(fd, "wb") as handle:
            os.fchmod(handle.fileno(), mode)
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise
    _fsync_dir(path.parent)


def read_json(path: Path, schema: str) -> dict[str, Any]:
    """Read a JSON object whose first key is ``schema`` equal to ``schema``."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise SchemaError(f"cannot read {path}: {type(exc).__name__}") from exc
    if not isinstance(data, dict) or next(iter(data), None) != "schema":
        raise SchemaError(f"{path}: first key is not 'schema'")
    if data["schema"] != schema:
        raise SchemaError(f"{path}: schema is {data['schema']!r}, wanted {schema!r}")
    return data


def _write_state(run_dir: Path, state: RunState) -> None:
    body = {"schema": RUN_SCHEMA, **asdict(state)}
    atomic_write(
        run_dir / RUN_FILE, json.dumps(body, indent=2, ensure_ascii=False) + "\n"
    )


def load(run_dir: Path) -> RunState:
    data = read_json(Path(run_dir) / RUN_FILE, RUN_SCHEMA)
    del data["schema"]
    return RunState(**data)


def save(run_dir: Path, state: RunState) -> RunState:
    """Compare-and-swap on ``rev``: write ``rev + 1``, or raise if disk moved on.

    shortcut: the check and the write are not one atomic step, so this guards a
    stale copy, not two writers racing; the design has a single writer.
    """
    run_dir = Path(run_dir)
    run_file = run_dir / RUN_FILE
    on_disk = load(run_dir).rev if run_file.exists() else 0
    if state.rev != on_disk:
        raise StaleRevisionError(f"run.json is at rev {on_disk}, got rev {state.rev}")
    state.rev += 1
    try:
        _write_state(run_dir, state)
    except BaseException:
        state.rev -= 1
        raise
    return state


def transition(state: RunState, new_state: str) -> RunState:
    """Move ``state.state`` to ``new_state`` if section 4.3 allows it."""
    if new_state not in TRANSITIONS.get(state.state, ()):
        raise TransitionError(f"{state.state} -> {new_state} is not allowed")
    state.state = new_state
    return state


def record_attempt(
    state: RunState,
    *,
    role: str,
    subject: str,
    requested_model: str,
    completion: str,
    agent: str = "",
    code: str | None = None,
    call_id: str | None = None,
    opened_at: str | None = None,
    closed_at: str | None = None,
) -> dict[str, Any]:
    """Append one attempt; ``n`` counts earlier attempts of the same role and subject."""
    if completion not in COMPLETIONS:
        raise ValueError(f"completion {completion!r} is not one of {COMPLETIONS}")
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    n = 1 + sum(
        1 for a in state.attempts if a["role"] == role and a["subject"] == subject
    )
    attempt = {
        "n": n,
        "role": role,
        "subject": subject,
        "requested_model": requested_model,
        "agent": agent,
        "opened_at": opened_at or now,
        "closed_at": closed_at or now,
        "completion": completion,
        "code": code,
        "call_id": call_id,
    }
    state.attempts.append(attempt)
    return attempt
