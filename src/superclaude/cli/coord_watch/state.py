"""The watcher's state file ``watch.json`` (issue 1347, Task 8; DA-6, DA-9).

One JSON object in the module's state folder, written with the engine's atomic writer while the tick
lock is held (so the engine tick is the single writer). A missing file is not an error: the first
complete observation seeds it. A file that cannot be read, is not an object, has an unknown version or
the wrong shape is *kept unchanged* and reported as invalid: nothing here rewrites or deletes it. The
owner's recovery entry of the runbook renames it to ``watch.json.invalid-<UTC time>``; the next
complete tick then starts a new epoch (``load`` reports ``recovering``), and once that bootstrap is
accepted ``mark_recovered`` renames each sibling to ``watch.json.recovered-<its own suffix>``.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

from superclaude.cli.engine.state import write_atomic

from .changes import KIND_ORDER, DetectorState
from .observation import SOURCE_WORKERS

STATE_NAME = "watch.json"
LEGACY_MARKER = "before-source-markers"  # the ``workers`` stamp given to a file saved without ``sources``
SCHEMA_VERSION = 1
MAX_BYTES = 8 * 1024 * 1024  # a larger file is invalid, never read whole
INVALID_PREFIX = f"{STATE_NAME}.invalid-"
RECOVERED_PREFIX = f"{STATE_NAME}.recovered-"


@dataclass(frozen=True)
class WatchState:
    """Everything the watcher keeps between ticks (JSON types only)."""

    epoch: int = 1
    seq: int = 0
    run: str = ""
    root: str = ""
    window: str = ""
    baseline: dict[str, dict[str, Any]] = field(default_factory=dict)
    candidates: dict[str, dict[str, Any]] = field(default_factory=dict)
    unread_ticks: dict[str, int] = field(default_factory=dict)
    consecutive_unreadable: int = 0
    degraded: bool = False
    seeded: bool = False
    pending: dict[str, Any] | None = None
    obligations: list[dict[str, Any]] = field(default_factory=list)
    send_refusals: int = 0
    # source key to the observed_at of its first complete read (``changes.DetectorState.sources``)
    sources: dict[str, str] = field(default_factory=dict)

    def detector(self) -> DetectorState:
        return DetectorState(
            baseline=self.baseline,
            candidates=self.candidates,
            unread_ticks=self.unread_ticks,
            consecutive_unreadable=self.consecutive_unreadable,
            degraded=self.degraded,
            seeded=self.seeded,
            sources=self.sources,
        )

    def with_detector(self, detector: DetectorState) -> WatchState:
        return replace(
            self,
            baseline=detector.baseline,
            candidates=detector.candidates,
            unread_ticks=detector.unread_ticks,
            consecutive_unreadable=detector.consecutive_unreadable,
            degraded=detector.degraded,
            seeded=detector.seeded,
            sources=detector.sources,
        )

    def to_json(self) -> dict[str, Any]:
        return {"schema_version": SCHEMA_VERSION, **self.__dict__}


@dataclass(frozen=True)
class Loaded:
    """The outcome of reading the state folder.

    ``status`` is ``ok`` (``state`` is set), ``missing`` (no file; ``recovering`` is true when a
    ``watch.json.invalid-*`` file sits next to the place it should be, and ``epoch`` is then the new
    epoch number) or ``invalid`` (the file is there and unusable; it is left untouched).
    """

    status: str
    state: WatchState | None = None
    recovering: bool = False
    epoch: int = 1


_TYPES: dict[str, tuple[type, ...]] = {
    "epoch": (int,),
    "seq": (int,),
    "run": (str,),
    "root": (str,),
    "window": (str,),
    "baseline": (dict,),
    "candidates": (dict,),
    "unread_ticks": (dict,),
    "consecutive_unreadable": (int,),
    "degraded": (bool,),
    "seeded": (bool,),
    "obligations": (list,),
    "send_refusals": (int,),
}


_SLOT_TYPES: dict[str, type] = {
    "event_id": str,
    "subject": str,
    "body": str,
    "payload": dict,
    "snapshot": dict,
    "changes": list,
    "attempts": int,
    "duplicate_possible": bool,
    "first_tried_at": str,
}


def _changes_ok(items: object) -> bool:
    """A list of changes the detector and the slot read: each an object with a ``kind`` and ``row_id``."""
    return isinstance(items, list) and all(
        isinstance(c, dict)
        and c.get("kind") in KIND_ORDER
        and isinstance(c.get("row_id"), str)
        for c in items
    )


def _candidates_ok(candidates: dict[str, object]) -> bool:
    """Each candidate is stored under ``diff:<row>`` or ``gone:<row>`` and holds what ``detect`` reads."""
    return all(
        isinstance(k, str)
        and k.startswith(("diff:", "gone:"))
        and isinstance(v, dict)
        and isinstance(v.get("kind"), str)
        and isinstance(v.get("first_obs_at"), str)
        and "to" in v
        for k, v in candidates.items()
    )


def _slot_ok(slot: object) -> bool:
    """The pending slot has every key the resend reads, so a damaged one ends as ``invalid``."""
    return (
        isinstance(slot, dict)
        and all(isinstance(slot.get(name), kind) for name, kind in _SLOT_TYPES.items())
        and _changes_ok(slot["changes"])
        and all(isinstance(v, dict) for v in slot["snapshot"].values())
        and isinstance(slot.get("supersedes", False), str | None)
        and _payload_ok(slot["payload"])
    )


def _payload_ok(payload: dict[str, Any]) -> bool:
    """The payload keys the resend indexes; ``full_event`` stays optional."""
    coverage = payload.get("coverage")
    return (
        isinstance(payload.get("run"), str)
        and isinstance(payload.get("snapshot_observed_at"), str)
        and isinstance(coverage, dict)
        and isinstance(coverage.get("complete"), bool)
    )


def _from_json(data: object) -> WatchState | None:
    """The state in ``data``, or None when it is not an object of this version and shape."""
    if not isinstance(data, dict) or data.get("schema_version") != SCHEMA_VERSION:
        return None
    for name, types in _TYPES.items():
        value = data.get(name)
        if not isinstance(value, types) or (
            isinstance(value, bool) and bool not in types
        ):
            return None
    pending = data.get("pending")
    if pending is not None and not _slot_ok(pending):
        return None
    if not all(isinstance(v, dict) for v in data["baseline"].values()):
        return None
    if not all(isinstance(v, int) for v in data["unread_ticks"].values()):
        return None
    if not _changes_ok(data["obligations"]):
        return None
    if not _candidates_ok(data["candidates"]):
        return None
    # ``sources`` is not in ``_TYPES``: a file of an earlier run lacks it and is still valid
    if "sources" in data:
        sources = data["sources"]
        if not isinstance(sources, dict) or not all(
            isinstance(k, str) and isinstance(v, str) for k, v in sources.items()
        ):
            return None
    elif data["seeded"]:
        # an old seeded file: its worker rows were all read at the seed, so a worker row that is new
        # after the load is announced; the pr and inbox sources get a marker only on their first read
        sources = {SOURCE_WORKERS: LEGACY_MARKER}
    else:
        sources = {}
    return WatchState(
        **{k: data[k] for k in _TYPES}, pending=pending, sources=dict(sources)
    )


def _siblings(state_dir: Path, prefix: str) -> list[str]:
    try:
        return sorted(n for n in os.listdir(state_dir) if n.startswith(prefix))
    except OSError:
        return []


def load(state_dir: Path) -> Loaded:
    """Read ``watch.json``; never writes, renames or removes anything."""
    path = Path(state_dir) / STATE_NAME
    try:
        info = os.lstat(path)
    except FileNotFoundError:
        invalid = _siblings(Path(state_dir), INVALID_PREFIX)
        recovered = _siblings(Path(state_dir), RECOVERED_PREFIX)
        return Loaded(
            "missing",
            recovering=bool(invalid),
            epoch=1 + len(invalid) + len(recovered) if invalid else 1,
        )
    except OSError:
        return Loaded("invalid")
    if not path.is_file() or path.is_symlink() or info.st_size > MAX_BYTES:
        return Loaded("invalid")
    try:
        state = _from_json(json.loads(path.read_bytes()))
    except (OSError, ValueError):
        return Loaded("invalid")
    return Loaded("ok", state) if state is not None else Loaded("invalid")


def save(state_dir: Path, state: WatchState) -> None:
    """Write ``watch.json`` atomically (the caller holds the tick lock). Raises ``OSError``."""
    write_atomic(Path(state_dir) / STATE_NAME, state.to_json())


def mark_recovered(state_dir: Path) -> list[str]:
    """Rename every ``watch.json.invalid-<x>`` to ``watch.json.recovered-<x>``; bytes are kept.

    A name that is already taken is never replaced: the rename then gets ``-2``, ``-3``, ... and
    an error on one file never stops the others. Returns the new names.
    """
    folder = Path(state_dir)
    done: list[str] = []
    for name in _siblings(folder, INVALID_PREFIX):
        target = RECOVERED_PREFIX + name.removeprefix(INVALID_PREFIX)
        number, candidate = 1, target
        while (folder / candidate).exists():
            number += 1
            candidate = f"{target}-{number}"
        try:
            os.rename(folder / name, folder / candidate)
        except OSError:
            continue
        done.append(candidate)
    return done
