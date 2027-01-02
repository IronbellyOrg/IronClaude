"""The one locked writer of the outstanding-decision ledger (issue 989, requirements 6.3 to 6.6, 6.9).

``append`` is the only function here that opens a source for writing. Under the source's
``decisions.lock`` it looks for the ``event_id``, refuses a source written by a newer format,
repairs a torn tail, writes one UTF-8 line, and fsyncs before it reports success. It never
rewrites a byte: a source only grows. ``read_source`` streams a source and reports damage
(requirements 6.5, 6.6); ``registered_sources`` and ``coordinator_checkout`` find the sources and
the Coordinator checkout from ``git worktree list`` (requirements 6.1, 6.2). ``copy_mirror`` keeps
each worktree source's byte mirror in the Coordinator folder (requirements 6.7 steps 1, 2 and 5).
``repair`` is the one operator-run function that replaces a source (requirements 6.8); no tick calls it.
``retire_copy`` is the last copy before ``scripts/worktree_cleanup.py`` removes a worktree, and the
writer of the ``source_retired`` lines (requirements 6.7 steps 3 and 4).
"""

from __future__ import annotations

import contextlib
import errno
import hashlib
import json
import os
import re
import subprocess
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.engine.allowlist import Policy, check
from superclaude.cli.engine.clock import iso_utc, utc_now
from superclaude.cli.engine.state import (
    LOCK_TIMEOUT_SECONDS,
    LockTimeout,
    locked,
    private_umask,
    root_key,
    state_base,
    write_atomic,
)

from .decision_record import (
    MAX_EVENT_BYTES,
    MAX_FOLDER_BYTES,
    MAX_SOURCE_BYTES,
    RECORD_VERSION,
    Problem,
    build_event_id,
    evidence_ref,
    validate_line,
)
from .policy import ASK_ROOT_GIT, ASK_WORKTREE_GIT
from .relay import repo_name_from_origin

LOCK_NAME = "decisions.lock"
DECISIONS_DIR = Path(".dev") / "decisions"
COORDINATOR_BRANCH = "Coordinator"
COORDINATOR_SOURCE = "Coordinator"
GIT_TIMEOUT_S = 10.0
_ENVELOPE = ("v", "event", "event_id", "ask_id", "at", "by")

_MOUNTINFO = "/proc/self/mountinfo"
_NETWORK_FS = frozenset({"nfs", "nfs4", "cifs", "smb3", "sshfs", "fuse.sshfs", "9p"})
_OCTAL_ESCAPE = re.compile(r"\\([0-7]{3})")

# Named so a test can make one short or failing without touching the process-wide ``os``.
_write = os.write
_fsync = os.fsync
_replace = (
    os.replace
)  # the one step a mirror copy cannot take back: a test makes it raise


@dataclass(frozen=True)
class AppendResult:
    """``appended``, ``duplicate`` (zero lines written) or ``refused`` (with a ``reason``).

    Refusal reasons: ``oversized`` (``detail`` is ``event`` or ``source``), ``invalid_event``,
    ``event_conflict``, ``payload_conflict``, ``newer_version``, ``symlink``, ``not_local_disk``,
    and the retryable ``lock_timeout`` and ``io_error``. ``event`` is the stored event (for a
    duplicate, the original) and ``offset`` its byte offset.
    """

    status: str
    reason: str | None = None
    detail: str | None = None
    event: dict | None = None
    offset: int | None = None

    @property
    def ok(self) -> bool:
        return self.status in ("appended", "duplicate")

    @property
    def retryable(self) -> bool:
        return self.reason in ("lock_timeout", "io_error")


def _refused(reason: str, detail: str | None = None) -> AppendResult:
    return AppendResult("refused", reason, detail)


def _on_network_fs(path: Path) -> bool:
    """True when the longest mount point above ``path`` is a network filesystem."""
    try:
        with open(_MOUNTINFO, encoding="utf-8", errors="replace") as handle:
            text = handle.read()
    except OSError:
        return False  # an unreadable mountinfo counts as local disk: a host without /proc still writes
    target = os.path.realpath(path)
    best, kind = -1, None
    for line in text.splitlines():
        parts = line.split()
        if len(parts) < 7 or "-" not in parts[5:]:
            continue
        sep = parts.index("-", 5)
        if sep + 1 >= len(parts):
            continue
        mount = _OCTAL_ESCAPE.sub(lambda m: chr(int(m[1], 8)), parts[4])
        inside = mount == "/" or target == mount or target.startswith(mount + "/")
        if (
            inside and len(mount) >= best
        ):  # a later line wins a tie: it is mounted on top
            best, kind = len(mount), parts[sep + 1]
    return kind in _NETWORK_FS


def _serialize(event: dict, by: str) -> bytes | AppendResult:
    """The line of ``event`` (envelope keys first, no LF), or the refusal that stops it."""
    body = dict(event)
    body.setdefault("v", RECORD_VERSION)
    body.setdefault("at", iso_utc(utc_now()))
    body["by"] = by
    head = {key: body.pop(key) for key in _ENVELOPE if key in body}
    try:
        line = json.dumps(
            {**head, **body}, ensure_ascii=False, separators=(",", ":")
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        return _refused("invalid_event", f"not serializable: {exc}")
    checked = validate_line(line)
    if isinstance(checked, Problem):
        if checked.reason == "oversized":
            return _refused("oversized", "event")
        return _refused("invalid_event", checked.reason)
    return line


def _body(event: dict) -> dict:
    """An event without ``at``: two lines with the same ``event_id`` agree when these agree."""
    return {key: value for key, value in event.items() if key != "at"}


def _conflict_flag(stored: dict, by: str) -> dict | None:
    """The ``flagged`` line that records a refused event, or None when none can be written."""
    ask_id = stored.get("ask_id")
    if not ask_id:
        return None  # a flag with no ask is valid only for torn_tail
    asked = stored["event"] == "asked"
    try:
        if asked:
            ref = stored["payload_hash"]
        elif isinstance(stored.get("evidence"), dict):
            ref = evidence_ref(stored["evidence"])
        else:
            canonical = json.dumps(_body(stored), sort_keys=True, ensure_ascii=False)
            ref = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        reason = "payload_conflict" if asked else "event_conflict"
        event_id = build_event_id("flagged", reason=reason, ask_id=ask_id, ref=ref)
    except (KeyError, ValueError):
        return None
    return {
        "v": RECORD_VERSION,
        "event": "flagged",
        "event_id": event_id,
        "ask_id": ask_id,
        "at": stored["at"],
        "by": by,
        "reason": reason,
        "candidates": [ask_id],
        "words": None,
        "evidence": None,
        "refused": stored,
    }


def _dump(event: dict) -> bytes:
    return json.dumps(event, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


@dataclass
class _Scan:
    size: int = 0
    fragment: int | None = None  # byte offset of a final fragment that has no LF
    newer: bool = False
    found: tuple[int, dict] | None = (
        None  # offset and body of the first line with the event_id
    )
    seen: bool = False  # the watched id is already in the file


def _scan(fd: int, wanted: str, watch: str | None) -> _Scan:
    """Walk the file once: size, torn fragment, a newer ``v``, the line of ``wanted``, ``watch``.

    A malformed terminated line is ignored here (it is the reader's problem, not an append's);
    an unterminated final fragment is uncommitted bytes and is never matched.
    """
    out = _Scan(size=os.fstat(fd).st_size)
    with os.fdopen(os.dup(fd), "rb") as handle:
        handle.seek(0)
        offset = 0
        for raw in handle:
            if not raw.endswith(b"\n"):
                out.fragment = offset
                break
            try:
                parsed: Any = json.loads(raw)
            except (ValueError, RecursionError):
                parsed = None
            if isinstance(parsed, dict):
                version = parsed.get("v")
                if isinstance(version, int) and not isinstance(version, bool):
                    out.newer = out.newer or version > RECORD_VERSION
                event_id = parsed.get("event_id")
                if event_id == wanted and out.found is None:
                    out.found = (offset, parsed)
                out.seen = out.seen or (watch is not None and event_id == watch)
            offset += len(raw)
    return out


def _write_all(fd: int, data: bytes) -> None:
    view = memoryview(data)
    while view:
        written = _write(fd, view)
        if written <= 0:
            raise OSError(errno.EIO, "write made no progress")
        view = view[written:]


def _fsync_dir(folder: Path) -> None:
    fd = os.open(folder, os.O_RDONLY)
    try:
        _fsync(fd)
    finally:
        os.close(fd)


def _commit(
    fd: int, scan: _Scan, source: Path, line: bytes, by: str, at: str
) -> int | None:
    """Write ``line`` (after LF and a ``torn_tail`` flag when the file ends in a fragment) and
    fsync. Returns the line's byte offset, or None, writing nothing, when the source would pass
    its cap."""
    prefix = b""
    if scan.fragment is not None:
        torn_id = build_event_id(
            "flagged", reason="torn_tail", source=source.name, ref=scan.fragment
        )
        torn = {
            "v": RECORD_VERSION,
            "event": "flagged",
            "event_id": torn_id,
            "ask_id": None,
            "at": at,
            "by": by,
            "reason": "torn_tail",
            "candidates": [],
            "words": None,
            "evidence": None,
            "offset": scan.fragment,
        }
        prefix = b"\n" + _dump(torn) + b"\n"
    data = prefix + line + b"\n"
    if scan.size + len(data) > MAX_SOURCE_BYTES:
        return None
    _write_all(fd, data)
    _fsync(fd)
    return scan.size + len(prefix)


COORDINATOR_FILE = f"{COORDINATOR_SOURCE}.jsonl"


def created_marker(ledger: Path, state_home: str | os.PathLike | None = None) -> Path:
    """The creation marker of one ledger path, outside the checkout (issue 1558).

    A marker lives at ``state_base()/superclaude/decisions-created/<root_key(ledger)>.json``, so
    deleting ``.dev/decisions/`` does not delete it. It is what tells a deleted Coordinator ledger
    from one that was never created.
    """
    return (
        state_base(state_home)
        / "superclaude"
        / "decisions-created"
        / f"{root_key(ledger)}.json"
    )


def mark_created(ledger: Path, state_home: str | os.PathLike | None = None) -> None:
    """Record that ``ledger`` was created. May raise ``OSError``.

    Nothing when its marker exists and no earlier call left a folder sync owed. The folders a
    call has to sync are listed in a note beside the marker (``.unsynced``) until every sync
    succeeded, so a call after a failed folder sync repeats them all (issue 1641).
    """
    marker = created_marker(ledger, state_home)
    note = marker.with_suffix(".unsynced")
    noted = os.path.lexists(note)
    if os.path.lexists(marker) and not noted:
        return
    # write_atomic syncs the file, not the rename or the folders it makes: the marker folder is
    # owed a sync, and so is the parent of every folder the first call has to make (the last one
    # is the first folder that already exists), so power loss cannot erase a marker whose ledger
    # line is durable
    owed = [marker.parent]
    while not owed[-1].exists():
        owed.append(owed[-1].parent)
    with private_umask():
        if not noted:
            # shortcut: when this write fails after it made the folders, the list of made
            # folders is lost and the next call syncs only the marker folder; upgrade when a
            # marker lost that way is seen.
            write_atomic(note, {"folders": [str(folder) for folder in owed]})
        if not os.path.lexists(marker):
            record = {
                "v": 1,
                "ledger": str(Path(ledger).resolve()),
                "created_at": iso_utc(utc_now()),
            }
            write_atomic(marker, record)
        if noted:
            # an earlier call left this note: when it cannot be read or holds bad content, every
            # folder above the marker may be owed (a read error must not block the syncs for good)
            above = [marker.parent, *marker.parent.parents]
            try:
                listed = json.loads(note.read_bytes())["folders"]
                owed = [Path(folder) for folder in listed]
            except (OSError, ValueError, RecursionError, TypeError, KeyError):
                owed = []
            # the writer always lists the marker folder, so a note without it is bad content
            if marker.parent not in owed or any(folder not in above for folder in owed):
                owed = above
        for folder in owed:
            _fsync_dir(folder)
        note.unlink(missing_ok=True)


def was_created(ledger: Path, state_home: str | os.PathLike | None = None) -> bool:
    """True when ``ledger`` has a marker; a marker that is present but unreadable still counts."""
    return os.path.lexists(created_marker(ledger, state_home))


def _append_locked(source: Path, line: bytes, by: str) -> AppendResult:
    existed = os.path.lexists(source)
    try:
        fd = os.open(
            source,
            os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW | os.O_CLOEXEC,
            0o600,
        )
    except OSError as exc:
        if exc.errno == errno.ELOOP:
            return _refused("symlink")
        raise
    try:
        if source.name == COORDINATOR_FILE:
            # The line below is durable whatever happens here: a marker that cannot be written is
            # written by the next append or by ``asks create-ledger``, never turned into a failure.
            with contextlib.suppress(OSError):
                mark_created(source)
        stored = json.loads(line)
        flag = _conflict_flag(stored, by)
        scan = _scan(fd, stored["event_id"], flag["event_id"] if flag else None)
        if scan.newer:
            return _refused("newer_version")
        if scan.found is not None:
            offset, original = scan.found
            if _body(original) == _body(stored):
                # An earlier attempt may have failed its fsync: acknowledge only durable bytes.
                _fsync(fd)
                return AppendResult("duplicate", event=original, offset=offset)
            if flag is not None and not scan.seen:  # the refusal is recorded once
                flag_line = _dump(flag)
                if not isinstance(validate_line(flag_line), Problem):
                    _commit(fd, scan, source, flag_line, by, stored["at"])
            return _refused(
                "payload_conflict" if stored["event"] == "asked" else "event_conflict"
            )
        offset = _commit(fd, scan, source, line, by, stored["at"])
        if offset is None:
            return _refused("oversized", "source")
        if not existed:
            _fsync_dir(source.parent)
        return AppendResult("appended", event=stored, offset=offset)
    finally:
        os.close(fd)


def append(
    source: Path,
    event: dict,
    *,
    by: str,
    lock_timeout: float = LOCK_TIMEOUT_SECONDS,
) -> AppendResult:
    """Append ``event`` to ``source`` under its ``decisions.lock`` (requirements 6.3).

    ``event`` carries its ``event`` name, ``event_id``, ``ask_id`` and fields; ``v`` and ``at``
    are filled in when absent and ``by`` is always set from the argument. The private umask is
    entered before the lock is taken, because ``locked`` makes its folder with the process umask.
    Nothing is acknowledged unless the bytes were written and fsynced.
    """
    source = Path(source)
    if any(p.is_symlink() for p in (source, source.parent, source.parent / LOCK_NAME)):
        return _refused("symlink")
    if _on_network_fs(source):
        return _refused("not_local_disk")
    line = _serialize(event, by)
    if isinstance(line, AppendResult):
        return line
    try:
        with private_umask(), locked(source, LOCK_NAME, lock_timeout):
            return _append_locked(source, line, by)
    except LockTimeout:
        return _refused("lock_timeout")
    except OSError as exc:
        return _refused("io_error", f"{type(exc).__name__}: {exc}")


# ------------------------------------------------------------------- reading


# A line is read with this limit: the event cap, its LF and one byte more. A longer line is
# counted and dropped chunk by chunk, so a huge line never sits in memory.
_READ_LIMIT = MAX_EVENT_BYTES + 2
_SKIP_CHUNK = 65536
FILE_LEVEL = -1  # the ``offset`` of a problem that belongs to the file, not to one line


@dataclass
class ReadResult:
    """What one source holds: its valid events, its problems, and how far it was read.

    ``offsets[i]`` is the byte offset of ``events[i]``. ``problems`` lists every problem;
    ``covered`` holds the offsets of those a ``torn_tail`` flag or a ``repaired`` range
    acknowledges. ``bytes_read`` ends after the last LF; ``fragment`` is the offset of an
    unterminated final fragment (uncommitted bytes, not damage), or None.
    """

    events: list[dict] = field(default_factory=list)
    problems: list[Problem] = field(default_factory=list)
    bytes_read: int = 0
    offsets: list[int] = field(default_factory=list)
    covered: frozenset[int] = frozenset()
    fragment: int | None = None

    @property
    def damage(self) -> list[Problem]:
        """Unreadable lines no flag acknowledges (a higher ``v`` is not damage)."""
        return [
            p
            for p in self.problems
            if p.offset != FILE_LEVEL
            and p.reason != "newer_version"
            and p.offset not in self.covered
        ]

    @property
    def skipped_newer(self) -> int:
        return sum(1 for p in self.problems if p.reason == "newer_version")

    @property
    def file_problems(self) -> list[Problem]:
        """Problems of the file as a whole: ``missing_source`` or ``unreadable:<error>``."""
        return [p for p in self.problems if p.offset == FILE_LEVEL]


def _next_line(handle) -> tuple[bytes | None, int, bool]:
    """``(raw, size, terminated)`` of the next line; ``raw`` is None when it passes the cap."""
    raw = handle.readline(_READ_LIMIT)
    if len(raw) < _READ_LIMIT or raw.endswith(b"\n"):
        return raw, len(raw), raw.endswith(b"\n")
    size = len(raw)
    while True:
        more = handle.readline(_SKIP_CHUNK)
        size += len(more)
        if not more:
            return None, size, False
        if more.endswith(b"\n"):
            return None, size, True


def read_source(path: Path) -> ReadResult:
    """Stream ``path`` and parse each line on its own (requirements 6.5, 6.6).

    A bad line becomes a ``Problem``; the valid lines are still returned, so a problem never makes
    the result empty. A file that was never created is an empty ledger. A final fragment without
    LF is uncommitted bytes: it is neither an event nor a problem. A problem at the offset a
    ``flagged torn_tail`` line names, or from a ``repaired`` event's ``valid_bytes`` up to that
    event, is acknowledged (``covered``) and is not damage. Takes no lock: a concurrent append can
    only show as a final fragment.
    """
    path = Path(path)
    label = str(path)
    out = ReadResult()
    torn: set[int] = set()
    repaired: list[tuple[int, int]] = []  # (valid_bytes, offset of the repaired line)
    ends: dict[int, int] = {}  # offset of each damaged line -> the offset after it
    try:
        handle = open(path, "rb")
    except FileNotFoundError:
        return out
    except OSError as exc:
        name = errno.errorcode.get(exc.errno or 0, "OSError")
        out.problems.append(Problem(label, FILE_LEVEL, f"unreadable:{name}"))
        return out
    with handle:
        offset = 0
        while True:
            raw, size, terminated = _next_line(handle)
            if size == 0:
                break
            if not terminated:
                out.fragment = offset
                break
            if raw is None:
                out.problems.append(Problem(label, offset, "oversized"))
                ends[offset] = offset + size
            else:
                checked = validate_line(raw, source=label, offset=offset)
                if isinstance(checked, Problem):
                    out.problems.append(checked)
                    ends[offset] = offset + size
                else:
                    out.events.append(checked)
                    out.offsets.append(offset)
                    if (
                        checked["event"] == "flagged"
                        and checked["reason"] == "torn_tail"
                    ):
                        # ``_commit`` writes the flag right after its fragment; a flag
                        # replayed by a repair still names an offset of the old file
                        if ends.get(checked["offset"]) == offset:
                            torn.add(checked["offset"])
                    elif checked["event"] == "repaired":
                        # earlier repaired lines at or after this prefix were replayed
                        valid = checked["valid_bytes"]
                        repaired = [r for r in repaired if r[1] < valid]
                        repaired.append((valid, offset))
            offset += size
        out.bytes_read = offset
    out.covered = frozenset(
        p.offset
        for p in out.problems
        if p.offset in torn or any(low <= p.offset < high for low, high in repaired)
    )
    return out


# ------------------------------------------------------------ source lookups

GitRunner = Callable[
    [list[str]], tuple[int, str]
]  # argv after ``git`` -> (exit code, stdout)

# What ``default_git_runner`` may run: the two ``-C <root>`` reads of the asks module.
_GIT_READS = Policy(
    (*ASK_WORKTREE_GIT.templates, *ASK_ROOT_GIT.templates),
    ASK_WORKTREE_GIT.placeholders,
)


def default_git_runner(argv: list[str]) -> tuple[int, str]:
    """Run ``git <argv>`` after the policy accepts it; a start failure is ``(-1, "")``.

    A rejected argv raises ``ArgvRejected`` (an ``OSError``) before any process starts.
    """
    check(_GIT_READS, argv)
    try:
        proc = subprocess.run(
            ("git", *argv),
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=GIT_TIMEOUT_S,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return -1, ""
    return proc.returncode, proc.stdout


@dataclass(frozen=True)
class Source:
    """One registered checkout and the ledger file it holds (requirements 6.1)."""

    name: str  # the worktree folder name
    root: Path
    branch: str | None = None

    @property
    def path(self) -> Path:
        return self.root / DECISIONS_DIR / f"{self.name}.jsonl"


@dataclass(frozen=True)
class Checkout:
    """The Coordinator checkout: where the roll-up mirrors live."""

    root: Path

    @property
    def folder(self) -> Path:
        return self.root / DECISIONS_DIR

    @property
    def source_path(self) -> Path:
        return self.folder / f"{COORDINATOR_SOURCE}.jsonl"

    def mirrors_of(self, name: str) -> list[Path]:
        """The mirror files of a worktree name: ``<name>.jsonl`` and ``<name>.<8 hex>.jsonl``."""
        pattern = re.compile(rf"{re.escape(name)}(\.[0-9a-f]{{8}})?\.jsonl")
        try:
            return sorted(
                p
                for p in self.folder.iterdir()
                if pattern.fullmatch(p.name) and p.is_file()
            )
        except OSError:
            return []


@dataclass(frozen=True)
class Failure:
    """A lookup that found nothing usable, with its reason token."""

    reason: str


def _source(entry: dict[str, Any]) -> Source | None:
    path = entry["path"]
    if entry.get("bare") or not path.startswith("/"):
        return None
    root = Path(path)
    return Source(root.name, root, entry.get("branch"))


def _parse_worktrees(text: str) -> list[Source]:
    # shortcut: no ``-z``, so a path with a newline or a quote is not decoded; add ``-z`` to the
    # template if worktrees are ever named so.
    found: list[Source | None] = []
    entry: dict[str, Any] | None = None
    for line in [*text.split("\n"), ""]:
        if line.startswith("worktree "):
            if entry is not None:
                found.append(_source(entry))
            entry = {"path": line[len("worktree ") :]}
        elif entry is not None and line == "":
            found.append(_source(entry))
            entry = None
        elif entry is not None:
            key, _, value = line.partition(" ")
            if key == "branch":
                entry["branch"] = value.removeprefix("refs/heads/")
            elif key == "bare":
                entry["bare"] = True
    return [s for s in found if s is not None]


def _worktrees(git_runner: GitRunner, root: Path | str) -> list[Source] | Failure:
    code, out = git_runner(
        ["-C", str(Path(root).absolute()), "worktree", "list", "--porcelain"]
    )
    if code != 0:
        return Failure("worktree_list_failed")
    return _parse_worktrees(out)


def registered_sources(
    git_runner: GitRunner, root: Path | str
) -> list[Source] | Failure:
    """The registered checkouts of ``root``'s repository, from ``git worktree list`` (requirements 6.1).

    Never from a key in ``asks.json``. A bare entry is left out. ``Failure("worktree_list_failed")``
    when git cannot be read.
    """
    return _worktrees(git_runner, root)


def _origin_name(git_runner: GitRunner, root: Path | str) -> str | None:
    code, out = git_runner(
        ["-C", str(Path(root).absolute()), "remote", "get-url", "origin"]
    )
    if code != 0:
        return None
    return repo_name_from_origin(out)[0]


def coordinator_checkout(git_runner: GitRunner, root: Path | str) -> Checkout | Failure:
    """The one registered checkout on branch ``Coordinator`` with the origin identity of ``root``.

    The identity is the repository name of the ``origin`` remote, as ``relay.origin_repo_name``
    reads it. Never taken from the engine's ``ctx.root``: ``root`` is any registered checkout of
    the project. Zero matches give ``coordinator_checkout_missing``, two give
    ``coordinator_checkout_ambiguous``, an unreadable origin of ``root`` ``origin_unreadable`` and
    an unreadable list ``worktree_list_failed`` (requirements 6.2).
    """
    listed = _worktrees(git_runner, root)
    if isinstance(listed, Failure):
        return listed
    candidates = [s for s in listed if s.branch == COORDINATOR_BRANCH]
    if not candidates:
        return Failure("coordinator_checkout_missing")
    want = _origin_name(git_runner, root)
    if want is None:
        return Failure("origin_unreadable")
    same = [c for c in candidates if _origin_name(git_runner, c.root) == want]
    if not same:
        return Failure("coordinator_checkout_missing")
    if len(same) > 1:
        return Failure("coordinator_checkout_ambiguous")
    return Checkout(same[0].root)


def _worktree_created(root: Path) -> float | None:
    """When the linked worktree at ``root`` was made: the time of ``commondir`` in the git folder its
    ``.git`` file names, which is written once. None for a main checkout or when it cannot be read."""
    try:
        head = (root / ".git").read_text(encoding="utf-8").strip()
        if not head.startswith("gitdir: "):
            return None
        return (root / head.removeprefix("gitdir: ") / "commondir").stat().st_mtime
    except (OSError, UnicodeError):
        return None


def own_mirrors(source: Source, coordinator: Checkout) -> list[Path]:
    """The mirrors that can be this worktree's: one last written before the worktree was made belongs
    to an earlier, retired worktree of the same name. An unknown time keeps every mirror."""
    mirrors = coordinator.mirrors_of(source.name)
    created = _worktree_created(source.root)
    if created is None:
        return mirrors
    return [m for m in mirrors if not _older(m, created)]


def _older(mirror: Path, created: float) -> bool:
    try:
        return mirror.stat().st_mtime < created
    except OSError:
        return False


def read_registered(source: Source, coordinator: Checkout | None) -> ReadResult:
    """Read a registered source; a source file that is gone but has a mirror is ``missing_source``.

    A file never created is an empty ledger. A file gone while the Coordinator holds a mirror of it
    is missing evidence (requirements 6.7 step 5): the result carries one file-level
    ``missing_source`` problem and is never empty-and-clean. The Coordinator's own source has no
    mirror.
    """
    if os.path.lexists(source.path):
        return read_source(source.path)
    if (
        coordinator is not None
        and coordinator.root != source.root
        and own_mirrors(source, coordinator)
    ):
        return ReadResult(
            problems=[Problem(str(source.path), FILE_LEVEL, "missing_source")]
        )
    return ReadResult()


# ------------------------------------------------------------------- mirror copy

MIRROR_DIVERGED = "mirror_diverged"
MIRROR_PENDING = "mirror_pending"
# A source is started, and a replace is made, only with this many seconds of the module budget
# left: the NFR-006 figure (requirements 11.1, M-3 of the design review). Never below 5.
MIRROR_RESERVE_S = 5.0
_COPY_CHUNK = 1 << 20
_TEMP_SUFFIX = (
    ".tmp"  # one temporary file per mirror, so a stale one is overwritten, not piled up
)


@dataclass(frozen=True)
class CopyResult:
    """What one ``copy_mirror`` call did to one source's mirror.

    ``status``: ``copied`` (the mirror now equals the committed bytes), ``current`` (nothing to do:
    the mirror already equals them, the source is empty or was never created, or it is the
    Coordinator's own file), ``diverged`` (the mirror is not a byte prefix and was kept; ``reason``
    ``mirror_diverged``), ``pending`` (the time reserve was missing; ``reason`` ``mirror_pending``) or
    ``failed`` (``reason`` is ``lock_timeout``, ``oversized``, ``symlink``, ``not_local_disk`` or
    ``io_error``; the old mirror is untouched and the next tick tries again). ``renamed`` is the
    ``.diverged-<time>`` file a repair re-copy made. ``folder_warning`` is true when the
    Coordinator folder holds 75 percent of ``MAX_FOLDER_BYTES`` or more; it never stops a copy.
    """

    status: str
    mirror: Path | None = None
    reason: str | None = None
    renamed: Path | None = None
    folder_warning: bool = False


def _first_line_hash(data: bytes) -> str | None:
    """SHA-256 (hex) of the first line without its LF, or None when ``data`` is empty."""
    if not data:
        return None
    return hashlib.sha256(data.split(b"\n", 1)[0]).hexdigest()


def _mirror_first_line(path: Path) -> str | None:
    with open(path, "rb") as handle:
        return _first_line_hash(handle.readline(MAX_EVENT_BYTES + 2))


def _committed(path: Path, lock_timeout: float) -> bytes | CopyResult:
    """The source's bytes up to its last LF, read under the source lock (requirements 6.7 step 1).

    An unterminated final fragment is uncommitted and is left out. The lock is released before this
    returns, so no caller holds two locks.
    """
    with private_umask(), locked(path, LOCK_NAME, lock_timeout):
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
        with os.fdopen(fd, "rb") as handle:
            if os.fstat(handle.fileno()).st_size > MAX_SOURCE_BYTES:
                return CopyResult(
                    "failed", reason="oversized"
                )  # a mirror carries its source's cap
            data = handle.read()
    return data[: data.rfind(b"\n") + 1]


def _compare(mirror: Path, data: bytes) -> str:
    """``absent``, ``equal``, ``prefix`` (a shorter byte prefix of ``data``) or ``diverged``."""
    try:
        fd = os.open(mirror, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
    except FileNotFoundError:
        return "absent"
    view = memoryview(data)
    pos = 0
    with os.fdopen(fd, "rb") as handle:
        if os.fstat(handle.fileno()).st_size > len(data):
            return "diverged"
        while chunk := handle.read(_COPY_CHUNK):
            if view[pos : pos + len(chunk)] != chunk:
                return "diverged"
            pos += len(chunk)
    return "equal" if pos == len(data) else "prefix"


def _repaired_ids(data: bytes) -> set[str]:
    found: set[str] = set()
    for raw in data.split(b"\n"):
        if b'"repaired"' not in raw:
            continue
        try:
            event = json.loads(raw)
        except (ValueError, RecursionError):  # a damaged line may be anything
            continue
        if isinstance(event, dict) and event.get("event") == "repaired":
            if isinstance(event.get("event_id"), str):
                found.add(event["event_id"])
    return found


def _ask_ids(data: bytes) -> set[str]:
    """The non-empty ``ask_id`` of every readable line of ``data`` (an unreadable line is skipped).

    An ask id carries the transcript session id, so it names one worktree's history. The other event
    ids do not: a torn-tail flag and a ``repaired`` event are keyed by file name and offset or time,
    so two unrelated worktrees of one name can hold equal ones (their ``ask_id`` is null).
    """
    found: set[str] = set()
    for raw in data.split(b"\n"):
        try:
            event = json.loads(raw)
        except (ValueError, RecursionError):  # a damaged line may be anything
            continue
        if (
            isinstance(event, dict)
            and isinstance(event.get("ask_id"), str)
            and event["ask_id"]
        ):
            found.add(event["ask_id"])
    return found


def _repaired_from(mirror: Path, data: bytes) -> bool:
    """True when ``data`` is the repaired continuation of ``mirror`` rather than another worktree's.

    The source holds a ``repaired`` event the mirror lacks and shares an ``ask_id`` with it. A repair
    replays every later valid line, so a source whose damaged first line was repaired still shares
    them; a reused worktree name does not.

    shortcut: a source whose only line was damaged, with nothing readable replayed, shares no ask id
    with its mirror and cannot be told from a reused name by content. It takes the hash-suffixed
    mirror and the damaged plain mirror stays; upgrade by comparing the repaired event's
    ``evidence_copy`` bytes with the mirror if that case matters.
    """
    held = mirror.read_bytes()
    if not _repaired_ids(data) - _repaired_ids(held):
        return False
    return bool(_ask_ids(held) & _ask_ids(data))


def _mirror_path(source: Source, coordinator: Checkout, data: bytes) -> Path:
    """Where this source's mirror lives (requirements 6.1): ``<name>.jsonl``, or, when that file is
    another worktree's (a different first line) or is the Coordinator's own source,
    ``<name>.<first 8 hex of the first line's digest>.jsonl``.

    A different first line is not another worktree's when the source is the repaired continuation of
    that file (``_repaired_from``: a repair of a damaged first line rewrites the first line). The
    plain name is then kept, and ``_install`` renames the old file ``<name>.diverged-<UTC time>``
    and writes the mirror afresh (requirements 6.7 step 2).
    """
    digest = _first_line_hash(data) or ""
    plain = coordinator.folder / f"{source.name}.jsonl"
    suffixed = coordinator.folder / f"{source.name}.{digest[:8]}.jsonl"
    if suffixed.is_symlink() or plain.is_symlink():
        raise OSError(errno.ELOOP, "mirror is a symlink")
    if suffixed.exists():
        return suffixed
    if plain == coordinator.source_path:
        return suffixed  # a worktree named like the Coordinator's source never writes over it
    if os.path.lexists(plain) and _mirror_first_line(plain) not in (None, digest):
        # a worktree name reused after an earlier worktree was retired, unless the source is the
        # repaired continuation of that very file
        return plain if _repaired_from(plain, data) else suffixed
    return plain


def _free_name(folder: Path, name: str, stamp: str) -> Path:
    target = folder / f"{name}.diverged-{stamp}.jsonl"
    count = 1
    while os.path.lexists(target):
        count += 1
        target = folder / f"{name}.diverged-{stamp}-{count}.jsonl"
    return target


def _folder_warning(folder: Path) -> bool:
    """True at 75 percent of ``MAX_FOLDER_BYTES`` (requirements 6.4); only a warning, never a refusal."""
    total = 0
    try:
        for entry in folder.iterdir():
            if entry.name.endswith(".jsonl") and entry.is_file():
                total += entry.stat().st_size
    except OSError:
        return False
    return total * 4 >= MAX_FOLDER_BYTES * 3


def _install(
    source: Source,
    coordinator: Checkout,
    data: bytes,
    remaining: Callable[[], float],
    lock_timeout: float,
    now: datetime,
) -> CopyResult:
    """Under the destination folder's lock: replace the mirror with ``data`` when it is a prefix."""
    folder = coordinator.folder
    with private_umask(), locked(coordinator.source_path, LOCK_NAME, lock_timeout):
        mirror = _mirror_path(source, coordinator, data)
        state = _compare(mirror, data)
        if state == "equal":
            return CopyResult("current", mirror)
        if state == "diverged":
            # Requirements 6.7 step 2: kept, unless the source holds a repaired event the mirror lacks.
            if not _repaired_ids(data) - _repaired_ids(mirror.read_bytes()):
                return CopyResult("diverged", mirror, MIRROR_DIVERGED)
        tmp = folder / f".{mirror.name}{_TEMP_SUFFIX}"
        fd = os.open(
            tmp,
            os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW | os.O_CLOEXEC,
            0o600,
        )
        renamed = None
        try:
            try:
                _write_all(fd, data)
                _fsync(fd)
            finally:
                os.close(fd)
            if (
                remaining() < MIRROR_RESERVE_S
            ):  # the second time check, before the replace
                tmp.unlink(missing_ok=True)
                return CopyResult("pending", mirror, MIRROR_PENDING)
            if state == "diverged":
                stamp = now.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
                renamed = _free_name(folder, source.name, stamp)
                os.rename(mirror, renamed)
            _replace(tmp, mirror)
        except BaseException:
            tmp.unlink(missing_ok=True)
            raise
        _fsync_dir(folder)
        return CopyResult("copied", mirror, renamed=renamed)


def copy_mirror(
    source: Source,
    coordinator: Checkout,
    remaining: Callable[[], float],
    *,
    lock_timeout: float = LOCK_TIMEOUT_SECONDS,
    now: datetime | None = None,
) -> CopyResult:
    """Copy ``source``'s committed bytes over its byte mirror in the Coordinator folder (requirements
    6.7 steps 1, 2 and 5, 6.4).

    ``remaining`` returns the seconds left of the module's time budget. A source is started only when
    ``MIRROR_RESERVE_S`` are left, and the check is made again before the ``os.replace`` of the
    temporary file; otherwise nothing changes and the result is ``pending`` (the next tick copies).
    The source is read up to its last LF under its own lock, which is released before the
    destination folder's lock is taken: no operation holds two locks. The mirror is replaced only
    when it is a byte prefix of those bytes; one that is not is kept (``diverged``), or, when the
    source holds a ``repaired`` event the mirror lacks, renamed ``<name>.diverged-<UTC time>.jsonl``
    and written afresh. The Coordinator's own source is never copied over itself. A source file that
    was never created is an empty ledger and needs no mirror.
    """
    if source.root.resolve() == coordinator.root.resolve():
        return CopyResult("current")
    if not os.path.lexists(source.path):
        return CopyResult("current")
    if remaining() < MIRROR_RESERVE_S:
        return CopyResult("pending", reason=MIRROR_PENDING)
    try:
        if any(
            p.is_symlink()
            for p in (
                source.path,
                source.path.parent,
                coordinator.folder,
                coordinator.folder / LOCK_NAME,
            )
        ):
            return CopyResult("failed", reason="symlink")
        if _on_network_fs(coordinator.folder):
            return CopyResult("failed", reason="not_local_disk")
        data = _committed(source.path, lock_timeout)
        if isinstance(data, CopyResult):
            return data
        if not data:
            return CopyResult("current")
        done = _install(
            source,
            coordinator,
            data,
            remaining,
            lock_timeout,
            now or utc_now(),
        )
    except LockTimeout:
        return CopyResult("failed", reason="lock_timeout")
    except OSError as exc:
        return CopyResult(
            "failed", reason="symlink" if exc.errno == errno.ELOOP else "io_error"
        )
    return CopyResult(
        done.status,
        done.mirror,
        done.reason,
        done.renamed,
        _folder_warning(coordinator.folder),
    )


# ---------------------------------------------------------------------- repair


@dataclass(frozen=True)
class RepairResult:
    """What ``repair`` did, for the ``asks repair`` command to map to an exit code (Task 17).

    ``status`` is one of three:

    * ``repaired`` (exit 0): the source now holds its valid prefix, the replayed lines and the
      ``repaired`` event last; ``evidence_copy`` is the private copy of the original bytes.
    * ``refused`` (exit 2): nothing changed, neither the source nor the evidence directory.
      ``reason``: ``not_damaged`` (a repair never runs on a source with no unacknowledged
      unreadable line, or one that does not exist), ``newer_version`` (a line written by a newer
      format would be dropped, so the operator upgrades first), ``symlink``, ``not_local_disk``.
    * ``failed`` (exit 3): not acknowledged as a success. ``reason``: ``lock_timeout`` and
      ``evidence_unwritable`` (the evidence directory or file cannot be made) change nothing;
      ``validation_failed`` and ``io_error`` before the replace change nothing either. After the
      replace a failure is ``replay_incomplete`` (a replayed line or the ``repaired`` event could not
      be written): ``changed`` is True and ``evidence_copy`` holds the original bytes.

    ``valid_bytes`` is the length of the kept prefix, ``replayed`` the lines re-appended after it, and
    ``skipped`` the ``event_id`` of each later valid line that ``append`` refused as a conflict (it
    stays in the evidence copy only). ``changed`` is True once the source was replaced.
    """

    status: str
    reason: str | None = None
    detail: str | None = None
    evidence_copy: Path | None = None
    valid_bytes: int | None = None
    replayed: int = 0
    skipped: tuple[str, ...] = ()
    changed: bool = False

    @property
    def ok(self) -> bool:
        return self.status == "repaired"


class _ReplayFailed(Exception):
    """A replayed line or the ``repaired`` event could not be written after the replace."""


def _save_evidence(
    folder: Path, name: str, original: bytes, now: datetime, taken: set[str]
) -> tuple[Path, str]:
    """Write ``original`` to a new private file ``<name>.evidence-<UTC time>`` in ``folder``.

    The file is made with ``O_EXCL``, so an existing file is never overwritten; when the name (or the
    ``repaired`` event id of that time) is taken the time moves on one second. Returns the path and
    the time text that the ``repaired`` event shares. A partial file this call made is removed, and
    no other file is ever deleted.
    """
    folder.mkdir(
        parents=True, exist_ok=True
    )  # new folders are 0700: the caller holds private_umask
    folder = folder.absolute()
    while True:
        stamp = iso_utc(now)
        path = folder / f"{name}.evidence-{stamp}"
        if build_event_id("repaired", source=name, time=stamp) in taken:
            now += timedelta(seconds=1)
            continue
        try:
            fd = os.open(
                path,
                os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC,
                0o600,
            )
        except FileExistsError:
            now += timedelta(seconds=1)
            continue
        try:
            try:
                _write_all(fd, original)
                _fsync(fd)
            finally:
                os.close(fd)
            _fsync_dir(folder)
        except BaseException:
            path.unlink(missing_ok=True)
            raise
        return path, stamp


def _put(source: Path, event: dict, by: str) -> AppendResult:
    """``append`` for a caller that already holds the source lock."""
    line = _serialize(event, by)
    if isinstance(line, AppendResult):
        return line
    return _append_locked(source, line, by)


def _replay_and_record(
    source: Path, later: list[dict], repaired: dict
) -> tuple[int, tuple[str, ...]]:
    """Re-append each later valid line with its unchanged ``event_id``, then the ``repaired`` event."""
    replayed, skipped = 0, []
    for event in later:
        result = _put(source, event, event["by"])
        if result.status == "appended":
            replayed += 1
        elif result.status == "refused" and result.reason in (
            "event_conflict",
            "payload_conflict",
        ):
            skipped.append(event["event_id"])  # a duplicate (same body) is harmless
        elif not result.ok:
            raise _ReplayFailed(f"{event['event_id']}: {result.reason}")
    done = _put(source, repaired, "repair")
    if not done.ok:
        raise _ReplayFailed(f"{repaired['event_id']}: {done.reason}")
    return replayed, tuple(skipped)


def _repair_locked(
    source: Path, original_copy_dir: Path, now: datetime
) -> RepairResult:
    read = read_source(source)
    if read.file_problems:
        return RepairResult("failed", "io_error", read.file_problems[0].reason)
    if read.skipped_newer:
        return RepairResult("refused", "newer_version")
    if not read.damage:
        return RepairResult("refused", "not_damaged")
    valid = min(
        p.offset for p in read.damage
    )  # the first unreadable line ends the prefix
    original = source.read_bytes()
    taken = {e["event_id"] for e in read.events if e["event"] == "repaired"}
    try:
        evidence, stamp = _save_evidence(
            original_copy_dir, source.name, original, now, taken
        )
    except OSError as exc:
        return RepairResult(
            "failed", "evidence_unwritable", f"{type(exc).__name__}: {exc}"
        )
    tmp = source.parent / f".{source.name}.repair{_TEMP_SUFFIX}"
    try:
        fd = os.open(
            tmp,
            os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW | os.O_CLOEXEC,
            0o600,
        )
        try:
            _write_all(fd, original[:valid])
            _fsync(fd)
        finally:
            os.close(fd)
        # Step 3: the replacement is judged by the same reader that found the damage.
        check_read = read_source(tmp)
        if (
            check_read.damage
            or check_read.file_problems
            or check_read.skipped_newer
            or check_read.fragment is not None
            or check_read.bytes_read != valid
        ):
            tmp.unlink(missing_ok=True)
            return RepairResult(
                "failed",
                "validation_failed",
                "the valid prefix does not read clean",
                evidence,
                valid,
            )
        _replace(tmp, source)  # step 4: atomic, under the lock the caller holds
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
    try:
        _fsync_dir(source.parent)
        later = [
            e for e, at in zip(read.events, read.offsets, strict=True) if at >= valid
        ]
        record = {
            "event": "repaired",
            "event_id": build_event_id("repaired", source=source.name, time=stamp),
            "ask_id": None,
            "at": stamp,
            "source": source.name,
            "evidence_copy": str(evidence),
            "valid_bytes": valid,
        }
        replayed, skipped = _replay_and_record(source, later, record)
    except (_ReplayFailed, OSError) as exc:
        return RepairResult(
            "failed", "replay_incomplete", str(exc), evidence, valid, changed=True
        )
    return RepairResult(
        "repaired", None, None, evidence, valid, replayed, skipped, True
    )


def repair(
    source: Path,
    *,
    original_copy_dir: Path,
    lock_timeout: float = LOCK_TIMEOUT_SECONDS,
    now: datetime | None = None,
) -> RepairResult:
    """The operator repair of a damaged source (requirements 6.8; invariant I4 of section 13.1).

    Run only by the ``asks repair`` command; nothing in the module or the engine tick calls it.
    Everything happens under the source's ``decisions.lock``:

    1. a source with no unacknowledged unreadable line is refused (``not_damaged``), changing nothing;
    2. the original bytes are copied to a new private file ``<source name>.evidence-<UTC time>`` in
       ``original_copy_dir`` (mode 0600, never overwritten, never deleted by this code);
    3. a replacement holding the bytes before the first damaged line (``valid_bytes``) is written next
       to the source and read back with ``read_source``;
    4. ``os.replace`` swaps it in and the folder is fsynced;
    5. every later line that is itself a valid record is re-appended with its unchanged ``event_id``
       (``append``'s idempotence makes a repeat harmless); what the original held beyond that, the
       damaged lines and an unterminated final fragment, stays in the evidence copy only;
    6. the ``repaired`` event (``by`` ``repair``, ``source``, ``evidence_copy``, ``valid_bytes``) goes
       last, so the lines from ``valid_bytes`` on are acknowledged by section 6.5.

    A mirror that stops being a byte prefix is handled by ``copy_mirror`` (section 6.7 step 2).
    The result type documents the three outcomes the command maps to exit 0, 2 and 3.
    """
    source = Path(source)
    if not os.path.lexists(source):
        return RepairResult("refused", "not_damaged", "the source does not exist")
    if any(p.is_symlink() for p in (source, source.parent, source.parent / LOCK_NAME)):
        return RepairResult("refused", "symlink")
    if _on_network_fs(source):
        return RepairResult("refused", "not_local_disk")
    try:
        with private_umask(), locked(source, LOCK_NAME, lock_timeout):
            return _repair_locked(source, Path(original_copy_dir), now or utc_now())
    except LockTimeout:
        return RepairResult("failed", "lock_timeout")
    except OSError as exc:
        return RepairResult("failed", "io_error", f"{type(exc).__name__}: {exc}")


# ----------------------------------------------------------------- retire copy

RETIRE_BY = "retire"  # the ``by`` of a ``source_retired`` line
# The exit codes of ``asks retire-copy``.
RETIRE_EQUAL = 0
RETIRE_DIFFERS = 2
RETIRE_FAILED = 3
_NO_BUDGET = 86400.0  # the retire path is not under the engine tick's time budget


@dataclass(frozen=True)
class RetireResult:
    """What ``retire_copy`` found, for the ``asks retire-copy`` command to map to an exit code.

    ``code`` is ``RETIRE_EQUAL`` (0: every ledger source of the worktree equals its mirror, meaning
    every source byte through its last LF; an unterminated final fragment is neither copied nor
    compared), ``RETIRE_DIFFERS`` (2: a source and its mirror differ, ``reason`` ``mirror_diverged``,
    for example a diverged mirror) or ``RETIRE_FAILED`` (3: nothing was proven; ``reason`` is the
    Coordinator lookup token, ``lock_timeout``, ``io_error`` or another ``CopyResult`` token, or the
    refusal of an annotation line). ``annotated`` counts the ``source_retired`` lines this call wrote.
    """

    code: int
    reason: str | None = None
    detail: str | None = None
    annotated: int = 0

    @property
    def ok(self) -> bool:
        return self.code == RETIRE_EQUAL


def _ledger_names(worktree: Path) -> list[str]:
    """The names of the ``.jsonl`` files in ``<worktree>/.dev/decisions`` (a missing folder has none)."""
    try:
        found = os.listdir(worktree / DECISIONS_DIR)
    except OSError:
        return []
    return sorted(n[: -len(".jsonl")] for n in found if n.endswith(".jsonl"))


def _annotate_retired(
    worktree: Path,
    coordinator: Checkout,
    git_runner: GitRunner,
    lookup_root: Path,
    now: datetime | None,
) -> RetireResult:
    """Append one ``source_retired`` line to ``Coordinator.jsonl`` for each still-open ask whose
    ``asked`` line is in a mirror of this worktree (requirements 6.7 step 4).

    The fold reads the mirrors of the worktree (its own folder may be gone), the other registered
    sources and ``Coordinator.jsonl``. The ``event_id`` is ``source_retired:<ask_id>:<source>``, so a
    second call finds the line and writes nothing; ``retired_at`` is taken only for a line not yet there.
    """
    # decision_fold imports this module, so it cannot be imported at module level.
    from .decision_fold import fold

    registered = registered_sources(git_runner, lookup_root)
    if isinstance(registered, Failure):
        return RetireResult(RETIRE_FAILED, registered.reason)
    mirrors = coordinator.mirrors_of(worktree.name)
    pairs = [(m.name, read_source(m)) for m in mirrors]
    pairs += [
        (s.name, read_registered(s, coordinator))
        for s in registered
        if s.root != coordinator.root and s.root != worktree
    ]
    pairs.append((COORDINATOR_SOURCE, read_source(coordinator.source_path)))
    names = {m.name for m in mirrors}
    rows = [r for r in fold(pairs).outstanding if r.source in names]
    have = {e["event_id"] for e in read_source(coordinator.source_path).events}
    stamp = iso_utc(now or utc_now())
    written = 0
    for row in rows:
        event_id = build_event_id(
            "source_retired", ask_id=row.ask_id, source=row.source
        )
        if event_id in have:
            continue
        done = append(
            coordinator.source_path,
            {
                "event": "source_retired",
                "event_id": event_id,
                "ask_id": row.ask_id,
                "at": stamp,
                "source": row.source,
                "retired_at": stamp,
            },
            by=RETIRE_BY,
        )
        if not done.ok:
            return RetireResult(
                RETIRE_FAILED, done.reason or "append_failed", done.detail, written
            )
        written += done.status == "appended"
    return RetireResult(RETIRE_EQUAL, annotated=written)


def retire_copy(
    worktree: Path | str,
    *,
    annotate: bool = False,
    git_runner: GitRunner = default_git_runner,
    root: Path | str | None = None,
    lock_timeout: float = LOCK_TIMEOUT_SECONDS,
    now: datetime | None = None,
) -> RetireResult:
    """The last copy before a worktree is retired, and the check that its mirrors are equal
    (requirements 6.7 steps 3 and 4).

    Runs ``copy_mirror`` for every ``<worktree>/.dev/decisions/*.jsonl`` against the Coordinator
    checkout (found as the tick finds it, through ``git worktree list``) with a time argument that
    never runs out: the retire path is not under the tick's budget. A copy that is ``copied`` or
    ``current`` leaves the mirror equal to the committed bytes of its source; a mirror that is kept
    because it is not a byte prefix gives ``RETIRE_DIFFERS``; a failed lookup, a busy lock, an I/O
    error or a refused copy gives ``RETIRE_FAILED``. A worktree with no ledger source is equal and
    needs no lookup. With ``annotate`` (after the removal, so the worktree folder may be gone) one
    ``source_retired`` line per still-open ask of the worktree's mirrors is appended, once each.
    ``root`` is where the git reads run when the worktree folder no longer exists.
    """
    wt = Path(worktree).absolute()
    names = _ledger_names(wt)
    if not names and not annotate:
        return RetireResult(RETIRE_EQUAL)
    lookup_root = wt if wt.is_dir() else Path(root) if root else Path.cwd()
    coordinator = coordinator_checkout(git_runner, lookup_root)
    if isinstance(coordinator, Failure):
        return RetireResult(RETIRE_FAILED, coordinator.reason)
    if names and wt.resolve() == coordinator.root.resolve():
        # the Coordinator checkout's folder is the roll-up itself, never a source to retire
        return RetireResult(RETIRE_FAILED, "coordinator_checkout")
    copies = [
        copy_mirror(
            Source(name, wt),
            coordinator,
            lambda: _NO_BUDGET,
            lock_timeout=lock_timeout,
            now=now,
        )
        for name in names
    ]
    failed = [c for c in copies if c.status in ("failed", "pending")]
    if failed:
        return RetireResult(RETIRE_FAILED, failed[0].reason or "io_error")
    if any(c.status == "diverged" for c in copies):
        return RetireResult(RETIRE_DIFFERS, MIRROR_DIVERGED)
    if annotate:
        return _annotate_retired(wt, coordinator, git_runner, lookup_root, now)
    return RetireResult(RETIRE_EQUAL)
