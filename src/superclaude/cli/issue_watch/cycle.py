"""One poll cycle of the issue watcher (design sections 4.2, 4.3, 5.4 and 8.5).

Part 1 holds the constants, the configuration and its validators, the approvers
file check, the clock and deadline, the ``Deps`` and ``CycleResult`` records
and the exit-code rules. This module never imports ``subprocess``: every
command runs through the injected ``Runner``. Time is read only through the
``Clock``. Nothing here touches ``fcntl`` or ``/proc`` at import time.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import stat
import sys
import time
import unicodedata
from collections.abc import Callable, Iterable
from dataclasses import dataclass, replace
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Protocol
from uuid import uuid4

from superclaude.cli.engine.clock import utc_now

from . import audit, github, launch, predicates, record
from .launch import Launcher
from .predicates import ApprovalResult, DiscoveredIssue, format_utc, parse_utc
from .record import Entry, LockError, LockHeld, Store, StoreDoc, StoreError
from .runner import CommandResult, Runner

# Design section 14 defaults. They are module constants, not operator knobs.
MAX_CANDIDATES = 10
MAX_LAUNCHES_PER_CYCLE = 1
DAY_CAP = 50
GH_TIMEOUT_S = 20.0
PROBE_TIMEOUT_S = 10.0
GIT_TIMEOUT_S = 10.0
LAUNCH_TIMEOUT_S = 120.0
DEADLINE_TOTAL_S = 240.0
GH_FLOOR_S = 5.0
LAUNCH_CUTOFF_S = 120.0
SKEW_WARN_S = 60
HEALTH_AGE_S = 900
STALE_AGE_S = 86400
DISCOVERY_WARN = 80

# Filesystem types a state directory must not live on (design 4.2, DF-53).
NETWORK_FS_TYPES = frozenset(
    {"nfs", "nfs4", "cifs", "smb3", "sshfs", "fuse.sshfs", "9p"}
)

SCHEMA_VERSION = 1
ALLOWED_ORGS = ("IronbellyOrg", "IronbellyGroup")
"""The only repository owners the watcher serves (owner, 2026-12-24); compared ignoring case."""
RETIRED_SOURCE_BRANCH = "integration"
"""The one branch of the retired IronClaude approver lists (issue 1715)."""
DEFAULT_TRIGGER_LABEL = "issue-watch:trigger"
DEFAULT_APPROVAL_LABEL = predicates.APPROVAL_FIELD_LABEL
"""The approval is the ``Approved`` issue field, seen as this pseudo label (R35)."""

_TOP_KEYS = frozenset(
    {
        "schema_version",
        "enabled",
        "labels",
        "project_id",
        "owner_account_id",
        "worktree",
        "approvers_file",
        "approvers_source",
        "state_dir",
        "approval_excluded_ids",
        "approver_roles",
        "approval_launch_account_allowed",
        "repo",
    }
)
_LABEL_KEYS = frozenset({"trigger", "approval"})
_LABEL_MAX = 50
_PROJECT_ID = re.compile(r"PVT_[A-Za-z0-9_-]{1,64}")
_APPROVER_LINE = re.compile(r"[1-9][0-9]{0,19}")
_ACCOUNT_ID_MAX = 10**20 - 1
_APPROVERS_MAX_BYTES = 1024 * 1024
_SOURCE_KEYS = frozenset({"repo", "branch", "path"})
_SOURCE_DIR = ".github/issue-watch-approvers/"
_UTC_TS_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
_MOUNTINFO = "/proc/self/mountinfo"
_OCTAL_ESCAPE = re.compile(r"\\(040|011|012|134)")


class ConfigError(Exception):
    """A configuration, platform, worktree or approvers failure.

    ``reason`` is a key of ``audit.REASON_TABLE`` (``config_invalid``,
    ``approvers_invalid``, ``approvers_unreadable``, ``platform_unsupported`` or
    ``worktree_invalid``).
    ``detail`` is a short fixed text for the operator; it never holds a value
    read from the file.
    """

    def __init__(self, reason: str, detail: str = "") -> None:
        super().__init__(reason, detail)
        self.reason = reason
        self.detail = detail


@dataclass(frozen=True)
class ApproversSource:
    """Where the static approvers list lives: a file on a branch of a GitHub repo."""

    repo: str
    branch: str
    path: str


@dataclass(frozen=True)
class Config:
    """The validated configuration file (design 4.2)."""

    enabled: bool
    trigger_label: str
    approval_label: str
    project_id: str
    owner_account_id: int | None
    worktree: Path
    approvers_file: Path | None
    """The local approvers file; None in source mode and on a roles-only config."""
    state_dir: Path
    approval_excluded_ids: frozenset[int] = frozenset()
    """Account ids whose approval never counts (R33); empty by default."""
    repo: str = github.REPO
    """The ``owner/name`` the watcher serves; the fork when the key is absent."""
    approver_roles: bool = False
    """True when ``approver_roles`` is ``"on"``: maintain and admin holders approve."""
    approval_launch_account_allowed: bool = True
    """True (the default) lets the launch account approve through its maintain or admin role
    (``approver_roles`` must be on); an explicit ``false`` in the config opts out."""
    approvers_source: ApproversSource | None = None
    """The approvers list on a repo branch (issue 900); None in file mode."""
    retired_source_ignored: bool = False
    """True when a config still names the retired IronClaude list but roles are on."""

    @property
    def roles_only(self) -> bool:
        """No approver list at all: only the maintain and admin role holders approve."""
        return self.approvers_file is None and self.approvers_source is None


def _invalid(detail: str) -> ConfigError:
    return ConfigError("config_invalid", detail)


def _is_int(value: object) -> bool:
    return type(value) is int


def _is_abs_path(value: object) -> bool:
    return (
        isinstance(value, str)
        and value != ""
        and "\0" not in value
        and os.path.isabs(value)
    )


def _label(raw: object, field: str) -> str:
    if not isinstance(raw, str) or not 1 <= len(raw) <= _LABEL_MAX:
        raise _invalid(
            f"labels.{field} must be a string of 1 to {_LABEL_MAX} characters"
        )
    if any(unicodedata.category(c) == "Cc" for c in raw):
        raise _invalid(f"labels.{field} must not contain control characters")
    # DF-20: `gh issue list --label` splits on commas; a leading dash reads as a flag.
    if "," in raw or '"' in raw or raw.startswith("-"):
        raise _invalid(
            f"labels.{field} must not contain a comma or a quote, or start with a dash"
        )
    return raw


def _decode_mount_point(field: str) -> str:
    return _OCTAL_ESCAPE.sub(lambda m: chr(int(m.group(1), 8)), field)


def fs_type_of(path: str | os.PathLike[str], mountinfo_text: str) -> str | None:
    """Return the filesystem type holding ``path`` according to ``mountinfo_text``.

    Field 5 of a mountinfo line is the mount point, with the octal escapes
    ``\\040``, ``\\011``, ``\\012`` and ``\\134`` decoded; the type is the first
    field after the ``-`` separator. The longest mount point that is a path
    prefix of ``os.path.realpath(path)`` wins (a later line wins a tie, because
    it is mounted on top). A path that does not exist is matched through its
    nearest existing parent, since ``realpath`` keeps the missing tail. None
    when no line matches.
    """
    target = os.path.realpath(os.fspath(path))
    best_len = -1
    best_type: str | None = None
    for text_line in mountinfo_text.splitlines():
        parts = text_line.split()
        if len(parts) < 7 or "-" not in parts[5:]:
            continue
        sep = parts.index("-", 5)
        if sep + 1 >= len(parts):
            continue
        mount_point = _decode_mount_point(parts[4])
        if mount_point == "/":
            matches = True
        else:
            matches = target == mount_point or target.startswith(mount_point + "/")
        if matches and len(mount_point) >= best_len:
            best_len = len(mount_point)
            best_type = parts[sep + 1]
    return best_type


def _read_mountinfo() -> str | None:
    """Return the text of ``/proc/self/mountinfo``, or None when unreadable."""
    try:
        with open(_MOUNTINFO, encoding="utf-8", errors="replace") as handle:
            return handle.read()
    except OSError:
        return None


def _default_state_dir() -> Path:
    try:
        base = os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state"
    except (RuntimeError, KeyError):  # no home directory can be resolved
        raise _invalid("state_dir has no default: HOME is not set") from None
    return Path(base) / "superclaude" / "issue-watch"


def _approvers_source(value: object) -> ApproversSource:
    """Validate the ``approvers_source`` object: exactly ``repo``, ``branch`` and ``path``."""
    if not isinstance(value, dict) or set(value) != _SOURCE_KEYS:
        raise _invalid(
            "approvers_source must be an object with exactly repo, branch, path"
        )
    repo, branch, path = value["repo"], value["branch"], value["path"]
    if not github.valid_repo(repo):
        raise _invalid("approvers_source.repo must be owner/name")
    if not github.valid_branch(branch):
        raise _invalid("approvers_source.branch must be a plain branch name")
    if not (
        github.valid_source_path(path)
        and path.startswith(_SOURCE_DIR)
        and path.endswith(".txt")
        and len(path) > len(_SOURCE_DIR) + len(".txt")
    ):
        raise _invalid(f"approvers_source.path must be a .txt file under {_SOURCE_DIR}")
    return ApproversSource(repo, branch, path)


def load_config(path: str | os.PathLike[str]) -> Config:
    """Read and validate the JSON configuration file (design 4.2, FR-027).

    Makes no external call and writes nothing. Every failure is
    ``ConfigError("config_invalid")``. A ``~`` inside a JSON value is not
    expanded, so it fails the absolute-path rule (DF-13). A ``state_dir`` on a
    network filesystem is refused; an unreadable mountinfo skips that check.
    """
    try:
        with open(path, "rb") as handle:
            raw = json.loads(handle.read())
    except (
        OSError,
        ValueError,
        RecursionError,
    ):  # ValueError covers bad JSON and UTF-8
        raise _invalid(
            "the configuration file is missing or is not valid JSON"
        ) from None
    if not isinstance(raw, dict):
        raise _invalid("the configuration must be a JSON object")
    unknown = set(raw) - _TOP_KEYS
    if unknown:
        raise _invalid(
            "unknown configuration key: " + ", ".join(sorted(map(str, unknown)))
        )

    if (
        not _is_int(raw.get("schema_version"))
        or raw["schema_version"] != SCHEMA_VERSION
    ):
        raise _invalid("schema_version must be the integer 1")

    enabled = raw.get("enabled", False)
    if not isinstance(enabled, bool):
        raise _invalid("enabled must be a JSON boolean")

    labels = raw.get("labels", {})
    if not isinstance(labels, dict):
        raise _invalid("labels must be an object")
    unknown_labels = set(labels) - _LABEL_KEYS
    if unknown_labels:
        raise _invalid(
            "unknown labels key: " + ", ".join(sorted(map(str, unknown_labels)))
        )
    trigger = _label(labels.get("trigger", DEFAULT_TRIGGER_LABEL), "trigger")
    approval = _label(labels.get("approval", DEFAULT_APPROVAL_LABEL), "approval")
    if trigger == approval:
        raise _invalid("labels.approval must differ from labels.trigger")
    if approval != DEFAULT_APPROVAL_LABEL:
        raise _invalid(
            "labels.approval is the Approved issue field now (R35); remove the key"
        )

    project_id = raw.get("project_id")
    if not isinstance(project_id, str) or _PROJECT_ID.fullmatch(project_id) is None:
        raise _invalid(
            "project_id must match PVT_ followed by 1 to 64 letters, digits, _ or -"
        )

    owner = raw.get("owner_account_id")
    if "owner_account_id" in raw and (
        not _is_int(owner) or not 1 <= owner <= _ACCOUNT_ID_MAX
    ):
        raise _invalid("owner_account_id must be an integer from 1 to 10**20-1")

    excluded = raw.get("approval_excluded_ids", [])
    if not isinstance(excluded, list) or not all(
        _is_int(i) and 1 <= i <= _ACCOUNT_ID_MAX for i in excluded
    ):
        raise _invalid(
            "approval_excluded_ids must be a list of integers from 1 to 10**20-1"
        )

    repo = raw.get("repo", github.REPO)
    if not github.valid_repo(repo):
        raise _invalid("repo must be owner/name (letters, digits, . _ - only)")
    if repo.split("/")[0].lower() not in {org.lower() for org in ALLOWED_ORGS}:
        raise _invalid("repo must belong to IronbellyOrg or IronbellyGroup")

    roles = raw.get("approver_roles", "off")
    if roles not in ("off", "on") or type(roles) is not str:
        raise _invalid('approver_roles must be the string "off" or "on"')
    launch_allowed = raw.get("approval_launch_account_allowed", True)
    if type(launch_allowed) is not bool:
        raise _invalid("approval_launch_account_allowed must be true or false")

    if not _is_abs_path(raw.get("worktree")):
        raise _invalid("worktree must be an absolute path (a ~ is not expanded)")
    if "approvers_file" in raw and "approvers_source" in raw:
        raise _invalid(
            "give exactly one of approvers_file and approvers_source, not both"
        )
    source = (
        _approvers_source(raw["approvers_source"])
        if "approvers_source" in raw
        else None
    )
    ignored = False
    if source is not None:
        named = (source.repo.lower(), source.branch)
        if named != (github.REPO.lower(), RETIRED_SOURCE_BRANCH):
            raise _invalid("approvers_source may only name the retired IronClaude list")
        if roles == "on":
            source, ignored = None, True
    if source is None and "approvers_file" not in raw and roles != "on":
        raise _invalid(
            'approvers_file must be an absolute path, or set approver_roles to "on" '
            "(approvers_source is retired)"
        )
    if "approvers_file" in raw and not _is_abs_path(raw["approvers_file"]):
        raise _invalid("approvers_file must be an absolute path (a ~ is not expanded)")

    if "state_dir" in raw:
        if not _is_abs_path(raw["state_dir"]):
            raise _invalid("state_dir must be an absolute path (a ~ is not expanded)")
        state_dir = Path(raw["state_dir"])
    else:
        state_dir = _default_state_dir()
        if not state_dir.is_absolute():
            raise _invalid("state_dir must be absolute: XDG_STATE_HOME is relative")

    mountinfo = _read_mountinfo()
    if mountinfo is not None and fs_type_of(state_dir, mountinfo) in NETWORK_FS_TYPES:
        raise _invalid("state_dir is on a network filesystem")

    return Config(
        enabled=enabled,
        trigger_label=trigger,
        approval_label=approval,
        project_id=project_id,
        owner_account_id=owner if "owner_account_id" in raw else None,
        worktree=Path(raw["worktree"]),
        approvers_file=Path(raw["approvers_file"]) if "approvers_file" in raw else None,
        state_dir=state_dir,
        approval_excluded_ids=frozenset(excluded),
        repo=repo,
        approver_roles=roles == "on",
        approval_launch_account_allowed=launch_allowed,
        approvers_source=source,
        retired_source_ignored=ignored,
    )


def check_platform() -> None:
    """Raise ``ConfigError("platform_unsupported")`` unless running on Linux."""
    if sys.platform != "linux":
        raise ConfigError(
            "platform_unsupported", "the issue watcher runs on Linux only"
        )


def _approvers_invalid(detail: str) -> ConfigError:
    return ConfigError("approvers_invalid", detail)


def _read_checked_file(path: str | os.PathLike[str]) -> bytes:
    """Return up to ``_APPROVERS_MAX_BYTES + 1`` bytes of a checked approvers file.

    The file must be a regular file (a symlink is refused), owned by the
    effective UID and not group- or other-writable. Any failure is
    ``ConfigError("approvers_invalid")``.
    """
    try:
        st = os.lstat(path)
    except OSError:
        raise _approvers_invalid(
            "the approvers file is missing or unreadable"
        ) from None
    if not stat.S_ISREG(st.st_mode):
        raise _approvers_invalid("the approvers file is not a regular file")
    unreadable = "the approvers file cannot be read as UTF-8 text"
    try:
        # O_NONBLOCK: a FIFO swapped in after lstat must not block the open; the
        # fstat checks below then refuse it (no effect on regular-file reads).
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK)
    except OSError:
        raise _approvers_invalid(unreadable) from None
    # Owner and mode are judged on the open descriptor, and the descriptor must be
    # the inode lstat saw: a writer to the parent directory cannot swap the file
    # between a path check and the open (same pattern as record.py's lock open).
    try:
        try:
            fst = os.fstat(fd)
            if (fst.st_dev, fst.st_ino) != (st.st_dev, st.st_ino):
                raise _approvers_invalid(
                    "the approvers file changed while it was being checked"
                )
            if not stat.S_ISREG(fst.st_mode):
                raise _approvers_invalid("the approvers file is not a regular file")
            if fst.st_uid != os.geteuid():
                raise _approvers_invalid(
                    "the approvers file is not owned by the effective user"
                )
            if fst.st_mode & (stat.S_IWGRP | stat.S_IWOTH):
                raise _approvers_invalid(
                    "the approvers file is group- or other-writable"
                )
            with os.fdopen(fd, "rb", closefd=False) as handle:
                data = handle.read(_APPROVERS_MAX_BYTES + 1)
        except (OSError, ValueError):
            raise _approvers_invalid(unreadable) from None
    finally:
        os.close(fd)
    return data


def parse_approvers(data: bytes, *, allow_empty: bool = False) -> frozenset[int]:
    """Return the approver account ids in ``data`` (design 4.2, FR-027).

    ``data`` must be UTF-8 text of at most ``_APPROVERS_MAX_BYTES`` bytes and hold
    at least one id unless ``allow_empty`` (set when ``approver_roles`` is on).
    Blank lines and lines starting with ``#`` are ignored; any other line must be
    a decimal id. Any failure is ``ConfigError("approvers_invalid")`` with a fixed
    detail that never quotes the input.
    """
    try:
        text = data.decode("utf-8")
    except ValueError:
        raise _approvers_invalid(
            "the approvers file cannot be read as UTF-8 text"
        ) from None
    if len(data) > _APPROVERS_MAX_BYTES:
        raise _approvers_invalid("the approvers file is too large")
    ids: set[int] = set()
    for text_line in text.split("\n"):
        if text_line.strip() == "" or text_line.startswith("#"):
            continue
        if _APPROVER_LINE.fullmatch(text_line) is None:
            raise _approvers_invalid(
                "the approvers file holds a line that is not an account id"
            )
        ids.add(int(text_line))
    if not ids and not allow_empty:
        raise _approvers_invalid("the approvers file holds no account id")
    return frozenset(ids)


def validate_approvers(
    path: str | os.PathLike[str], *, allow_empty: bool = False
) -> frozenset[int]:
    """Return the approver account ids in the file at ``path`` (design 4.2, FR-027)."""
    return parse_approvers(_read_checked_file(path), allow_empty=allow_empty)


def approvers_summary(
    path: str | os.PathLike[str], *, allow_empty: bool = False
) -> tuple[str, int]:
    """Return the file's mtime as a UTC ``Z`` string and its id count (R10)."""
    count = len(validate_approvers(path, allow_empty=allow_empty))
    mtime = datetime.fromtimestamp(os.stat(path).st_mtime, tz=timezone.utc)
    return mtime.strftime(_UTC_TS_FORMAT), count


def validate_setup(config: Config) -> frozenset[int]:
    """Check the worktree, then the approvers file; return the approver ids.

    Without a local file only the worktree is checked here (no call is made): a source
    list is read from GitHub by ``load_approvers`` inside the cycle and a roles-only
    config has no list, so the ids are empty.
    """
    if not os.path.isdir(config.worktree):
        raise ConfigError(
            "worktree_invalid", "the worktree is not an existing directory"
        )
    if config.approvers_file is None:
        return frozenset()
    return validate_approvers(config.approvers_file, allow_empty=config.approver_roles)


APPROVERS_STALE_S = 3600
"""Longest age, in seconds, of the saved copy of the approvers list that may stand in
for a failed read (issue 900, owner decision). The age is taken from the fetch time
stored in the copy, never from the file's mtime."""

APPROVERS_CACHE_FILE = "approvers-cache.json"
_CACHE_SCHEMA = 1
_COMMIT_SHAPE = re.compile(r"[0-9a-f]{40}")


@dataclass(frozen=True)
class ApproversResult:
    """The static approver ids of one load and where they came from (issue 900)."""

    ids: frozenset[int]
    commit: str | None
    """The branch tip commit the list was read at; None for a local file."""
    origin: str
    """``file`` (a local file), ``fresh`` (read now), ``stale`` (the saved copy) or
    ``none`` (a roles-only config)."""
    age_s: int
    """Seconds since the saved copy was fetched; 0 for ``file`` and ``fresh``."""


def _source_identity(source: ApproversSource) -> dict[str, str]:
    """The (repo, branch, path) a saved copy was read from, as stored in the copy."""
    return {"repo": source.repo, "branch": source.branch, "path": source.path}


def _save_approvers_cache(
    state_dir: Path,
    source: ApproversSource,
    blob: github.ApproversBlob,
    now: datetime,
) -> None:
    """Save the list as the copy a later failed read may use; a failed write is ignored.

    One JSON object (schema, source, commit, fetch time, text), written at 0600 to a
    new file and renamed over the old copy. No copy only means no stale fallback.
    """
    raw = {
        "schema": _CACHE_SCHEMA,
        "source": _source_identity(source),
        "commit": blob.commit,
        "fetched_at": format_utc(now),
        "text": blob.data.decode("utf-8"),
    }
    tmp = state_dir / f"{APPROVERS_CACHE_FILE}.{uuid4().hex}.tmp"
    try:
        fd = os.open(
            tmp,
            os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC,
            0o600,
        )
        with os.fdopen(fd, "wb") as handle:
            handle.write(json.dumps(raw, sort_keys=True).encode("ascii") + b"\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, state_dir / APPROVERS_CACHE_FILE)
    except OSError:
        try:
            os.unlink(tmp)
        except OSError:
            pass


def _stale_approvers(
    config: Config, source: ApproversSource, now: datetime
) -> ApproversResult | None:
    """The saved copy when it is checked, parsed again and not older than the limit.

    The file must pass the owner, mode and no-symlink checks of ``_read_checked_file``;
    the copy must name the configured source (repo, branch and path), so a copy read
    from an earlier source is never used after the config is repointed; the cached
    text is parsed like fresh text (cached ids are never trusted unparsed); the age
    comes from the stored fetch time and must be 0 to ``APPROVERS_STALE_S`` (a time
    in the future is refused). Anything else is None.
    """
    try:
        raw = json.loads(_read_checked_file(config.state_dir / APPROVERS_CACHE_FILE))
        commit, text = raw["commit"], raw["text"]
        if (
            raw["schema"] != _CACHE_SCHEMA
            or raw["source"] != _source_identity(source)
            or not isinstance(commit, str)
            or _COMMIT_SHAPE.fullmatch(commit) is None
            or not isinstance(text, str)
        ):
            return None
        age = (now - parse_utc(raw["fetched_at"])).total_seconds()
        if not 0 <= age <= APPROVERS_STALE_S:
            return None
        ids = parse_approvers(text.encode("utf-8"), allow_empty=config.approver_roles)
    except (ConfigError, ValueError, TypeError, KeyError, RecursionError):
        return None
    return ApproversResult(ids, commit, "stale", int(age))


def load_approvers(
    config: Config,
    runner: Runner,
    timeout_for: Callable[[], float | None],
    now: datetime,
    *,
    write_cache: bool,
) -> ApproversResult:
    """Resolve the static approver ids of ``config`` (issue 900); fail closed.

    A roles-only config gives no ids and makes no call (origin ``none``).
    File mode reads and checks the local file (origin ``file``). Source mode reads
    the list file from the trusted branch with one shared ``gh`` call (the caller
    counts it through ``timeout_for``) and parses it (origin ``fresh``); with
    ``write_cache`` it also saves the copy of ``_save_approvers_cache``. When the
    read or the text is unusable, a saved copy no older than ``APPROVERS_STALE_S``
    is used (origin ``stale``); otherwise ``ConfigError("approvers_unreadable")``
    for a failed read, or ``ConfigError("approvers_invalid")`` for bad text.
    """
    source = config.approvers_source
    if source is None:
        if config.approvers_file is None:
            return ApproversResult(frozenset(), None, "none", 0)
        ids = validate_approvers(
            config.approvers_file, allow_empty=config.approver_roles
        )
        return ApproversResult(ids, None, "file", 0)
    read = github.read_approvers_source(
        runner, timeout_for, repo=source.repo, branch=source.branch, path=source.path
    )
    blob = read.value
    if isinstance(blob, github.ApproversBlob):
        try:
            ids = parse_approvers(blob.data, allow_empty=config.approver_roles)
        except ConfigError as exc:
            failure = exc
        else:
            if write_cache:
                _save_approvers_cache(config.state_dir, source, blob, now)
            return ApproversResult(ids, blob.commit, "fresh", 0)
    else:
        failure = ConfigError(
            "approvers_unreadable",
            f"the approvers list could not be read from GitHub ({read.kind})",
        )
    stale = _stale_approvers(config, source, now)
    if stale is None:
        raise failure
    return stale


def approver_policy(
    config: Config,
    static_ids: frozenset[int],
    *,
    launch_ids: frozenset[int],
) -> predicates.ApproverPolicy:
    """Build the approver policy for ``config``: the one seam issue 900 changes.

    Without a local file (a source list or a roles-only config) nothing was listed for
    this host by hand, so the launch accounts are dropped from the list ids: a host
    signed in as a listed approver does not approve its own launches by that list. On
    a roles-only config it still can by role, when ``approval_launch_account_allowed``
    is not set to false; a config that reads the source list has roles off, so there
    it cannot. File mode keeps its hand-listing rule.
    """
    if config.approvers_file is None:
        static_ids = static_ids - launch_ids
    return predicates.ApproverPolicy(
        repo=config.repo,
        static_ids=static_ids,
        excluded_ids=config.approval_excluded_ids,
        launch_ids=launch_ids,
        role_rule="on" if config.approver_roles else "off",
        launch_by_role=config.approval_launch_account_allowed,
        drop_launch_from_static=config.approvers_file is None,
    )


def roster_report(
    config: Config,
    static_ids: frozenset[int],
    runner: Runner,
    timeout_for: Callable[[], float | None],
    *,
    read: bool,
    clock: Clock | None = None,
) -> list[str]:
    """Return every operator line about the approvers; the one owner of them (DD-9).

    Writes nothing. ``read`` False makes no GitHub call. ``read`` True reads the
    role holders once with the role rule forced ``on`` (the configuration is not
    changed), so ``--roles`` works while the key is off. Only ids and closed words
    appear (NFR-005).
    """
    owner = config.owner_account_id
    roles_on = config.approver_roles
    where = (
        "approvers_source" if config.approvers_source is not None else "approvers_file"
    )
    lines = [
        "approvers: maintain and admin role holders only"
        if config.roles_only
        else f"{where} static_ids: {len(static_ids)}",
        f"approver_roles: {'on' if roles_on else 'off'}",
    ]
    if owner is None:
        lines.append("launch_account: unknown")
    elif owner not in config.approval_excluded_ids:
        if owner in static_ids:
            kind = "static_list_ignored" if config.approvers_source else "static_list"
            lines.append(f"warning: approver_is_launch_account ({kind})")
    warnings: list[str] = []
    if roles_on and owner is None:
        warnings.append("warning: owner_account_id_unset")
    if read:
        lines.extend(
            _roster_read_lines(config, static_ids, runner, timeout_for, clock, warnings)
        )
    else:
        policy = approver_policy(config, static_ids, launch_ids=_owner_ids(config))
        if not _anyone_approves(
            config, predicates.ApproverSnapshot(policy), static_ids
        ):
            warnings.append("warning: no_approver_evidence")
    return lines + warnings


def _owner_ids(config: Config) -> frozenset[int]:
    """The launch account named by the config, as a set."""
    owner = config.owner_account_id
    return frozenset() if owner is None else frozenset({owner})


def _anyone_approves(
    config: Config, snap: predicates.ApproverSnapshot, ids: frozenset[int]
) -> bool:
    """True when one of ``ids`` may approve under the config's own roles setting."""
    rule = "on" if config.approver_roles else "off"
    own = replace(snap, policy=replace(snap.policy, role_rule=rule))
    return any(predicates.verdict(own, i).allowed for i in ids)


def _roster_read_lines(
    config: Config,
    static_ids: frozenset[int],
    runner: Runner,
    timeout_for: Callable[[], float | None],
    clock: Clock | None,
    warnings: list[str],
) -> list[str]:
    """The lines of one role read; appends its warnings to ``warnings``."""
    clock = clock or SystemClock()
    owner = config.owner_account_id
    policy = replace(
        approver_policy(config, static_ids, launch_ids=_owner_ids(config)),
        role_rule="on",
    )
    snap = github.approver_snapshot(
        policy,
        runner,
        github.bounded_timeout_for(timeout_for, clock.now, github.ROLE_READ_TOTAL_S),
        now=clock.now(),
    )
    readable = snap.role_state == "ok"
    kind = snap.role_read_kind
    holders = snap.role_ids or frozenset()
    lines: list[str] = []
    if readable:
        lines.append(f"approver_roles_read: readable ({len(holders)} holders)")
        if not config.roles_only:
            missing = sorted(i for i in static_ids if i not in holders)
            lines.append(f"approvers_file_ids_without_role: {len(missing)}")
            lines.extend(f"approvers_file_id_without_role: {i}" for i in missing)
        # Gains and losses come from the one membership function: the same role
        # ids judged once with the rule off over today's list, and once with it on
        # over the list that stays. Role approval drops the retired source list.
        off = replace(snap, policy=replace(policy, role_rule="off"))
        kept = frozenset() if config.approvers_source is not None else static_ids
        on = replace(
            snap,
            policy=replace(
                approver_policy(config, kept, launch_ids=_owner_ids(config)),
                role_rule="on",
            ),
        )
        gains: list[int] = []
        loses: list[int] = []
        for i in sorted(static_ids | holders):
            before = predicates.verdict(off, i).allowed
            after = predicates.verdict(on, i).allowed
            if after and not before:
                gains.append(i)
            elif before and not after:
                loses.append(i)
        lines.append(f"approver_gains_authority_count: {len(gains)}")
        lines.extend(f"approver_gains_authority: {i}" for i in gains)
        lines.append(f"approver_loses_authority_count: {len(loses)}")
        lines.extend(f"approver_loses_authority: {i}" for i in loses)
    else:
        if kind == "cannot_list":
            lines.append("approver_roles_read: token cannot list")
        else:
            lines.append(f"approver_roles_read: unreadable ({kind})")
        if not config.roles_only:
            lines.append(f"approvers_file_ids_without_role: unknown ({kind})")
        lines.append(f"transition: incomplete ({kind})")
    if not _anyone_approves(config, snap, static_ids | holders):
        warnings.append("warning: no_approver_evidence")
    if config.approver_roles and not readable:
        warnings.append("warning: approver_roles_on_unreadable")
    if (
        config.roles_only
        and readable
        and owner is not None
        and predicates.verdict(snap, owner).allowed
    ):
        warnings.append("warning: approver_is_launch_account (role)")
    return lines


class Clock(Protocol):
    """Wall and monotonic time; every time read in a cycle goes through it."""

    def now(self) -> datetime:
        """Return the current time as a timezone-aware UTC datetime."""
        ...

    def monotonic(self) -> float:
        """Return a monotonic reading in seconds."""
        ...


class SystemClock:
    """The real ``Clock``."""

    def now(self) -> datetime:
        return utc_now()

    def monotonic(self) -> float:
        return time.monotonic()


class Deadline:
    """The cycle's time budget (design 8.5): 240 s, a 5 s floor, a 120 s launch cutoff."""

    def __init__(self, clock: Clock, total: float = DEADLINE_TOTAL_S) -> None:
        self._clock = clock
        self._total = float(total)
        self._start = clock.monotonic()

    def elapsed(self) -> float:
        """Seconds since the deadline was created."""
        return self._clock.monotonic() - self._start

    def remaining(self) -> float:
        """Seconds left, never below zero."""
        return max(0.0, self._total - self.elapsed())

    def timeout_for(self, configured: float) -> float | None:
        """Return the lesser of ``configured`` and the time left.

        None when fewer than ``GH_FLOOR_S`` seconds remain: the call must not
        start, and the caller must test for None before it calls a ``Runner``.
        """
        left = self.remaining()
        if left < GH_FLOOR_S:
            return None
        return min(float(configured), left)

    def launch_allowed(self) -> bool:
        """False once more than ``LAUNCH_CUTOFF_S`` seconds have elapsed."""
        return self.elapsed() <= LAUNCH_CUTOFF_S


@dataclass(frozen=True)
class Deps:
    """Everything ``run_cycle`` needs, injected (design 5.4, DF-45)."""

    runner: Runner
    store: Store
    launcher: Launcher
    clock: Clock
    audit: audit.AuditLog
    config: Config
    which: Callable[[str], str | None]
    host: str
    new_operation_id: Callable[[datetime], str] = launch.new_operation_id


@dataclass(frozen=True)
class CycleResult:
    """What one cycle did: the exit code, the cycle reason and the lines written."""

    exit_code: int
    reason: str
    cycle_id: str
    launched_issue: int | None = None
    would_launch: int | None = None
    probe: str | None = None
    lines: tuple[dict, ...] = ()
    attempted_issue: int | None = None
    """The issue whose launch ended with an unknown outcome (R26); None otherwise."""
    cancelled_approvals: tuple[tuple[int, int], ...] = ()
    """Each ``(issue, approval event id)`` this cycle skipped as ``edited_after_approval``
    at the candidate check (issue 775); the retry re-check reports none."""
    own_login: str | None = None
    """The login the cycle read; never printed and never written to the notes file."""


# Exit precedence (design 4.3, OD-10).
_PRECEDENCE = (2, 6, 7, 5, 3, 4)
_LOCK_HELD_EXIT = 75


def resolve_exit(conditions: frozenset[int]) -> int:
    """Return the exit code for a set of raised exit conditions.

    The first present of 2, 6, 7, 5, 3, 4; else 75 only when it is the sole
    condition; else 0. This is the only place conditions are combined.
    """
    for code in _PRECEDENCE:
        if code in conditions:
            return code
    if set(conditions) - {0} == {_LOCK_HELD_EXIT}:
        return _LOCK_HELD_EXIT
    return 0


def exit_for(reason: str) -> int:
    """Return the exit code of ``reason`` from ``audit.REASON_TABLE`` (DF-41)."""
    return audit.REASON_TABLE[reason][1]


# --- Part 2: the poll cycle (design section 6.2, steps 1 to 15) ---------------

_LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}")
_RATE_CLAMP = timedelta(seconds=github.RATE_LIMIT_MAX_WAIT_S)


class _Skip(Exception):
    """One issue is skipped with ``reason``; the cycle goes on."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


_DEFINITE_NO = frozenset(
    {"revalidation_failed", "assigned_other", "unassigned", "project_mismatch"}
)
"""Skips of ``_replay``'s revalidation that are a person's action (D-3, M-09): the
allowance is closed. ``budget_exhausted`` and ``implement_source_*`` are not in it."""


def _labels_after(events: Iterable[Any], present: Iterable[str]) -> set[str]:
    """``present`` minus every label whose newest label event is ``unlabeled``.

    Newest is by ``created_at``. Timestamps have one-second resolution and the API
    gives no tie order, so on a tie ``unlabeled`` wins: the safe reading closes the
    allowance, the other would replay with a label a person just took off.
    """
    newest: dict[str, tuple[Any, bool]] = {}
    for ev in events:
        key = (ev.created_at, ev.event == "unlabeled")
        if ev.label not in newest or key > newest[ev.label]:
            newest[ev.label] = key
    return {x for x in present if not newest.get(x, (None, False))[1]}


class _Transient(Exception):
    """A re-read call timed out or failed with a 5xx (``failed``, FR-014)."""


class _Stop(Exception):
    """The cycle ends with the cycle-level ``reason`` (design 6.2 "Stop").

    ``stamp`` says whether the candidate being examined still gets a
    ``considered`` stamp: yes after a launch-step stop, no when a read failed.
    """

    def __init__(self, reason: str, stamp: bool = False) -> None:
        super().__init__(reason)
        self.reason = reason
        self.stamp = stamp


@dataclass
class _Cand:
    """One candidate under examination."""

    n: int
    issue: DiscoveredIssue | None
    entry: Entry | None
    approval: ApprovalResult | None = None
    item: predicates.ProjectItem | None = None  # the live Project item examined
    launching: bool = False  # True once the issue passed every GitHub check
    # The Status the watcher had stored for the issue before this cycle (issue 891).
    seen_prior: tuple[str, datetime] | None = None
    # What undoes a re-arm: the removed ``claimed`` entry and the old floor.
    undo: tuple[Entry, datetime | None] | None = None
    marked: bool = False  # True while ``mark_pending`` is in the document
    # Who allowed or denied the approval, from the verdict (closed words only).
    approver_source: str | None = None
    approver_detail: str | None = None


class _LastResult:
    """A ``Runner`` that keeps the last ``CommandResult`` (G1 headers, DF-35)."""

    def __init__(self, runner: Runner) -> None:
        self._runner = runner
        self.last: CommandResult | None = None

    def run(
        self, argv: list[str], timeout: float, *, cwd: str | None = None
    ) -> CommandResult:
        self.last = self._runner.run(argv, timeout, cwd=cwd)
        return self.last


class _Cycle:
    """The state of one ``run_cycle`` call; every step is one method."""

    def __init__(
        self, deps: Deps, dry_run: bool, deadline: Deadline | None = None
    ) -> None:
        self.deps = deps
        self.dry_run = dry_run
        self.cycle_id = uuid4().hex
        self.deadline = Deadline(deps.clock) if deadline is None else deadline
        self.cancelled: list[tuple[int, int]] = []  # (issue, approval event id)
        self.budget = github.CallBudget()
        self.lines: list[dict] = []
        self.conds: list[tuple[str, int]] = []  # (reason, exit) of each condition
        self.login: str | None = None
        self.account_id: int | None = None
        self.approvers: frozenset[int] = frozenset()
        self.approvers_commit: str | None = None  # source mode: the branch tip read
        self.snapshot = predicates.ApproverSnapshot.static(
            (), deps.config.approval_excluded_ids
        )
        self.doc: StoreDoc | None = None
        self.dirty = False
        self.stop_reason: str | None = None
        self.discovery_count: int | None = None
        self.clock_skew_s: int | None = None
        self.discovered: tuple[DiscoveredIssue, ...] | None = None
        self.examined: list[int] = []
        self.halt = False
        self.launched_issue: int | None = None
        self.attempted_issue: int | None = None
        self.would_launch: int | None = None
        self.would_retry = False  # a dry-run replay report: not a shadow launch
        self.shadow: record.DryRunDoc | None = None
        self.shadow_reset = False
        self.blocker_reads = 0  # "blocked by" requests made (issue 999)
        self.blocker_warned: set[int] = set()  # issues warned about an unread list

    # -- small helpers -------------------------------------------------------

    def now(self) -> datetime:
        return self.deps.clock.now()

    def _ts(self) -> str:
        return format_utc(self.now())

    def _tf(self) -> float | None:
        """Timeout of the next per-issue ``gh`` call (None: none may start)."""
        return self.deadline.timeout_for(GH_TIMEOUT_S)

    def _tf_shared(self) -> float | None:
        """As ``_tf`` for G1 and G2, counting a started call in ``gh_calls``."""
        timeout = self.deadline.timeout_for(GH_TIMEOUT_S)
        if timeout is not None:
            self.budget.spend_shared()
        return timeout

    def _cond(self, reason: str) -> None:
        self.conds.append((reason, exit_for(reason)))

    def _stopped(self, reason: str) -> None:
        self.stop_reason = reason
        self._cond(reason)

    def _exit(self) -> int:
        return resolve_exit(frozenset(code for _, code in self.conds))

    def _set(self, doc: StoreDoc) -> None:
        self.doc = doc
        self.dirty = True

    def _save(self) -> None:
        try:
            self.deps.store.save(self.doc)  # type: ignore[arg-type]
        except OSError:
            raise _Stop("state_dir_unwritable") from None
        self.dirty = False

    def _warn(self, reason: str, **fields: int | str | None) -> None:
        self.lines.append(
            audit.warning_line(
                ts=self._ts(),
                host=self.deps.host,
                login=self.login,
                cycle_id=self.cycle_id,
                dry_run=self.dry_run,
                reason=reason,
                **fields,
            )
        )

    def _decision(
        self,
        reason: str,
        issue: int,
        state: str | None,
        approver_id: int | None,
        event_id: int | None,
        approved_at: datetime | None,
        note: str | None = None,
        approver_source: str | None = None,
        approver_detail: str | None = None,
    ) -> dict:
        kind = (
            self.snapshot.role_read_kind
            if approver_detail == "roles_unreadable"
            else None
        )
        return audit.decision_line(
            approver_source=approver_source,
            approver_detail=approver_detail,
            role_read_kind=kind,
            ts=self._ts(),
            host=self.deps.host,
            login=self.login,
            cycle_id=self.cycle_id,
            dry_run=self.dry_run,
            reason=reason,
            issue=issue,
            state=None if self.dry_run else state,  # a dry-run writes no entry
            approver_id=approver_id,
            approval_event_id=event_id,
            approved_at=None if approved_at is None else format_utc(approved_at),
            note=note,
        )

    def _issue_line(self, c: _Cand, reason: str, state: str | None = None) -> None:
        a, e = c.approval, c.entry
        if a is not None:
            ids = (a.approver_id, a.approval_event_id, a.approved_at)
        elif e is not None:
            ids = (e.approver_id, e.approval_event_id, e.approved_at)
        else:
            ids = (None, None, None)
        reapproved = (
            a is not None
            and e is not None
            and e.approval_event_id is not None
            and e.approval_event_id != a.approval_event_id
        )
        note = "re-approved" if reapproved else None
        self.lines.append(
            self._decision(
                reason,
                c.n,
                state,
                *ids,
                note,
                c.approver_source,
                c.approver_detail,
            )
        )

    def _rate_stop(self) -> _Stop:
        """A rate limit with no header to read: clamp to 3600 s (DF-51, C22)."""
        assert self.doc is not None
        when = self.now() + _RATE_CLAMP
        self._set_guessed_wait(when)
        return _Stop("rate_limit_clamped")

    def _set_guessed_wait(self, when: datetime) -> None:
        """Store a wait no header gave, marked so it stays with this repository."""
        assert self.doc is not None
        if not self.dry_run:
            record.mark_guessed_wait(self.deps.store.state_dir, when)
        self._set(record.set_next_permitted(self.doc, when))

    def _origin_ok(self, timeout: float) -> bool:
        """Run the origin check with a ``timeout`` the caller took from the deadline.

        True when the origin is the fork. The caller tests the deadline first
        (``Deadline.timeout_for`` is None when no time is left) and never passes
        None, so a ``Runner`` never gets one (design 8.5).
        """
        worktree = self.deps.config.worktree
        repo = self.deps.config.repo
        return launch.check_origin(self.deps.runner, worktree, timeout, repo) is None

    # -- the cycle -----------------------------------------------------------

    def run(self) -> CycleResult:
        deps = self.deps
        try:
            if not deps.config.enabled and not self.dry_run:
                raise _Stop("not_enabled")
            try:
                self.approvers = validate_setup(deps.config)
                self.snapshot = predicates.ApproverSnapshot.static(
                    self.approvers, deps.config.approval_excluded_ids
                )
            except ConfigError as exc:
                raise _Stop(exc.reason) from None
        except _Stop as stop:
            self._stopped(stop.reason)
            return self._conclude(locked=False)
        try:
            with deps.store.lock():
                self._locked_body()
                return self._conclude(locked=True)
        except LockHeld:
            self._stopped("lock_held")
        except LockError as exc:
            self._stopped(exc.reason)
        return self._conclude(locked=False)

    def _locked_body(self) -> None:
        try:
            self._steps()
        except _Stop as stop:
            self._stopped(stop.reason)
        self._commit()

    def _load_source_approvers(self) -> None:
        """Source mode: read the approvers list once, as one shared call (issue 900).

        A refusal stops the cycle with its closed reason. A saved copy inside the
        stale window is used with one ``approvers_stale`` warning. A dry-run saves
        no copy. File mode has already read its file in ``run``.
        """
        config = self.deps.config
        if config.approvers_source is None:
            return
        try:
            got = load_approvers(
                config,
                self.deps.runner,
                self._tf_shared,
                self.now(),
                write_cache=not self.dry_run,
            )
        except ConfigError as exc:
            raise _Stop(exc.reason) from None
        self.approvers = got.ids
        self.approvers_commit = got.commit
        if got.origin == "stale":
            self._warn(
                "approvers_stale",
                approvers_commit=got.commit,
                approvers_age_s=got.age_s,
            )

    def _steps(self) -> None:
        if self.deps.store.disabled():
            raise _Stop("disabled")
        self._load()
        self._login_step()
        timeout = self.deadline.timeout_for(GIT_TIMEOUT_S)
        if timeout is None:
            # Gate C fix C-1: no time left is not a mismatch. The origin check is
            # a shared call, so design 8.5 gives exit 3 gh_timeout (no git call).
            raise _Stop("gh_timeout")
        if not self._origin_ok(timeout):
            raise _Stop("origin_mismatch")
        self._load_source_approvers()
        # One role read per cycle, in memory only. A failed read leaves a snapshot
        # that denies a role-only actor; with a list the cycle goes on (FR-018), and
        # a roles-only config stops after the sweep (issue 1715).
        launch_ids = frozenset(
            i for i in (self.account_id, self.deps.config.owner_account_id) if i
        )
        policy = approver_policy(
            self.deps.config, self.approvers, launch_ids=launch_ids
        )
        capture = _LastResult(self.deps.runner)
        self.snapshot = github.approver_snapshot(
            policy,
            capture,
            github.bounded_timeout_for(
                self._tf_shared, self.now, github.ROLE_READ_TOTAL_S
            ),
            now=self.now(),
        )
        snap = self.snapshot
        stop: str | None = None
        wait: datetime | None = None
        if snap.policy.role_rule == "on" and snap.role_state in (
            "unreadable",
            "rate_limited",
        ):
            wait_s = snap.wait_s if snap.role_state == "rate_limited" else None
            if self.deps.config.roles_only:
                # no list to fall back on: nobody could be approved
                stop = "approvers_unreadable"
                if snap.role_state == "rate_limited" and capture.last is not None:
                    now = self.now()
                    wait, stop = github.rate_limit_wait(capture.last, now)
                    wait_s = int((wait - now).total_seconds())
            self._warn(
                github.ROLE_UNREADABLE_REASON,
                role_read_kind=snap.role_read_kind,
                wait_s=wait_s,
            )
        self._sweep()
        if stop is not None:
            if wait is not None:
                assert self.doc is not None
                if stop == "rate_limit_clamped":
                    self._set_guessed_wait(wait)
                else:
                    self._set(record.set_next_permitted(self.doc, wait))
            raise _Stop(stop)
        issues = self._discover()
        by_number = {i.number: i for i in issues}
        if self.dry_run:
            self.shadow, self.shadow_reset = record.load_dry_run(
                self.deps.store.state_dir
            )
            if self.shadow_reset:
                self._warn("dry_run_shadow_reset")
            considered = self.shadow.considered
        else:
            assert self.doc is not None
            considered = self.doc.considered
        order = predicates.eligibility_order(issues, considered)[:MAX_CANDIDATES]
        self._recover_unknown()  # W11: an old unknown entry before any new work
        self._candidates(order, by_number)

    def _load(self) -> None:
        store = self.deps.store
        try:
            doc = store.load()
        except StoreError as exc:
            raise _Stop(exc.reason) from None
        self.doc = doc
        if not self.dry_run and getattr(store, "migrated", False):
            self._save()  # DF-17: only a real cycle saves the migrated store
        wait = doc.next_permitted_at
        if wait is not None and self.now() < wait:
            # a guessed wait keeps its own word, so the sweep does not spread it
            guessed = record.is_guessed_wait(store.state_dir, wait)
            raise _Stop("rate_limit_clamped" if guessed else "rate_limited")

    def _login_step(self) -> None:
        cfg = self.deps.config
        capture = _LastResult(self.deps.runner)
        read = github.user(capture, self._tf_shared)
        if read.reason is not None:
            if read.kind == "rate_limited" and capture.last is not None:
                assert self.doc is not None
                when, reason = github.rate_limit_wait(capture.last, self.now())
                if reason == "rate_limit_clamped":
                    self._set_guessed_wait(when)
                else:
                    self._set(record.set_next_permitted(self.doc, when))
                raise _Stop(reason)
            raise _Stop(read.reason)
        who = read.value
        if _LOGIN.fullmatch(who.login) is None:  # type: ignore[union-attr]
            raise _Stop("login_invalid")
        self.login = who.login  # type: ignore[union-attr]
        self.account_id = who.account_id  # type: ignore[union-attr]
        if cfg.owner_account_id is not None and cfg.owner_account_id != who.account_id:  # type: ignore[union-attr]
            raise _Stop("account_id_mismatch")
        server = who.server_date  # type: ignore[union-attr]
        if server is not None:
            skew = abs((server - self.now()).total_seconds())
            self.clock_skew_s = int(round(skew))  # S 100: on the cycle line every cycle
            if skew > SKEW_WARN_S:  # only the warning line has a threshold
                self._warn("clock_skew", clock_skew_s=self.clock_skew_s)

    def _sweep(self) -> None:
        assert self.doc is not None
        doc, changed = record.sweep(self.doc, self.now())
        if changed:
            self._set(doc)  # a dry-run keeps it in memory only
        for e in changed:
            self.lines.append(
                self._decision(
                    e.last_reason or "pending_orphan",
                    e.issue,
                    "abandoned",
                    e.approver_id,
                    e.approval_event_id,
                    e.approved_at,
                )
            )

    def _discover(self) -> tuple[DiscoveredIssue, ...]:
        cfg = self.deps.config
        read = github.discover(
            self.deps.runner,
            cfg.trigger_label,
            self.login or "",
            self._tf_shared,
            repo=cfg.repo,
        )
        if read.reason is not None:
            if read.kind == "rate_limited":
                raise self._rate_stop()
            raise _Stop(read.reason)
        issues: tuple[DiscoveredIssue, ...] = read.value  # type: ignore[assignment]
        self.discovered = issues
        self.discovery_count = len(issues)
        if len(issues) >= DISCOVERY_WARN:
            self._warn("discovery_count", discovery_count=len(issues))
        return issues

    # -- candidates (steps 10 and 11) ------------------------------------------

    def _candidates(
        self, order: list[int], by_number: dict[int, DiscoveredIssue]
    ) -> None:
        for n in order:
            if self.halt:
                break
            assert self.doc is not None
            # W13 stage 2: a compact row gets its full entry back before it is examined
            if n in self.doc.completed:
                self._set(record.rehydrate(self.doc, n))
            c = _Cand(n, by_number[n], self.doc.entries.get(n))
            try:
                reason, state = self._examine(c)
            except _Skip as skip:
                self._undo_rearm(c)
                reason, state = skip.reason, None
            except _Stop as stop:
                self._undo_rearm(c)
                # Gate C fix C-2 (strict DF-41): the candidate that ends the cycle
                # gets no decision line; the cycle line carries the stop reason.
                if stop.stamp:
                    self.examined.append(n)
                raise
            self._issue_line(c, reason, state)
            if reason != "budget_exhausted":
                self.examined.append(n)
            if c.launching:
                self.halt = True  # S1: nothing after a launch-step outcome (DF-50)

    def _val(self, read: github.Read, fallback: str | None = None) -> object:
        """Return the value of a per-issue read, or raise the skip or the stop."""
        if read.reason is None:
            return read.value
        if read.kind == "rate_limited":
            raise self._rate_stop()
        if read.kind == "scope_missing":
            raise _Stop("project_read_failed")
        if read.kind == "budget_exhausted":
            raise _Skip("budget_exhausted")
        raise _Skip(fallback or read.reason)

    def _events(
        self, n: int, fallback: str | None = None, *, reserved: bool = False
    ) -> tuple[predicates.LabelEvent, ...]:
        """The label events plus the ``Approved`` field events of issue ``n`` (R35)."""
        d = self.deps

        def check(read: github.Read) -> object:
            return self._rv(read) if reserved else self._val(read, fallback)

        # One after the other: a failed first read stops the cycle before the second.
        repo = d.config.repo
        label_events = check(
            github.events(
                d.runner, self.budget, n, self._tf, reserved=reserved, repo=repo
            )
        )
        field_events = check(
            github.approval_events(
                d.runner, self.budget, n, self._tf, reserved=reserved, repo=repo
            )
        )
        return predicates.merge_approval_events(label_events, field_events)  # type: ignore[arg-type]

    def _hit(
        self,
        markers: object,
        pending_at: datetime | None,
        approved_at: datetime | None,
        rearmed_at: datetime | None = None,
    ) -> bool:
        """True when an own marker is in the window; never without a floor.

        ``rearmed_at`` (issue 891) is the re-arm time of the issue: the five-minute
        skew of the pending window must not admit a marker an earlier run posted
        before the re-arm, so only a marker at or after it can confirm. The
        comparison is ``>=`` because the store keeps the re-arm time in whole
        seconds and GitHub stamps comments in whole seconds: a genuine marker
        created in the same second as the re-arm compares equal. An earlier run's
        marker cannot share that second, because a ``claimed`` entry needs an
        earlier cycle to have seen the marker before the re-arm could happen.
        """
        if pending_at is None and approved_at is None:
            return False
        return any(
            predicates.marker_in_window(
                m,
                own_login=self.login or "",
                pending_at=pending_at,
                approved_at=approved_at,
            )
            and (rearmed_at is None or predicates.marker_time(m) >= rearmed_at)
            for m in markers  # type: ignore[attr-defined]
        )

    def _day_cap_reached(self) -> bool:
        assert self.doc is not None
        now = self.now()
        used = record.day_cap_count(self.doc, now)
        if self.shadow is not None:
            window = record.DAY_CAP_WINDOW
            used += sum(
                1 for t in self.shadow.shadow_launches if now - window < t <= now
            )
        return used >= DAY_CAP

    def _approve(
        self, c: _Cand, events: object, fallback: str | None = None
    ) -> ApprovalResult:
        assert self.doc is not None
        assert c.issue is not None
        cfg = self.deps.config
        result = predicates.approval_of(
            events,  # type: ignore[arg-type]
            labels_now=predicates.with_approval_field(
                c.issue.labels,
                events,  # type: ignore[arg-type]
            ),
            trigger_label=cfg.trigger_label,
            approval_label=cfg.approval_label,
            snapshot=self.snapshot,
            store_created_at=self.doc.created_at,
        )
        c.approver_source = result.approver_source
        c.approver_detail = result.approver_detail
        if not result.approved:
            raise _Skip(fallback or result.reason or "not_approved")
        c.approval = result
        return result

    def _claim(self, c: _Cand, approval: ApprovalResult | None) -> tuple[str, str]:
        assert self.doc is not None
        self._set(record.mark_claimed(self.doc, c.n, self.now(), approval))
        return "claimed", "claimed"

    def _reclaim(self, c: _Cand, fallback: str) -> tuple[str, str]:
        """A tombstone or a ``failed`` entry in backoff: find the approval floor."""
        d = self.deps
        markers = self._val(
            github.marker_comments(
                d.runner, self.budget, c.n, self._tf, repo=d.config.repo
            )
        )
        events = self._events(c.n, fallback)
        approval = self._approve(c, events, fallback)
        if self._hit(markers, None, self._floor(c.n, approval.approved_at)):
            return self._claim(c, approval)
        raise _Skip(fallback)

    def _floor(self, n: int, approved_at: datetime | None) -> datetime | None:
        """The marker floor of issue ``n``: the approval or a later re-arm (B1)."""
        assert self.doc is not None
        armed = self.doc.rearmed.get(n)
        if armed is None or approved_at is None:
            return approved_at
        return max(approved_at, armed)

    def _observe(self, c: _Cand, items: object) -> predicates.ProjectItem | None:
        """Record the live item's Status (never Implement) and return the item."""
        assert self.doc is not None
        item = predicates.live_item(items, self.deps.config.project_id)  # type: ignore[arg-type]
        if item is not None and item.status_name not in (None, "Implement"):
            numbers = [i.number for i in self.discovered or ()]
            self._set(
                record.set_seen_status(
                    self.doc, c.n, item.status_name, self.now(), numbers
                )
            )
        return item

    def _status_gate(self, c: _Cand, item: predicates.ProjectItem) -> None:
        """Level none for Ready and Implement, and the source check of Implement.

        A Ready item (issue 1057) with no Pipeline starts nothing: "a Pipeline is
        required, so no claim starts". An Implement item follows issue 891.
        """
        if item.status_name == "Ready":
            if item.pipeline_name in (None, "", "None"):
                raise _Skip("ready_level_none")
            return
        if item.status_name != "Implement":
            return
        if item.pipeline_name in (None, "", "None"):
            raise _Skip("implement_level_none")
        seen = c.seen_prior[0] if c.seen_prior is not None else None
        why = predicates.implement_source_check(item.status_name, seen)
        if why is not None:
            raise _Skip(why)

    def _blockers(
        self, c: _Cand, *, since: datetime | None = None, reserved: bool = False
    ) -> str:
        """Read the "blocked by" list of ``c``: ``open``, ``clear`` or ``unreadable``.

        ``unreadable`` stops no start: it writes one warning per issue per cycle. A
        rate limit ends the cycle. A spent budget skips the issue unless the verdict
        is already ``open``, which with ``since`` set needs a complete read. No other
        failure is raised (issue 999).
        """
        d, cfg = self.deps, self.deps.config
        before = self.budget.calls
        read = github.blocked_by(
            d.runner,
            self.budget,
            c.n,
            self._tf,
            reserved=reserved,
            repo=cfg.repo,
        )
        self.blocker_reads += self.budget.calls - before
        if read.kind == "rate_limited":
            raise self._rate_stop()
        verdict = predicates.blocker_verdict(
            read.value,  # type: ignore[arg-type]
            read.reason is None,
            since,
        )
        if verdict != "open" and read.kind == "budget_exhausted":
            raise _Skip("budget_exhausted")
        if verdict == "unreadable" and c.n not in self.blocker_warned:
            self.blocker_warned.add(c.n)
            self._warn("blockers_unreadable", issue=c.n)
        return verdict

    def _rearm(self, c: _Cand, e: Entry) -> None:
        """An approver's move to Implement re-arms a ``claimed`` entry (B1 to B4).

        Order of the checks: the coordinator's own move (advance marker), then the
        Status mover (``implement_mover_unauthorized``), then the re-arm itself.
        """
        d, cfg = self.deps, self.deps.config
        assert self.doc is not None and c.seen_prior is not None
        markers = self._val(
            github.advance_marker_comments(
                d.runner, self.budget, c.n, self._tf, repo=cfg.repo
            )
        )
        if predicates.advance_marker_newer(
            markers,  # type: ignore[arg-type]
            self.login or "",
            c.seen_prior[1],
        ):
            raise _Skip("implement_coordinator_move")
        # The shared login hides the coordinator's own moves from the actor, so the
        # advance marker above tells them apart; every other move must be an
        # approver's (issue 891 follow-up). This runs before ``record.rearm``, so a
        # refusal leaves the store as it was.
        status_events = self._val(
            github.status_events(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        mover = predicates.implement_mover(
            status_events,  # type: ignore[arg-type]
            cfg.project_id,
            self.snapshot,
        )
        if mover.verdict is not None:
            c.approver_source = mover.verdict.source
            c.approver_detail = mover.verdict.reason
        if mover.reason is not None:
            raise _Skip(mover.reason)
        # A move that is not later than the launch, or than the replay of a lost
        # launch, is the old one the entry already consumed (issue 819), not a new
        # approver move.
        floor = max(t for t in (e.pending_at or e.updated_at, e.retry_at) if t)
        since = floor + timedelta(seconds=SKEW_WARN_S)
        if not predicates.implement_move_newer(
            status_events,  # type: ignore[arg-type]
            cfg.project_id,
            since,
        ):
            raise _Skip("implement_move_not_newer")
        before = self.doc.rearmed.get(c.n)
        self._set(record.rearm(self.doc, c.n, self.now()))
        c.undo = (e, before)

    def _undo_rearm(self, c: _Cand) -> None:
        """Undo only this issue's re-arm effects when it ends before ``mark_pending``.

        The entry, the ``rearmed`` floor and the ``consumed_log`` time go back;
        ``next_permitted_at`` and every other global field stay as they are (M-06).
        """
        if c.undo is None or c.marked:
            return
        assert self.doc is not None
        entry, before = c.undo
        c.undo = None
        doc = self.doc
        rearmed = {k: v for k, v in doc.rearmed.items() if k != c.n}
        if before is not None:
            rearmed[c.n] = before
        log = list(doc.consumed_log)
        if entry.consumed_at is not None and entry.consumed_at in log:
            log.remove(entry.consumed_at)
        self._set(
            replace(
                doc,
                entries={**doc.entries, c.n: entry},
                rearmed=rearmed,
                consumed_log=tuple(log),
            )
        )

    def _examine(self, c: _Cand) -> tuple[str, str | None]:
        """Steps 10 and 11 for one candidate: ``(reason, entry state or None)``."""
        d, cfg = self.deps, self.deps.config
        assert self.doc is not None
        e = c.entry
        state = e.state if e is not None else None
        c.seen_prior = self.doc.seen_status.get(c.n)
        items: object = None
        if state == "pending":
            raise _Skip("already_dispatched")
        if e is not None and state == "claimed":
            # Issue 891: a claimed issue is read once per cycle. Only a person's
            # move to Implement re-arms it; every other Status stays dispatched.
            items = self._val(
                github.project_items(
                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
                ),
                "already_dispatched",
            )
            live = self._observe(c, items)
            if live is None or live.status_name != "Implement":
                raise _Skip("already_dispatched")
            self._status_gate(c, live)
            self._rearm(c, e)
            e = None
            state = None
        if e is not None and (
            state in ("launched", "unknown")
            or (state == "abandoned" and e.pending_at is not None)
        ):
            markers = self._val(
                github.marker_comments(
                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
                )
            )
            if self._hit(markers, e.pending_at, None, self.doc.rearmed.get(c.n)):
                return self._claim(c, None)  # T-10
            if record.is_blocked_entry(e):
                raise _Skip("blocked")
            # The dependencies/blocked_by read (issue 999): a due start that a
            # blocker stopped is marked, which gives its daily start back.
            now = self.now()
            if (
                record.blocked_mark_due(e, now)
                and self._blockers(c, since=e.pending_at) == "open"
            ):
                self._set(record.mark_blocked(self.doc, c.n, now))
                return "blocked", "abandoned"  # T-19
            raise _Skip("already_dispatched")
        if state == "abandoned":  # an attempts_exhausted tombstone
            return self._reclaim(c, "already_dispatched")
        if e is not None and not record.backoff_elapsed(e, self.now()):
            return self._reclaim(c, "in_backoff")  # OQ-36
        if self._day_cap_reached():
            raise _Skip("day_cap")
        assert c.issue is not None
        owned, why = predicates.is_intended_owner(c.issue.assignees, self.login or "")
        if not owned:
            raise _Skip(why or "assigned_other")
        markers = self._val(
            github.marker_comments(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        events = self._events(c.n)
        approval = self._approve(c, events)
        if self._hit(markers, None, self._floor(c.n, approval.approved_at)):
            return self._claim(c, approval)  # T-11, T-12
        edits = self._val(
            github.edits(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        why = predicates.unchanged_since(
            approval.approved_at,  # type: ignore[arg-type]
            edits,  # type: ignore[arg-type]
            events,  # type: ignore[arg-type]
            own_login=self.login or "",
        )
        if why is not None:
            if (
                why == "edited_after_approval"
                and approval.approval_event_id is not None
            ):
                # reported to the step that runs after the cycle (issue 775)
                self.cancelled.append((c.n, approval.approval_event_id))
            raise _Skip(why)
        if items is None:  # a re-armed claim already read it this cycle
            items = self._val(
                github.project_items(
                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
                )
            )
        live = self._observe(c, items)
        why = predicates.project_check(items, cfg.project_id)  # type: ignore[arg-type]
        if why is not None:
            raise _Skip(why)
        c.item = live
        assert live is not None  # project_check passed, so exactly one live item
        self._status_gate(c, live)
        # The dependencies/blocked_by read (issue 999). Before _launch, so a dry
        # run reports it and the skip undoes a re-arm.
        if self._blockers(c) == "open":
            raise _Skip("blocked")
        # The ship gate (R33) sits before _launch, so a dry run's would_launch is
        # honest and a gated level touches no store and no probe.
        if (
            not launch.GOVERNED_LEVELS_ALLOWED
            and c.item is not None
            and c.item.pipeline_name not in (None, "None")
        ):
            raise _Skip("level_gated")
        return self._launch(c, approval)

    # -- step 12: the launch steps ---------------------------------------------

    def _rv(self, read: github.Read) -> object:
        """A re-read result: the value, or the skip, the stop or the transient."""
        if read.reason is None:
            return read.value
        if read.kind == "rate_limited":
            raise self._rate_stop()
        if read.kind == "scope_missing":
            raise _Stop("project_read_failed")
        if read.kind == "budget_exhausted":
            raise _Skip("budget_exhausted")
        if read.kind in ("timeout", "transient"):
            raise _Transient
        raise _Skip("revalidation_failed")

    def _revalidate(self, c: _Cand) -> predicates.ProjectItem:
        """FR-011: G7, G3', G6' and the "blocked by" list with the 5 reserved calls.

        Returns the live Project item the re-read confirmed: the Status and
        Pipeline must equal the ones examined (``revalidation_failed``).
        """
        d, cfg = self.deps, self.deps.config
        snap: predicates.IssueSnapshot = self._rv(  # type: ignore[assignment]
            github.reread(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        if (
            snap.state.lower() != "open"
            or cfg.trigger_label not in snap.labels
            or cfg.approval_label not in snap.labels
        ):
            raise _Skip("revalidation_failed")
        owned, why = predicates.is_intended_owner(snap.assignees, self.login or "")
        if not owned:
            raise _Skip(why or "assigned_other")
        assert self.doc is not None and c.approval is not None
        events = self._events(c.n, reserved=True)
        again = predicates.approval_of(
            events,  # type: ignore[arg-type]
            labels_now=snap.labels,
            trigger_label=cfg.trigger_label,
            approval_label=cfg.approval_label,
            snapshot=self.snapshot,
            store_created_at=self.doc.created_at,
        )
        # An unreadable roster is a deferral, not a verdict: no write, no line.
        if not again.approved and again.approver_detail == "roles_unreadable":
            raise _Transient
        # A voided approval, or a newer approval event (edits are not re-read), fails.
        if (
            not again.approved
            or again.approval_event_id != c.approval.approval_event_id
        ):
            raise _Skip("revalidation_failed")
        items = self._rv(
            github.project_items(
                d.runner, self.budget, c.n, self._tf, reserved=True, repo=cfg.repo
            )
        )
        if predicates.project_check(items, cfg.project_id) is not None:  # type: ignore[arg-type]
            raise _Skip("revalidation_failed")
        item = predicates.live_item(items, cfg.project_id)  # type: ignore[arg-type]
        assert item is not None  # project_check passed, so exactly one live item
        if c.item is not None and (item.status_name, item.pipeline_name) != (
            c.item.status_name,
            c.item.pipeline_name,
        ):
            raise _Skip("revalidation_failed")
        # Issue 891: the source check again, against the value stored before this
        # cycle (Implement is only recorded once mark_pending has succeeded).
        seen = c.seen_prior[0] if c.seen_prior is not None else None
        why = predicates.implement_source_check(item.status_name, seen)
        if why is not None:
            raise _Skip(why)
        # The dependencies/blocked_by read again (issue 999), last so that the call
        # is spent only for a start that would otherwise go ahead. "blocked" is no
        # definite no, so _replay keeps its retry for a later cycle.
        if self._blockers(c, reserved=True) == "open":
            raise _Skip("blocked")
        return item

    def _fail(self, c: _Cand, reason: str) -> tuple[str, str]:
        assert self.doc is not None
        self._set(record.fail(self.doc, c.n, reason, self.now()))
        self._cond(reason)  # exit 7, also when the third failure abandons it
        entry = self.doc.entries[c.n]
        shown = entry.last_reason if entry.state == "abandoned" else reason
        return shown or reason, entry.state

    def _find_orca_or_skip(self) -> str:
        """Find the Orca binary within the deadline, or end the step (skip or stop)."""
        d = self.deps
        timeout = self.deadline.timeout_for(PROBE_TIMEOUT_S)
        if timeout is None:
            raise _Skip("budget_exhausted")
        out_of_time = False

        def probe_allowance() -> float | None:
            # Re-read before each probe: the first probe may have used the time.
            nonlocal out_of_time
            left = self.deadline.timeout_for(PROBE_TIMEOUT_S)
            out_of_time = left is None
            return left

        orca = launch.find_orca(d.runner, which=d.which, timeout=probe_allowance)
        if orca is None:
            if out_of_time:  # a deadline problem is not "orca not found"
                raise _Skip("budget_exhausted")
            raise _Stop("orca_not_found", stamp=True)
        return orca

    def _approval_still_binds(self, c: _Cand, approved_at: datetime) -> str | None:
        """Read edits and events now; the reason to close the allowance, or None.

        A withdrawn or replaced approval, a trigger or approval label taken off
        (the labels present come from these events, not a fixed set), or an edit
        by someone else after ``approved_at``. A failed read raises (defers).
        """
        d, cfg = self.deps, self.deps.config
        assert self.doc is not None and c.approval is not None
        edits = self._val(
            github.edits(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        events = self._events(c.n)
        labels_now = _labels_after(events, (cfg.trigger_label, cfg.approval_label))
        if cfg.trigger_label not in labels_now:
            return "retry_not_attempted"
        again = predicates.approval_of(
            events,
            labels_now=labels_now,
            trigger_label=cfg.trigger_label,
            approval_label=cfg.approval_label,
            snapshot=self.snapshot,
            store_created_at=self.doc.created_at,
        )
        if not again.approved and again.approver_detail == "roles_unreadable":
            raise _Transient
        if (
            not again.approved
            or again.approval_event_id != c.approval.approval_event_id
            or again.approver_id != c.approval.approver_id
        ):
            return "retry_not_attempted"
        if (
            predicates.unchanged_since(
                approved_at,
                edits,  # type: ignore[arg-type]
                events,
                own_login=self.login or "",
            )
            is not None
        ):
            return "edited_after_approval"
        return None

    def _origin_gate(self) -> None:
        """The guards just before a launch: disabled, deadline and origin checks."""
        if self.deps.store.disabled():
            raise _Stop("disabled_mid_cycle", stamp=True)
        # Gate C fix C-1 (design 647-649): when the 120 s cut-off has passed or
        # fewer than 5 s are left, no git call starts and the step ends with no
        # entry and a budget_exhausted decision line. origin_mismatch (exit 2)
        # is only for a git call that ran and failed.
        if not self.deadline.launch_allowed():
            raise _Skip("budget_exhausted")
        origin_timeout = self.deadline.timeout_for(GIT_TIMEOUT_S)
        if origin_timeout is None:
            raise _Skip("budget_exhausted")
        if not self._origin_ok(origin_timeout):
            raise _Stop("origin_mismatch", stamp=True)
        # Gate C cycle 2 (N-1): the git call may itself have crossed the cut-off,
        # so the launch must not start after it (design 647).
        if not self.deadline.launch_allowed():
            raise _Skip("budget_exhausted")

    def _launch(self, c: _Cand, approval: ApprovalResult) -> tuple[str, str | None]:
        d, cfg = self.deps, self.deps.config
        c.launching = True
        if self.dry_run:  # no probe, no Orca call, nothing written (FR-019, OQ-39)
            assert self.shadow is not None
            self.would_launch = c.n
            self.shadow = replace(
                self.shadow, shadow_launches=(*self.shadow.shadow_launches, self.now())
            )
            return "launched", None
        orca = self._find_orca_or_skip()
        try:
            item = self._revalidate(c)
        except _Transient:
            return self._fail(c, "revalidation_transient")
        try:
            # Built from the item the re-read just confirmed, so a Status or
            # Pipeline moved since examine can never launch the old command (R27).
            prompt = launch.build_claim_prompt(
                c.n, item.status_name, item.pipeline_name
            )
        except ValueError:
            return self._fail(c, "prompt_invalid")
        if self._day_cap_reached():
            raise _Skip("day_cap")
        self._origin_gate()
        assert self.doc is not None and self.login is not None
        assert self.account_id is not None
        now = self.now()  # one reading: the id time and the pending time agree
        op_id = d.new_operation_id(now)  # watcher-made, saved before the call
        ctx = record.PendingContext(
            approver_id=approval.approver_id,  # type: ignore[arg-type]
            approval_event_id=approval.approval_event_id,  # type: ignore[arg-type]
            approved_at=approval.approved_at,  # type: ignore[arg-type]
            launch_cwd=str(cfg.worktree),
            launch_login=self.login,
            launch_account_id=self.account_id,
            launch_prompt=prompt,
            operation_id=op_id,
        )
        before_pending = self.doc  # restored whole: a partial undo fails validate
        self._write_pending(c, item, ctx, now, before_pending)
        _remember_prompt(cfg.state_dir, c.n, prompt)
        outcome = d.launcher.launch(
            orca, cfg.worktree, prompt, LAUNCH_TIMEOUT_S, operation_id=op_id
        )
        if outcome.kind == "unknown" and outcome.detail == "replay_refused_locally":
            # The Orca CLI refused the id before any host call: nothing started, so
            # one send without it cannot duplicate. The entry loses only its id; the
            # cut-off check inside _write_pending guards the second call.
            self._set(before_pending)
            if d.store.disabled():  # DISABLED may have appeared during the first call
                c.marked = False
                self._save()
                raise _Stop("disabled_mid_cycle", stamp=True)
            self._write_pending(
                c, item, replace(ctx, operation_id=None), now, before_pending
            )
            outcome = d.launcher.launch(
                orca, cfg.worktree, prompt, LAUNCH_TIMEOUT_S, operation_id=None
            )
        now = self.now()  # a fresh reading taken after the launcher returned
        if outcome.kind == "launched":
            op = outcome.operation_id or ""
            self._set(record.mark_launched(self.doc, c.n, op, now))
            self.launched_issue = c.n
            return "launched", "launched"
        if item.status_name == "Implement":
            # No child is known to run: keep the source Status for a reset retry.
            self._set(record.restore_seen_status(self.doc, c.n, c.seen_prior))
        if outcome.kind == "unknown":
            self._set(record.mark_unknown(self.doc, c.n, outcome.operation_id, now))
            self.attempted_issue = c.n
            self._cond("launch_unknown")
            return "launch_unknown", "unknown"
        self._set(record.mark_spawn_error(self.doc, c.n, now))
        self._cond("spawn_error")
        return "spawn_error", "abandoned"

    def _write_pending(
        self,
        c: _Cand,
        item: predicates.ProjectItem,
        ctx: record.PendingContext,
        now: datetime,
        before_pending: StoreDoc,
    ) -> None:
        """Write the ``pending`` entry durably, or put ``before_pending`` back.

        The pending write, the seen-status write and the save, then the cut-off
        check with its undo. A step the legacy relaunch can run again.
        """
        assert self.doc is not None
        self._set(record.mark_pending(self.doc, c.n, ctx, now))
        c.marked = True
        # Issue 891: Implement (like every Status) is recorded only now, so a
        # skipped or failed attempt leaves the earlier value for the retry.
        self._set(
            record.set_seen_status(
                self.doc,
                c.n,
                item.status_name or "",
                now,
                [i.number for i in self.discovered or ()],
            )
        )
        self._save()  # FR-010: durable before the launch call
        # Reflect R-1: the pending save may itself have crossed the 120 s cut-off
        # (design 647, AC-19). Put the previous document back and start no launch;
        # the id goes with it, and the next cycle makes a fresh one.
        if not self.deadline.launch_allowed():
            self._set(before_pending)
            c.marked = False
            self._save()
            raise _Skip("budget_exhausted")

    # -- W11: the recovery pass (source sections 4.2 to 4.4) -----------------------

    def _recover_unknown(self) -> None:
        """Replay at most one ``unknown`` launch, once, behind the closed gate.

        Returns at once while ``launch.AUTO_RETRY_ALLOWED`` is False. The work list
        needs no GitHub read: ``record.retry_due`` is None and the entry's directory
        is the configured worktree. Each entry's claim marker is read first (a hit is
        T-10, no replay); the first entry that passes is the one revalidated this
        cycle (D-2) and the pass ends after ``_replay`` whatever its result.
        """
        if not launch.AUTO_RETRY_ALLOWED:
            return
        assert self.doc is not None
        cfg = self.deps.config
        here = str(cfg.worktree)
        now = self.now()
        work = sorted(
            n
            for n, e in self.doc.entries.items()
            if record.retry_due(e, now) is None and e.launch_cwd == here
        )
        if not work or not os.path.isdir(cfg.worktree):
            return
        for n in work:
            if self.halt or self.deadline.timeout_for(GH_TIMEOUT_S) is None:
                return
            e = self.doc.entries[n]
            c = _Cand(
                n,
                None,
                e,
                approval=ApprovalResult(
                    True, None, e.approver_id, e.approval_event_id, e.approved_at
                ),
            )
            c.seen_prior = self.doc.seen_status.get(n)
            try:
                markers = self._val(
                    github.marker_comments(
                        self.deps.runner,
                        self.budget,
                        n,
                        self._tf,
                        repo=cfg.repo,
                    )
                )
                if self._hit(markers, e.pending_at, None, self.doc.rearmed.get(n)):
                    self._issue_line(c, *self._claim(c, None))  # T-10, no replay
                    continue
            except _Skip as skip:  # an unreadable marker defers this entry only
                self._issue_line(c, skip.reason)
                if skip.reason == "budget_exhausted":
                    return
                continue
            try:
                self._issue_line(c, *self._replay(c))
            except _Skip as skip:
                self._issue_line(c, skip.reason)
            except _Transient:
                pass  # a transient re-read defers with no write and no line
            return  # D-2: one revalidation per cycle, whatever the result

    def _close_unspent(self, c: _Cand, shown: str) -> tuple[str, str]:
        """T-14 ``retry_not_attempted``: close the allowance with no replay."""
        assert self.doc is not None
        self._set(
            record.mark_retry_closed(self.doc, c.n, "retry_not_attempted", self.now())
        )
        self._save()
        return shown, "unknown"

    def _replay(self, c: _Cand) -> tuple[str, str | None]:
        """The eleven steps of source 4.4: ``(reason, entry state or None)``.

        Mirrors ``_launch``. Step 4 re-reads the edits and events and applies
        ``unchanged_since`` against the stored ``approved_at`` (the approval's
        content binding); the same events read also re-validates the approval (still
        valid, same event id and approver as stored, both labels still on by the
        newest label event of that read). A definite no (``_DEFINITE_NO``, an edit after approval, a
        changed stage prompt)
        spends the allowance with T-14 ``retry_not_attempted``; every other failure
        before the write-ahead save defers and leaves the store as it was.
        """
        d, cfg = self.deps, self.deps.config
        e = c.entry
        assert self.doc is not None and e is not None
        assert e.launch_prompt is not None and e.operation_id is not None
        if self.dry_run:  # step 1: report only; no store, no shadow, no probe
            self.would_launch = c.n
            self.would_retry = True
            self.halt = True  # as a dry-run candidate launch does: no fresh launch
            return "retry_due", None
        orca = self._find_orca_or_skip()  # step 2
        try:
            item = self._revalidate(c)  # step 3
        except _Skip as skip:
            if skip.reason in _DEFINITE_NO:
                return self._close_unspent(c, "retry_not_attempted")
            raise
        # Step 4: the approval binds the content. A body, comment or title change
        # after approved_at is a definite no (``/sc:issue --claim`` would read it).
        # Unreserved reads: a transient or budget failure defers, no store write.
        approved_at = c.approval.approved_at if c.approval is not None else None
        if approved_at is None:
            return self._close_unspent(c, "retry_not_attempted")
        closed = self._approval_still_binds(c, approved_at)
        if closed is not None:
            return self._close_unspent(c, closed)
        try:  # step 5: the stage the approval was for is still the stage launched
            expected: str | None = launch.build_claim_prompt(
                c.n, item.status_name, item.pipeline_name
            )
        except ValueError:
            expected = None
        if (
            expected is None
            or expected != e.launch_prompt
            or not launch.prompt_allowed(e.launch_prompt)
        ):
            return self._close_unspent(c, "retry_stage_changed")
        if (  # step 6: the ship gate may be reopened, so defer
            not launch.GOVERNED_LEVELS_ALLOWED
            and item.pipeline_name not in (None, "None")
        ):
            raise _Skip("level_gated")
        self._origin_gate()  # step 7
        # Step 7b: the same check again, as late as the watcher can make it. The
        # claim reads the issue itself after Orca starts, so a change in the gap
        # between this read and that one cannot be bound (shortcut: the window is
        # the save plus the Orca start; close it only with a snapshot hand-off).
        closed = self._approval_still_binds(c, approved_at)
        if closed is not None:
            return self._close_unspent(c, closed)
        before = self.doc  # restored whole when the deadline passes after the save
        self._set(record.mark_retry_closed(self.doc, c.n, "retry_started", self.now()))
        self._save()  # step 8: durable before the replay; at most one replay ever
        c.marked = True
        if not self.deadline.launch_allowed():  # step 9: the retry is not spent
            self._set(before)
            c.marked = False
            self._save()
            raise _Skip("budget_exhausted")
        outcome = d.launcher.retry(  # step 10
            orca, cfg.worktree, e.launch_prompt, e.operation_id, LAUNCH_TIMEOUT_S
        )
        reason = f"retry_{outcome.kind}"  # step 11
        self._set(record.mark_retry_outcome(self.doc, c.n, reason, self.now()))
        self.halt = True
        if outcome.kind == "launched":
            self.launched_issue = c.n
        else:
            self.attempted_issue = c.n
        self._cond(reason)
        return reason, "launched" if outcome.kind == "launched" else "unknown"

    # -- steps 13 to 15 ----------------------------------------------------------

    def _commit(self) -> None:
        """Step 13 and 14: the one final write (the store, or the dry-run shadow)."""
        if self.stop_reason == "state_dir_unwritable":
            return
        try:
            if self.dry_run:
                self._commit_shadow()
            else:
                self._commit_store()
        except OSError:
            self._stopped("state_dir_unwritable")

    def _commit_store(self) -> None:
        doc = self.doc
        if doc is None:
            return
        now = self.now()
        changed = self.dirty
        if self.examined and self.discovered is not None:
            numbers = [i.number for i in self.discovered]
            doc = record.set_considered(doc, self.examined, numbers, now)
            changed = True
        if self.stop_reason is None and self._exit() == 0:
            doc = record.set_last_completed(doc, now)  # step 14
            changed = True
        if changed:
            doc = record.prune_consumed_log(doc, now)
            # Numbers, never DiscoveredIssue objects: an issue discovered this cycle but
            # not examined (past MAX_CANDIDATES) must look discovered to the trim.
            keep = (
                None
                if self.discovered is None
                else frozenset(i.number for i in self.discovered)
            )
            doc, removed, size = record.trim_store(doc, keep, now)
            doc, compacted, size = record.compact_store(doc, keep, now)
            self.doc = doc
            self.deps.store.save(self.doc)
            self.dirty = False
            if removed or compacted or size > record.STORE_SIZE_LIMIT:
                self._warn(
                    "store_size_limit",
                    store_bytes=size,
                    trimmed_entries=len(removed),
                    compacted_entries=len(compacted),
                )

    def _commit_shadow(self) -> None:
        shadow = self.shadow
        if self.would_retry:  # N-01: a replay report is no shadow launch; save nothing
            return
        if shadow is None or self.discovered is None:
            return
        launched = self.would_launch is not None
        if not (self.examined or launched or self.shadow_reset):
            return
        now = self.now()
        keep = {i.number for i in self.discovered}
        considered = {n: t for n, t in shadow.considered.items() if n in keep}
        considered.update((n, now) for n in self.examined if n in keep)
        cutoff = now - record.DAY_CAP_WINDOW
        launches = tuple(t for t in shadow.shadow_launches if t > cutoff)
        record.save_dry_run(
            self.deps.store.state_dir,
            record.DryRunDoc(considered=considered, shadow_launches=launches),
        )

    def _cycle_reason(self, exit_code: int) -> str:
        if exit_code != 0:
            for reason, code in self.conds:
                if code == exit_code:
                    return reason
        if self.stop_reason is not None:
            return self.stop_reason
        # [PROPOSAL] (Gate C fix C-2, executor decision): a cycle that ran to its
        # end names the cycle-kind reason cycle_complete (exit 0). A skip or entry
        # reason belongs to a decision line, never to this cycle line (DF-41).
        return "cycle_complete"

    def _conclude(self, locked: bool) -> CycleResult:
        """Step 15: decision lines, then the cycle line."""
        exit_code = self._exit()
        reason = self._cycle_reason(exit_code)
        cycle = audit.cycle_line(
            ts=self._ts(),
            host=self.deps.host,
            login=self.login,
            cycle_id=self.cycle_id,
            dry_run=self.dry_run,
            exit_code=exit_code,
            reason=reason,
            gh_calls=self.budget.total,
            duration_ms=int(self.deadline.elapsed() * 1000),
            discovery_count=self.discovery_count,
            clock_skew_s=self.clock_skew_s,
            approvers_commit=self.approvers_commit,
            blocker_reads=self.blocker_reads,
        )
        lines = (*self.lines, cycle)
        try:
            if self.stop_reason == "state_dir_unwritable":
                raise OSError("state_dir_unwritable")  # stderr only (FR-020)
            if locked:
                self.deps.audit.rotate_if_needed()
            for ln in lines:
                self.deps.audit.append(ln)
        except OSError:
            audit.stderr_fallback(reason, exit_code, ts=self._ts(), host=self.deps.host)
        return CycleResult(
            exit_code=exit_code,
            reason=reason,
            cycle_id=self.cycle_id,
            launched_issue=self.launched_issue,
            would_launch=self.would_launch,
            probe="skipped" if self.would_launch is not None else None,
            lines=lines,
            attempted_issue=self.attempted_issue,
            cancelled_approvals=tuple(self.cancelled),
            own_login=self.login,
        )


def run_cycle(
    deps: Deps, dry_run: bool, deadline: Deadline | None = None
) -> CycleResult:
    """Run one poll cycle (design 6.2) and return what it did.

    ``check_platform`` is the caller's. Never calls ``subprocess`` (every
    command goes through ``deps.runner`` and ``deps.launcher``), reads time only
    through ``deps.clock``, writes ``dispatch.json`` never in a dry-run, and
    leaves the lock to the context manager of ``deps.store.lock()``.

    ``deadline`` is the cycle's time budget; None starts a new one. ``once``
    passes its own, so the notice step after the cycle shares the same 240 s.
    """
    return _Cycle(deps, dry_run, deadline).run()


# --- Part 3: the status report and the SLO numbers (design 10.2 and 10.3) -----

_SLO_WINDOW = timedelta(days=7)
_SLO_EXCLUDED_REASONS = frozenset({"disabled", "not_enabled"})


def _read_store_doc(store: Store) -> StoreDoc:
    """Read ``dispatch.json`` with a plain read-only ``open``: no lock, no write.

    Migrates in memory only, like ``FileStore.load``. Raises ``StoreError``.
    """
    path = Path(store.state_dir) / record.STORE_FILE
    try:
        with open(path, "rb") as handle:
            data = handle.read()
    except FileNotFoundError:
        raise StoreError("store_missing") from None
    except OSError:
        raise StoreError("store_invalid") from None
    migrations = getattr(store, "migrations", record.MIGRATIONS)
    try:
        return record.validate(record.migrate(json.loads(data), migrations))
    except (ValueError, RecursionError):  # bad JSON, bad UTF-8, deep nesting
        raise StoreError("store_invalid") from None


def _is_stale(entry: Entry, now: datetime) -> bool:
    """An ``unknown`` or ``abandoned`` ``pending_orphan`` entry older than 24 h."""
    if entry.state == "unknown":
        pass
    elif entry.state == "abandoned" and entry.last_reason == "pending_orphan":
        pass
    else:
        return False
    return (now - entry.updated_at).total_seconds() > STALE_AGE_S


def _retry_orca(which: Callable[[str], str | None]) -> str:
    """First ``_ORCA_CLIS`` name ``which`` resolves, else the first name (OQ-50)."""
    for name in launch.ORCA_CLIS:
        if which(name):
            return name
    return launch.ORCA_CLIS[0]


PROMPTS_FILE = "launch-prompts.json"
"""The claim prompt of each launch, so ``status`` can print a retry command.

The dispatch store is a closed schema and keeps neither the Status nor the
Pipeline that chose the prompt (R23), so the prompt is kept beside it.
"""


def read_prompts(state_dir: Path) -> dict[str, str]:
    """The kept prompts; an unreadable or malformed file reads as none."""
    try:
        data = json.loads((state_dir / PROMPTS_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict):
        return {}
    return {k: v for k, v in data.items() if isinstance(k, str) and isinstance(v, str)}


def _remember_prompt(state_dir: Path, n: int, prompt: str) -> None:
    """Keep ``prompt`` for issue ``n`` (mode 0600, atomic). Best effort: a failure
    only means ``status`` prints no retry command for this launch."""
    try:
        data = read_prompts(state_dir)
        data[str(n)] = prompt
        text = json.dumps(data, sort_keys=True)
        record.write_state_file(state_dir / PROMPTS_FILE, text.encode())
    except OSError:
        pass


def _status_tail(log: audit.AuditLog | None) -> audit.AuditTail:
    """The one audit tail read of a ``status_report`` call; never raise for a read.

    ``log`` is ``None`` for an empty tail with no evidence. ``OSError``,
    ``ValueError`` and ``RecursionError`` become ``read_error: "audit_unreadable"``;
    any other exception is a programming error and surfaces. One call, never retried.
    """
    if log is None:
        return audit.AuditTail((), 0, (), False, None)
    try:
        return log.read_tail()
    except (OSError, ValueError, RecursionError):
        return audit.AuditTail((), 0, (), False, "audit_unreadable")


def _streak_for(tail: audit.AuditTail) -> CycleStreak:
    """Return the ``cycle_streak`` of the captured audit tail; no I/O."""
    return cycle_streak(
        tail.lines,
        skipped=tail.skipped,
        files_read=tail.files_read,
        exhausted=tail.exhausted,
        read_error=tail.read_error,
    )


def _last_skip_reasons(tail: audit.AuditTail) -> dict[int, str]:
    """Issue number to the reason of its newest ``skip`` decision in the audit tail.

    Pure: no I/O. An unreadable or empty tail has no lines and reads as none.
    """
    out: dict[int, str] = {}
    for item in tail.lines:  # oldest first, so a later line wins
        reason, issue = item.get("reason"), item.get("issue")
        if (
            item.get("kind") == "decision"
            and type(issue) is int
            and type(reason) is str
            and audit.REASON_TABLE.get(reason, ("",))[0] == "skip"
        ):
            out[issue] = reason
    return out


def _roles_warning(tail: audit.AuditTail) -> dict | None:
    """The newest ``approver_roles_unreadable`` warning of the last cycle, or None.

    The warning is written before its cycle's ``cycle`` line: a warning still
    pending at the end belongs to a cycle in progress; a ``cycle`` line settles it,
    and a cycle with no such warning clears the last one. Pure: no I/O.
    """
    pending = settled = None
    for item in tail.lines:  # oldest first
        kind = item.get("kind")
        if kind == "cycle":
            settled, pending = pending, None
        elif kind == "warning" and item.get("reason") == "approver_roles_unreadable":
            read_kind, wait = item.get("role_read_kind"), item.get("wait_s")
            pending = {
                "role_read_kind": read_kind if type(read_kind) is str else None,
                "wait_s": wait if type(wait) is int else None,
            }
    return pending or settled


def _tail_evidence(tail: audit.AuditTail, ignored_lines: int) -> str:
    """How far the tail can be trusted; the first matching token wins.

    ``error`` (a read error), ``missing`` (no file was read), ``partial`` (a torn
    ending or ignored lines), ``limited`` (the budget cut the window), else
    ``complete`` (the read window only, not proof that every record was written).
    """
    if tail.read_error is not None:
        return "error"
    if tail.files_read == ():
        return "missing"
    if tail.torn or ignored_lines > 0:
        return "partial"
    if tail.exhausted:
        return "limited"
    return "complete"


def _discovery_sample(tail: audit.AuditTail) -> tuple[int | None, str, int]:
    """``(count, sample, rejected_cycle_lines)``: the newest valid discovery count.

    One pass over the ``cycle`` lines, oldest first, in physical order. A dry run
    is ignored. A cycle line without a count keeps the older count but marks it
    ``previous``; a present count that is not a non-negative ``int`` is rejected
    and also ages the sample. Warning lines are never a source. Pure: no I/O.
    """
    newest: int | None = None
    aged = False
    rejected = 0
    for line in tail.lines:
        if line.get("kind") != "cycle":
            continue
        if classify_cycle(line) is None:
            rejected += 1
            continue
        if line["dry_run"] is True:
            continue
        value = line.get("discovery_count")
        if value is None:
            aged = True
            continue
        if not (type(value) is int and value >= 0):
            rejected += 1
            aged = True
            continue
        newest, aged = value, False
    if newest is None:
        return None, "unknown", rejected
    return newest, "previous" if aged else "latest", rejected


def _skip_counts(tail: audit.AuditTail) -> tuple[dict[str, int], int]:
    """``(counts, rejected_decision_lines)``: skip decisions per reason in the tail.

    One pass. Only real (not dry-run) ``decision`` lines with a valid issue number
    and a reason of the reason table whose kind is exactly ``skip`` are counted;
    the skip set is read from ``audit.REASON_TABLE`` at call time, never listed
    here. A rejected line adds to the second value and its text is never kept.
    """
    counts: dict[str, int] = {}
    rejected = 0
    for line in tail.lines:
        if line.get("kind") != "decision":
            continue
        dry_run = line.get("dry_run")
        if type(dry_run) is not bool:
            rejected += 1
            continue
        if dry_run:
            continue
        if not predicates.valid_issue_number(line.get("issue")):
            rejected += 1
            continue
        reason = line.get("reason")
        if type(reason) is not str or reason not in audit.REASON_TABLE:
            rejected += 1
            continue
        if audit.REASON_TABLE[reason][0] == "skip":
            counts[reason] = counts.get(reason, 0) + 1
    return {name: counts[name] for name in sorted(counts)}, rejected


def _tail_facts(tail: audit.AuditTail) -> tuple[dict, dict]:
    """The ``last_discovery`` and ``skip_counts`` report objects of one tail.

    Pure. Both objects carry the same evidence token. With no file read the count,
    warning and breakdown are null (never a zero); with a file read the breakdown is
    an object, possibly empty. ``ignored_lines`` adds the damaged lines of the reader
    and the lines the two reducers rejected; a torn fragment is not counted.
    """
    count, sample, rejected_cycles = _discovery_sample(tail)
    by_reason, rejected_decisions = _skip_counts(tail)
    ignored = tail.skipped + rejected_decisions + rejected_cycles
    evidence = _tail_evidence(tail, ignored)
    if tail.files_read == ():
        count, sample, warning, by_reason = None, "unknown", None, None
    else:
        warning = None if count is None else count >= DISCOVERY_WARN
    return (
        {"count": count, "sample": sample, "warning": warning, "evidence": evidence},
        {"by_reason": by_reason, "evidence": evidence, "ignored_lines": ignored},
    )


def status_report(
    store: Store,
    audit: audit.AuditLog | None,
    now: datetime,
    *,
    which: Callable[[str], str | None] = shutil.which,
    prompts: dict[int, str] | None = None,
) -> dict:
    """Return the ``status --json`` fields of design 10.2.

    The retry argv carries the claim prompt the launch sent: ``prompts`` (issue
    number to prompt) when the caller gives one, else the one kept in
    ``launch-prompts.json`` beside the store. For an ``unknown`` entry with no
    kept prompt, or one that is not a prompt the watcher could have built,
    ``argv`` is ``None`` rather than a guessed command.

    Reads local files only: ``dispatch.json``, the ``DISABLED`` mtime, the kept
    prompts beside the store and, through one ``_status_tail`` read, the bounded
    tail of ``audit.jsonl`` and ``audit.jsonl.1``. That one tail feeds the
    ``cycle_streak`` key, the retry reasons, ``approver_roles_warning`` and the two
    objects ``last_discovery`` (the newest discovery count, its sample, a warning at
    ``DISCOVERY_WARN`` or more) and ``skip_counts`` (skip decisions per reason, and
    the lines ignored). Both objects carry one evidence token: ``error``,
    ``missing``, ``partial``, ``limited`` or ``complete``. No lock, no write, no
    probe, no ``gh``; the audit read creates and changes no file. ``audit`` may be
    ``None`` (the keys then hold the default streak and the ``missing`` objects).
    Only typed scalars are returned, never issue text. An unreadable store raises
    ``StoreError`` before the audit log is touched; an unreadable audit log never
    raises, it shows as ``cycle_streak.read_error`` and the ``error`` token. The
    retry argv uses the first ``_ORCA_CLIS`` name ``which`` resolves; with none
    resolved it uses the bare first name and does not raise (OQ-50).
    """
    doc = record.expand_completed(_read_store_doc(store))  # a row counts as its entry
    last = doc.last_completed_cycle_at
    age = None if last is None else int((now - last).total_seconds())
    counts: dict[str, int] = {}
    for entry in doc.entries.values():
        counts[entry.state] = counts.get(entry.state, 0) + 1
    since = store.disabled_since()
    next_at = doc.next_permitted_at
    orca = _retry_orca(which)
    kept = read_prompts(getattr(store, "state_dir", Path("/nonexistent")))
    tail = _status_tail(audit)
    stale: list[dict] = []
    retry: list[dict] = []
    pending_items: dict[int, dict] = {}
    for n in sorted(doc.entries):
        entry = doc.entries[n]
        if _is_stale(entry, now):
            stale.append(
                {
                    "issue": n,
                    "state": entry.state,
                    "last_reason": entry.last_reason,
                    "updated_at": format_utc(entry.updated_at),
                }
            )
        if entry.state == "unknown" and entry.operation_id and entry.launch_cwd:
            closed = entry.retry_at is not None
            due = record.retry_due(entry, now)
            if closed:
                retry_state, retry_reason = "closed", entry.last_reason
            elif due is not None:
                retry_state, retry_reason = "not_possible", due
            elif not launch.AUTO_RETRY_ALLOWED:
                retry_state, retry_reason = "not_possible", "gate_closed"
            else:
                retry_state, retry_reason = "pending", None
            argv = None
            prompt = entry.launch_prompt or (prompts or {}).get(n) or kept.get(str(n))
            if (
                not closed
                and not launch.AUTO_RETRY_ALLOWED
                and prompt is not None
                and launch.prompt_allowed(prompt)
            ):
                try:
                    argv = launch.retry_argv(
                        orca, entry.launch_cwd, prompt, entry.operation_id
                    )
                except ValueError:  # an id or a prompt that cannot be printed
                    continue
            retry.append(
                {
                    "issue": n,
                    "operation_id": entry.operation_id,
                    "cwd": entry.launch_cwd,
                    "argv": argv,
                    "retry_state": retry_state,
                    "retry_at": None if not closed else format_utc(entry.retry_at),
                    "retry_reason": retry_reason,
                }
            )
            if retry_state == "pending":
                pending_items[n] = retry[-1]
    if pending_items:  # D-11: the issue's last skip reason in the audit tail
        skips = _last_skip_reasons(tail)
        for n, item in pending_items.items():
            item["retry_reason"] = skips.get(n)
    last_discovery, skip_counts = _tail_facts(tail)
    return {
        "healthy": age is not None and age <= HEALTH_AGE_S,
        "last_completed_cycle_age_seconds": age,
        "disabled_since": None if since is None else format_utc(since),
        "next_permitted_at": None if next_at is None else format_utc(next_at),
        "counts": counts,
        "day_cap_used": record.day_cap_count(doc, now),
        "stale": stale,
        "blocked": [  # marked as stopped by a blocker (issue 999)
            {"issue": n, "updated_at": format_utc(doc.entries[n].updated_at)}
            for n in sorted(doc.entries)
            if record.is_blocked_entry(doc.entries[n])
        ],
        "retry": retry,
        "cycle_streak": _streak_for(tail).as_json(),
        "approver_roles_warning": _roles_warning(tail),
        "last_discovery": last_discovery,
        "skip_counts": skip_counts,
    }


STREAK_THRESHOLD = 3

# Exits that make a cycle "bad" for the three-in-a-row alert (design 6.1). Exits 1,
# 2 and 75 stay neutral by default: a crashed ``once`` never reaches the audit log,
# a config error can mask a worse exit of the same cycle, and 75 is a lock held.
ALERT_EXITS = frozenset({3, 4, 5, 6, 7})
_NEUTRAL_EXITS = frozenset({1, 2, 75})
_KNOWN_EXITS = ALERT_EXITS | _NEUTRAL_EXITS | {0}


def classify_cycle(line: dict) -> str | None:
    """Return ``"bad"``, ``"good"``, ``"neutral"``, or ``None`` for a malformed line.

    Takes a ``cycle`` line. ``None`` when ``exit`` is not exactly an ``int`` (a
    ``bool`` is rejected) or ``dry_run`` is not exactly a ``bool``. Pure: no I/O.
    Rules in order: a dry run is neutral; an exit in ``ALERT_EXITS`` is bad; exit 0
    with reason ``cycle_complete`` is good, with any other reason neutral (so a
    damaged or foreign exit-0 line can never clear an alert); every other exit is
    neutral.
    """
    code, dry_run = line.get("exit"), line.get("dry_run")
    if type(code) is not int or type(dry_run) is not bool:
        return None
    if dry_run:
        return "neutral"
    if code in ALERT_EXITS:
        return "bad"
    if code == 0 and line.get("reason") == "cycle_complete":
        return "good"
    return "neutral"


@dataclass(frozen=True)
class CycleStreak:
    """Result of ``cycle_streak``: ints, bools and closed tokens only."""

    count: int
    alert: bool
    last_bad_reason: str | None
    window_complete: bool
    skipped_lines: int
    unknown_exits: int
    evidence: str
    read_error: str | None = None

    def as_json(self) -> dict:
        out: dict = {
            "count": self.count,
            "alert": self.alert,
            "last_bad_reason": self.last_bad_reason,
            "window_complete": self.window_complete,
            "skipped_lines": self.skipped_lines,
            "unknown_exits": self.unknown_exits,
            "evidence": self.evidence,
        }
        if self.read_error is not None:
            out["read_error"] = self.read_error
        return out


def cycle_streak(
    lines: Iterable[dict],
    *,
    skipped: int = 0,
    files_read: tuple[str, ...] = (),
    exhausted: bool = False,
    read_error: str | None = None,
) -> CycleStreak:
    """Count the bad ``cycle`` lines at the newest end of ``lines`` (oldest first).

    ``skipped``, ``files_read``, ``exhausted`` and ``read_error`` are the facts of
    an ``audit.AuditTail``. Pure: no I/O, no clock, no state. The walk goes from
    the newest line to the oldest, passes over neutral lines, ends at the first
    good line or at the third bad line (a decided window), and ``count`` is capped
    at ``STREAK_THRESHOLD``. An undecided window never raises the alert.
    """
    classes: list[tuple[str, object]] = []
    malformed = unknown_exits = 0
    for ln in lines:
        if not isinstance(ln, dict) or ln.get("kind") != "cycle":
            continue
        cls = classify_cycle(ln)
        if cls is None:
            malformed += 1
            continue
        if cls == "neutral" and not ln["dry_run"] and ln["exit"] not in _KNOWN_EXITS:
            unknown_exits += 1
        classes.append((cls, ln.get("reason")))
    run, last_reason, decided = 0, None, False
    for cls, reason in reversed(classes):
        if cls == "good":
            decided = True
            break
        if cls == "bad":
            if run == 0:
                last_reason = reason
            run += 1
            if run == STREAK_THRESHOLD:
                decided = True
                break
    if decided:
        evidence = "complete"
    elif read_error is not None:
        evidence = "error"
    elif not files_read:
        evidence = "missing"
    elif exhausted:
        evidence = "limited"
    else:
        evidence = "short"
    named = isinstance(last_reason, str) and last_reason in audit.REASONS
    return CycleStreak(
        count=run,
        alert=run >= STREAK_THRESHOLD,
        last_bad_reason=(last_reason if named else "unknown_reason") if run else None,
        window_complete=evidence == "complete",
        skipped_lines=skipped + malformed,
        unknown_exits=unknown_exits,
        evidence=evidence,
        read_error=read_error,
    )


@dataclass(frozen=True)
class SloNumbers:
    """NFR-013's four numbers; a share or p95 is None when it has no samples."""

    approval_to_launch_p95_s: float | None
    cycle_exit0_share: float | None
    claimed_within_lease_share: float | None
    stale_count: int


def _line_time(ln: dict, key: str) -> datetime | None:
    """Return the time under ``key``, or None when absent or malformed."""
    value = ln.get(key)
    if value is None:
        return None
    try:
        return parse_utc(value)
    except ValueError:
        return None


def slo_numbers(lines: Iterable[dict], doc: StoreDoc, now: datetime) -> SloNumbers:
    """Reduce audit lines (oldest first) and the store to the four SLO numbers.

    Pure: no I/O. Dry-run lines count toward none of (a) to (c). A line that
    lacks a field, or holds a malformed time, drops out of the number that
    needs it and never raises.
    """
    waits: list[float] = []
    cycles = ok_cycles = 0
    launched: list[tuple[int, datetime]] = []
    claimed: dict[int, list[datetime]] = {}
    for ln in lines:
        if not isinstance(ln, dict) or ln.get("dry_run") is True:
            continue
        ts = _line_time(ln, "ts")
        if ts is None:
            continue
        kind, reason = ln.get("kind"), ln.get("reason")
        if kind == "cycle":
            if ts < now - _SLO_WINDOW or reason in _SLO_EXCLUDED_REASONS:
                continue
            cycles += 1
            ok_cycles += ln.get("exit") == 0
        elif kind == "decision" and type(ln.get("issue")) is int:
            if reason == "launched":
                launched.append((ln["issue"], ts))
                approved = _line_time(ln, "approved_at")
                if approved is not None:
                    waits.append((ts - approved).total_seconds())
            elif reason == "claimed":
                claimed.setdefault(ln["issue"], []).append(ts)
    p95 = None
    if waits:
        waits.sort()
        p95 = waits[-(-95 * len(waits) // 100) - 1]  # nearest rank: ceil(0.95 n)
    due = reached = 0
    for n, at in launched:
        end = at + record.LEASE
        hit = any(at <= c < end for c in claimed.get(n, ()))
        if hit or now >= end:
            due += 1
            reached += hit
    return SloNumbers(
        approval_to_launch_p95_s=p95,
        cycle_exit0_share=ok_cycles / cycles if cycles else None,
        claimed_within_lease_share=reached / due if due else None,
        stale_count=sum(1 for e in doc.entries.values() if _is_stale(e, now)),
    )


def slo_report(
    store: Store,
    audit: audit.AuditLog,
    now: datetime,
    *,
    budget_bytes: int | None = None,
) -> dict:
    """Return the SLO report: the four numbers plus how complete their evidence is.

    Reads the store first (``StoreError`` before any audit file is opened), then the
    whole audit rotation set through ``audit.read_history`` (``budget_bytes``
    overrides its default budget; a test uses it to cut the read). Reads local files
    only: no lock, no write, no probe, no ``gh``. Only typed scalars and file names
    are returned, never issue text. An unreadable audit log never raises: it shows
    as ``read_error``.

    ``evidence``: ``error`` when the reader set ``read_error``; else ``missing``
    when no audit file was read; else ``limited`` when the budget cut a file before
    its start; else ``complete``. ``complete`` says only that the budget cut nothing
    of the files that were opened. It does not say the files cover the seven-day
    window, and a rotation that lands during the lock-free read can drop the oldest
    file before it is opened; judge the span from ``oldest_line_ts``.
    ``window_days`` is the window of the exit-0 share only: the p95 wait and the
    claimed share use every launched line read.
    ``oldest_line_ts`` is the earliest ``ts`` that parses, or None.
    """
    doc = _read_store_doc(store)
    lines: tuple[dict, ...] = ()
    skipped, files_read, exhausted, read_error = 0, (), False, None
    try:
        if budget_bytes is None:
            tail = audit.read_history()
        else:
            tail = audit.read_history(budget_bytes=budget_bytes)
    except (OSError, ValueError, RecursionError):
        read_error = "audit_unreadable"
    else:
        lines, skipped, files_read = tail.lines, tail.skipped, tail.files_read
        exhausted, read_error = tail.exhausted, tail.read_error
    numbers = slo_numbers(lines, doc, now)
    stamps = [t for t in (_line_time(ln, "ts") for ln in lines) if t is not None]
    if read_error is not None:
        evidence = "error"
    elif not files_read:
        evidence = "missing"
    elif exhausted:
        evidence = "limited"
    else:
        evidence = "complete"
    return {
        "approval_to_launch_p95_s": numbers.approval_to_launch_p95_s,
        "cycle_exit0_share": numbers.cycle_exit0_share,
        "claimed_within_lease_share": numbers.claimed_within_lease_share,
        "stale_count": numbers.stale_count,
        "window_days": _SLO_WINDOW.days,
        "lines_read": len(lines),
        "skipped_lines": skipped,
        "files_read": list(files_read),
        "oldest_line_ts": format_utc(min(stamps)) if stamps else None,
        "evidence": evidence,
        "read_error": read_error,
    }


# The closed list of W6 verdict codes, in the order of the rule table (design 7.1).
SHADOW_CODES = (
    "unknown_reason",
    "stderr_fallback_seen",
    "no_cron_log",
    "empty_selection",
    "truncated_coverage",
)
# The keys of the one JSON line ``audit.stderr_fallback`` writes.
_STDERR_FALLBACK_KEYS = frozenset({"kind", "ts", "host", "exit", "reason"})


@dataclass(frozen=True)
class ShadowVerdict:
    """The W6 verdict: ``result`` plus counts and closed codes, never any text."""

    result: str  # "pass", "fail" or "inconclusive"
    coverage: dict[str, int]
    mismatches: dict[str, int]
    codes: tuple[str, ...]


def _is_stderr_fallback_line(text: object) -> bool:
    """True when a cron-log line is the JSON object ``stderr_fallback`` writes."""
    if not isinstance(text, str):
        return False
    try:
        value = json.loads(text)
    except (ValueError, RecursionError):
        return False
    return isinstance(value, dict) and set(value) == _STDERR_FALLBACK_KEYS


def shadow_acceptance(
    lines: Iterable[dict],
    cron_lines: Iterable[str] | None,
    *,
    complete: bool = True,
) -> ShadowVerdict:
    """Reduce the shadow-run audit lines and the cron log to a W6 verdict.

    Pure: no I/O, no clock. ``lines`` are audit lines (oldest first);
    ``cron_lines`` are the text lines of the operator's cron log, or ``None`` when
    none was supplied; ``complete`` says every audit source was read to the point
    the caller needs (``not tail.exhausted and tail.read_error is None``). Unlike
    ``cycle_streak``, dry-run ``cycle`` lines count: the shadow run consists of
    them. A fail outranks an inconclusive, and an inconclusive is never a pass.
    Cron text is counted and never echoed.
    """
    audit_lines = cycle_lines = dry_run_lines = unknown_reason = 0
    for ln in lines:
        if not isinstance(ln, dict):
            continue
        audit_lines += 1
        if ln.get("kind") != "cycle":
            continue
        cycle_lines += 1
        dry_run_lines += ln.get("dry_run") is True
        reason = ln.get("reason")
        if not isinstance(reason, str) or reason not in audit.REASONS:
            unknown_reason += 1
    cron_total = cron_fallback = 0
    for text in cron_lines or ():
        cron_total += 1
        cron_fallback += _is_stderr_fallback_line(text)
    found = {
        "unknown_reason": unknown_reason > 0,
        "stderr_fallback_seen": cron_fallback > 0,
        "no_cron_log": cron_lines is None,
        "empty_selection": cycle_lines == 0,
        "truncated_coverage": not complete,
    }
    codes = tuple(code for code in SHADOW_CODES if found[code])
    if found["unknown_reason"] or found["stderr_fallback_seen"]:
        result = "fail"
    elif codes:
        result = "inconclusive"
    else:
        result = "pass"
    return ShadowVerdict(
        result=result,
        coverage={
            "audit_lines": audit_lines,
            "cycle_lines": cycle_lines,
            "dry_run_cycle_lines": dry_run_lines,
            "cron_lines": cron_total,
            "cron_fallback_lines": cron_fallback,
            "cron_other_lines": cron_total - cron_fallback,
        },
        mismatches={
            "unknown_reason": unknown_reason,
            "stderr_fallback": cron_fallback,
        },
        codes=codes,
    )
