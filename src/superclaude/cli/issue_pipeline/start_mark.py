"""The start mark: one file per issue saying who started it (issue 985).

``<account home>/.local/state/superclaude/issue-start/<owner>/<name>/<issue>.json``
(mode 0600 in folders of mode 0700) is created exclusively before any agent start,
by the person's hand launch (``owner`` ``hand``) or by the coordinator's adoption
(``owner`` ``coordinator``). Whoever creates it may start; the other side is refused.
No function here deletes a mark or moves one from ``launched`` back to ``sending``.
``MarkInvalid`` always means "do not start".

Standard library only, so that both record modules (``handoff`` and
``approval_record``) can import it without importing each other.
"""

from __future__ import annotations

import json
import os
import re
import stat
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMA = "sc-start-mark/v1"
REGISTERED_SCHEMA = "sc-start-registered/v1"
REGISTERED_NAME = "registered.json"
# Parts below the account home. The first OWNED_FROM are shared with other tools and
# are not judged; everything after them belongs to this module.
_PARTS = (".local", "state", "superclaude", "issue-start")
_OWNED_FROM = 3

_REPO = re.compile(r"[A-Za-z0-9_.-]{1,100}/[A-Za-z0-9_.-]{1,100}")
_HID = re.compile(r"[0-9a-f]{32}")
_TIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")

_COMMON = ("schema", "repo", "issue", "owner", "created_at")
_KEYS = {
    "hand": frozenset((*_COMMON, "state", "handoff_id", "worktree_path")),
    "coordinator": frozenset((*_COMMON, "approvals_dir")),
}
_REGISTERED_KEYS = frozenset({"schema", "repo", "approvals_dirs"})


class MarkInvalid(Exception):
    """A closed refusal (``bad-repo`` or ``start-mark-invalid``); never file text."""

    def __init__(self, reason: str = "start-mark-invalid") -> None:
        super().__init__(reason)
        self.reason = reason


def _account_home() -> Path:
    """The account's home from the password database, never from ``HOME``."""
    # Unix only: imported here so that the command line still imports elsewhere
    import pwd

    return Path(pwd.getpwuid(os.geteuid()).pw_dir)


def repo_key(repo: object) -> str:
    """``owner/name`` in lower case; ``bad-repo`` for any other shape or a dot part."""
    if not isinstance(repo, str) or not _REPO.fullmatch(repo):
        raise MarkInvalid("bad-repo")
    key = repo.lower()
    if any(part in (".", "..") for part in key.split("/")):
        raise MarkInvalid("bad-repo")
    return key


def _folder(key: str) -> Path:
    return _account_home().joinpath(*_PARTS, *key.split("/"))


def mark_path(repo: str, issue: int) -> Path:
    """The one path of the mark of ``issue``; every side builds it here."""
    if type(issue) is not int or issue < 1:
        raise MarkInvalid()
    return _folder(repo_key(repo)) / f"{issue}.json"


def _owned_folders(key: str) -> list[Path]:
    parts = (*_PARTS, *key.split("/"))
    home = _account_home()
    return [home.joinpath(*parts[: n + 1]) for n in range(_OWNED_FROM, len(parts))]


_ABSENT = object()  # no file; a file holding ``null`` is a damaged file, not this


def _read_json(key: str, name: str) -> Any:
    """The parsed file ``name`` of one repository, or ``_ABSENT`` when it is not there."""
    try:
        for folder in _owned_folders(key):
            if not stat.S_ISDIR(os.lstat(folder).st_mode):
                raise MarkInvalid()
        fd = os.open(_folder(key) / name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(fd, "rb") as handle:
            mode = os.fstat(handle.fileno()).st_mode
            if not stat.S_ISREG(mode) or stat.S_IMODE(mode) & ~0o600:
                raise MarkInvalid()
            return json.loads(handle.read(65536))
    except FileNotFoundError:
        return _ABSENT
    except (OSError, ValueError, RecursionError):
        raise MarkInvalid() from None


def _matches(pattern: re.Pattern[str], value: object) -> bool:
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def _absolute(value: object) -> bool:
    return isinstance(value, str) and os.path.isabs(value)


def _validate(doc: object, key: str, issue: int) -> dict[str, Any]:
    if not isinstance(doc, dict):
        raise MarkInvalid()
    owner = doc.get("owner")
    if owner not in ("hand", "coordinator") or set(doc) != _KEYS[owner]:
        raise MarkInvalid()
    ok = (
        doc["schema"] == SCHEMA
        and doc["repo"] == key
        and type(doc["issue"]) is int
        and doc["issue"] == issue
        and _matches(_TIME, doc["created_at"])
    )
    if owner == "hand":
        ok = (
            ok
            and doc["state"] in ("sending", "launched")
            and _matches(_HID, doc["handoff_id"])
            and _absolute(doc["worktree_path"])
        )
    else:
        ok = ok and _absolute(doc["approvals_dir"])
    if not ok:
        raise MarkInvalid()
    return doc


def hand_mark(
    repo: str, issue: int, handoff_id: str, worktree_path: str, created_at: str
) -> dict[str, Any]:
    """The ``sending`` mark of a hand start."""
    return {
        "schema": SCHEMA,
        "repo": repo_key(repo),
        "issue": issue,
        "owner": "hand",
        "created_at": created_at,
        "state": "sending",
        "handoff_id": handoff_id,
        "worktree_path": worktree_path,
    }


def coordinator_mark(
    repo: str, issue: int, approvals_dir: str, created_at: str
) -> dict[str, Any]:
    """The mark of a coordinator adoption; ``approvals_dir`` is a real absolute path."""
    return {
        "schema": SCHEMA,
        "repo": repo_key(repo),
        "issue": issue,
        "owner": "coordinator",
        "created_at": created_at,
        "approvals_dir": approvals_dir,
    }


def read(repo: str, issue: int) -> dict[str, Any] | None:
    """The mark of ``issue``; ``None`` only when the file does not exist."""
    path = mark_path(repo, issue)
    key = repo_key(repo)
    doc = _read_json(key, path.name)
    return None if doc is _ABSENT else _validate(doc, key, issue)


def _make_folders(key: str) -> Path:
    """Create the folders of one repository (those of this module 0700); no symlinks."""
    folder = _account_home()
    for n, part in enumerate((*_PARTS, *key.split("/"))):
        folder = folder / part
        try:
            os.mkdir(folder, 0o700)
            os.chmod(folder, 0o700)
        except FileExistsError:
            if n >= _OWNED_FROM and not stat.S_ISDIR(os.lstat(folder).st_mode):
                raise MarkInvalid() from None
    return folder


def _write_temp(folder: Path, name: str, doc: dict[str, Any]) -> Path:
    """A private 0600 temp file beside ``name`` holding ``doc``, synced to disk."""
    tmp = folder / f".{name}.{uuid.uuid4().hex}"
    data = json.dumps(doc, sort_keys=True, indent=2).encode() + b"\n"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(fd, "wb") as handle:
            os.fchmod(handle.fileno(), 0o600)
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
    return tmp


def _sync(folder: Path) -> None:
    fd = os.open(folder, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _replace(folder: Path, name: str, doc: dict[str, Any]) -> None:
    tmp = _write_temp(folder, name, doc)
    try:
        os.replace(tmp, folder / name)
    finally:
        tmp.unlink(missing_ok=True)
    _sync(folder)


def create(mark: dict[str, Any]) -> bool:
    """Publish ``mark`` only if the issue has none; ``False`` when one exists.

    Same pattern as ``handoff._publish_no_replace``: a private temp file, then a hard
    link to the final name, so a reader never sees a partial file.
    """
    key = repo_key(mark.get("repo"))
    name = mark_path(key, mark.get("issue")).name
    _validate(mark, key, mark["issue"])
    try:
        folder = _make_folders(key)
        tmp = _write_temp(folder, name, mark)
        try:
            os.link(tmp, folder / name, follow_symlinks=False)
        except FileExistsError:
            return False
        finally:
            tmp.unlink()
        _sync(folder)
    except OSError:
        raise MarkInvalid() from None
    return True


def set_launched(repo: str, issue: int, handoff_id: str) -> bool:
    """Move the hand mark of ``handoff_id`` from ``sending`` to ``launched``.

    ``True`` when the mark is ``launched`` now; ``False``, writing nothing, when the
    issue has no hand mark of that handoff. An ``OSError`` of the write passes through.
    """
    mark = read(repo, issue)
    if mark is None or mark["owner"] != "hand" or mark["handoff_id"] != handoff_id:
        return False
    if mark["state"] == "sending":
        path = mark_path(repo, issue)
        _replace(path.parent, path.name, {**mark, "state": "launched"})
    return True


def _registered_dirs(key: str) -> list[str] | None:
    """The folders of a valid ``registered.json``, else ``None``."""
    try:
        doc = _read_json(key, REGISTERED_NAME)
    except MarkInvalid:
        return None
    if not isinstance(doc, dict) or set(doc) != _REGISTERED_KEYS:
        return None
    dirs = doc["approvals_dirs"]
    if (
        doc["schema"] != REGISTERED_SCHEMA
        or doc["repo"] != key
        or not isinstance(dirs, list)
        or not all(_absolute(d) for d in dirs)
    ):
        return None
    return dirs


def registered(repo: str) -> bool:
    """True when the repository has a valid ``registered.json``."""
    return _registered_dirs(repo_key(repo)) is not None


def register(repo: str, approvals_dir: str, issues: list[int]) -> tuple[int, int]:
    """Mark every issue as the coordinator's, then record the folder.

    Returns ``(marked, kept)``; an issue that already has a mark keeps it.
    """
    import fcntl  # Unix only, as ``pwd`` above

    key = repo_key(repo)
    real_dir = os.path.realpath(approvals_dir)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    marked = sum(create(coordinator_mark(key, n, real_dir, stamp)) for n in issues)
    try:
        folder = _make_folders(key)
        lock = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            fcntl.flock(lock, fcntl.LOCK_EX)  # two folders may register at once
            old = _registered_dirs(key)
            if old is None or real_dir not in old:
                doc = {
                    "schema": REGISTERED_SCHEMA,
                    "repo": key,
                    "approvals_dirs": [*(old or []), real_dir],
                }
                _replace(folder, REGISTERED_NAME, doc)
        finally:
            os.close(lock)
    except OSError:
        raise MarkInvalid() from None
    return marked, len(issues) - marked
