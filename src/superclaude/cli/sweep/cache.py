"""Saved readings of unchanged session logs and finished worker records.

The sweep no longer fits its time budget when it reads everything again, so a reading is
kept and used while what it was read from is provably the same. Every doubt is a miss.
The files hold question text, so only this user may read them.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import stat
import tempfile
from dataclasses import fields
from datetime import datetime
from pathlib import Path

from superclaude.cli.engine.state import root_key, state_base

from .models import AskEvidence, RequestRun, TranscriptTail
from .scope import ProjectScope

_CLASSES = {c.__name__: c for c in (AskEvidence, RequestRun, TranscriptTail)}
_VERSION_NAME = re.compile(r"[0-9a-f]{16}")


def code_version() -> str:
    """A hash of the code that turns a log or a reply into a reading."""
    here = Path(__file__).parent
    digest = hashlib.sha256()
    for path in (*sorted(here.glob("*.py")), here.parent / "engine" / "clock.py"):
        data = path.read_bytes()
        digest.update(f"{path.name}\0{len(data)}\0".encode())
        digest.update(data)
    return digest.hexdigest()[:16]


def encode(value: object) -> object:
    """``value`` as JSON data; TypeError for a type that would not come back the same."""
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, datetime):
        return {"t": value.isoformat()}
    if isinstance(value, Path):
        return {"p": str(value)}
    if isinstance(value, tuple):
        return {"u": [encode(v) for v in value]}
    if isinstance(value, list):
        return [encode(v) for v in value]
    if isinstance(value, dict) and all(isinstance(k, str) for k in value):
        return {"d": {k: encode(v) for k, v in value.items()}}
    name = type(value).__name__
    if _CLASSES.get(name) is type(value):
        return {
            "c": name,
            "f": {f.name: encode(getattr(value, f.name)) for f in fields(value)},
        }
    raise TypeError(f"not saved: {name}")


def decode(data: object) -> object:
    if isinstance(data, list):
        return [decode(v) for v in data]
    if not isinstance(data, dict):
        return data
    if "t" in data:
        return datetime.fromisoformat(data["t"])
    if "p" in data:
        return Path(data["p"])
    if "u" in data:
        return tuple(decode(v) for v in data["u"])
    if "d" in data:
        return {k: decode(v) for k, v in data["d"].items()}
    cls = _CLASSES[data["c"]]
    if set(data["f"]) != {f.name for f in fields(cls)}:
        raise ValueError("saved fields differ")
    return cls(**{k: decode(v) for k, v in data["f"].items()})


def _digest(data: dict) -> str:
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def _private(info: os.stat_result) -> bool:
    return info.st_uid == os.getuid() and not info.st_mode & 0o077


def _folder(path: Path) -> Path:
    """``path``, made if missing; OSError unless it is a real folder only this user can use."""
    try:
        path.mkdir(mode=0o700)
    except FileExistsError:
        pass
    info = os.lstat(path)
    if not stat.S_ISDIR(info.st_mode) or not _private(info):
        raise OSError(f"loose cache folder: {path}")
    return path


class Cache:
    def __init__(self, folder: Path, scope: ProjectScope) -> None:
        self.folder = folder
        self.scope = scope
        self._used: set[str] = set()

    def _path(self, kind: str, key: str) -> Path:
        return self.folder / kind / f"{hashlib.sha256(key.encode()).hexdigest()}.json"

    def load(self, kind: str, key: str) -> dict | None:
        path = self._path(kind, key)
        self._used.add(path.name)
        try:
            fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
            with open(fd, "rb") as handle:
                info = os.fstat(fd)
                if not stat.S_ISREG(info.st_mode) or not _private(info):
                    return None
                data = json.loads(handle.read())
        except (OSError, ValueError, RecursionError):
            return None
        if not isinstance(data, dict) or data.pop("sha256", None) != _digest(data):
            return None  # altered or damaged content: read again
        return data if data.get("key") == key else None

    def save(self, kind: str, key: str, data: dict) -> None:
        """Atomic, mode 0600. A failure only means the next run reads again."""
        path = self._path(kind, key)
        self._used.add(path.name)
        temp = None
        try:
            entry = {**data, "key": key}
            text = json.dumps(
                {**entry, "sha256": _digest(json.loads(json.dumps(entry)))}
            )
            fd, temp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
            with open(fd, "w", encoding="utf-8") as handle:
                handle.write(text)
            os.replace(temp, path)
        except (OSError, TypeError, ValueError, RecursionError):
            if temp is not None:
                Path(temp).unlink(missing_ok=True)

    def prune(self) -> None:
        """Delete the saved readings of session logs that no longer exist."""
        try:
            entries = list((self.folder / "logs").iterdir())
        except OSError:
            return
        for entry in entries:
            if entry.name in self._used:
                continue
            try:
                key = json.loads(entry.read_bytes())["key"]
                if os.path.lexists(key):
                    continue
            except (OSError, ValueError, KeyError, TypeError):
                pass  # a left temp file or a damaged entry
            try:
                entry.unlink()
            except OSError:
                pass


def open_cache(scope: ProjectScope) -> Cache | None:
    """The cache of this project and this code, or None when it cannot be used safely.

    Worktrees of one repository share it. Folders of other code versions are deleted,
    because they keep question text.
    """
    try:
        base = state_base() / "superclaude" / "sweep-cache"
        real = base.resolve()
        if any(real.is_relative_to(folder) for folder in scope.folders):
            return None
        base.parent.mkdir(parents=True, exist_ok=True)
        project = _folder(_folder(base) / root_key(scope.main or scope.root))
        version = code_version()
        folder = _folder(project / version)
        for kind in ("logs", "workers"):
            _folder(folder / kind)
        for old in project.iterdir():
            if old.name != version and _VERSION_NAME.fullmatch(old.name):
                shutil.rmtree(old, ignore_errors=True)
    except OSError:
        return None
    return Cache(folder, scope)
