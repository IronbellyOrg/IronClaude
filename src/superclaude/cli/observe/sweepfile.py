"""The observer's reader of the sweep's JSON file (issue 706, design 5.1 to 5.3).

A library function only: it reads one local file next to Orca, runs no process and calls no
git. Every string it keeps passes ``sanitize``; every failure is a fixed reason code that never
quotes the file; the ``asks`` list (question text) is dropped right after parsing.
"""

from __future__ import annotations

import errno
import json
import os
import re
import stat
import time
from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from pathlib import Path
from types import MappingProxyType
from typing import Any, Mapping

from superclaude.cli.observe.sanitize import sanitize
from superclaude.contracts import progress as progress_contract

# A report is 100 sessions (the largest grid cell: 100 sessions over 10 Runs) with person rows,
# `detail` on every row and an `asks` list; test_sweepfile measures that file and asserts the
# limit is at least SWEEP_FILE_FACTOR times its size (measured: 224,719 bytes; 8 times is
# 1,797,752 bytes, so 2 MiB).
SWEEP_FILE_MAX_BYTES = 2 * 1024 * 1024
SWEEP_FILE_FACTOR = 8
# The one file the reader opens: after every successful run the sweep rewrites it in place (the
# first run creates it by rename), holding an exclusive lock while it does
# (superclaude.cli.sweep.commands.LATEST_NAME is the same text; a test pins it), so the folder
# is never scanned and its size does not matter. The reader takes a shared lock for its read,
# so it waits out a rewrite instead of reading half of one.
LATEST_NAME = "latest.json"
# How long the reader waits for the sweep's lock before reporting "busy", and how long it waits
# before reading once more when the first read did not parse.
LOCK_WAIT_S = 0.5
PARSE_RETRY_DELAY_S = 0.25

NOT_CONFIGURED = "NOT_CONFIGURED"
ABSENT = "ABSENT"
OK = "OK"
UNAVAILABLE = "UNAVAILABLE"

# Same text as NOTE_DUPLICATE_DISPATCH in superclaude.cli.sweep.classify (a test pins it).
_DUPLICATE_NOTE = "conflict: duplicate Dispatch rows disagree"
_ORCA = "orca:"
_PR_URL = re.compile(r"^https://github\.com/[\w.-]+/[\w.-]+/pull/[0-9]+\Z")


@dataclass(frozen=True)
class SweepRowFacts:
    """The facts of one sweep row, all strings sanitized; None means unknown."""

    cls: str | None = None
    rule: str | None = None
    evidence: str | None = None
    policy: str | None = None
    safe_to_close_reason: str | None = None
    lifecycle: str | None = None
    health: str | None = None
    result: str | None = None
    summary: str | None = None
    # The sweep's own "Next inspection" sentence for the row's rule (detail.recommendation).
    # The observer shows it verbatim and never composes advice text of its own.
    recommendation: str | None = None
    worktree_path: str | None = None
    branch: str | None = None
    issue_number: int | None = None
    issue_url: str | None = None
    # Issue 1173: the row's open pull request, the waiting kind and the retry mark.
    pr_number: int | None = None
    pr_url: str | None = None
    pr_draft: bool | None = None
    pr_title: str | None = None
    waiting_kind: str | None = None
    retry: str | None = None
    duplicate_note: str | None = None


@dataclass(frozen=True)
class SweepRead:
    """One read of the sweep file. Age, skew and stale are derived later by the view."""

    state: str
    reason: str | None = None
    file_name: str | None = None
    report_path: str | None = None
    collected_end: float | None = None
    scope_runs: tuple[str, ...] = ()
    scope_root: str = ""
    # key: the text after "orca:" in row_id (a dispatch id)
    rows: Mapping[str, SweepRowFacts] = field(
        default_factory=lambda: MappingProxyType({})
    )
    sweep_rows: int = 0
    bad_rows: int = 0
    cut: bool = False
    ask_relay_scan: str | None = None
    ask_relay_lapsed: bool | None = None
    # Issue 1099: the ``progress`` object of the file. ``progress_state`` is ``ok``, ``absent``,
    # ``invalid`` or ``unsupported-version`` (None only for a read that never parsed a file);
    # ``progress`` holds the parsed object only when the state is ``ok``. A bad object sets
    # these two fields and nothing else. ``progress_stale`` is set only by the collector, when a
    # newer read held an older ``observedAt`` and the last accepted object was kept instead.
    progress: "progress_contract.ConsumedProgress | None" = None
    progress_state: str | None = None
    progress_stale: bool = False
    # The folder the reader resolved (None when it found none). Set by read_sweep only.
    folder: str | None = None
    # Set only by the collector, on a failed read while a max age is set: the previous good
    # read. The reader never sets it.
    last_good: "SweepRead | None" = None


class _DuplicateKey(Exception):
    pass


def _no_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        if key in out:
            raise _DuplicateKey
        out[key] = value
    return out


def _reject_constant(_name: str) -> Any:
    raise ValueError("non-finite number")


def _fail(state: str, reason: str, file_name: str | None = None) -> SweepRead:
    return SweepRead(state=state, reason=reason, file_name=file_name)


GIT_POINTER_LIMIT = 4096  # bytes read from a worktree's ``.git`` pointer file


def _main_checkout(start: Path) -> Path | None:
    """The main checkout of the repository that holds ``start``, or None.

    The nearest ancestor of ``start`` with a ``.git`` entry is the worktree. A ``.git`` folder
    means it is the main checkout itself (nothing more to find). A ``.git`` pointer file
    (``gitdir: <main>/.git/worktrees/<name>``, at most 4096 bytes, a regular file) names the
    main checkout. Any other shape gives None. A filesystem read only: no process, no git. The
    same rule as ``superclaude.cli.sweep.scope.project_scope`` (this package may not import it;
    a test compares the two).
    """
    for folder in (start, *start.parents):
        git = folder / ".git"
        try:
            if git.is_dir():
                return None
            fd = os.open(git, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        except FileNotFoundError:
            continue
        except OSError:
            return None
        try:
            if not stat.S_ISREG(os.fstat(fd).st_mode):
                return None
            raw = os.read(fd, GIT_POINTER_LIMIT + 1)
        except OSError:
            return None
        finally:
            os.close(fd)
        if len(raw) > GIT_POINTER_LIMIT:
            return None
        lines = raw.decode("utf-8", "replace").splitlines()
        first = lines[0] if lines else ""
        if not first.startswith("gitdir:"):
            return None
        text = first[len("gitdir:") :].strip()
        if not text or "\x00" in text:
            return None
        target = Path(text)
        try:
            target = (target if target.is_absolute() else folder / target).resolve()
        except (OSError, RuntimeError, ValueError):
            return None
        if target.parent.name != "worktrees" or target.parent.parent.name != ".git":
            return None
        main = target.parent.parent.parent
        try:
            return main if (main / ".git").is_dir() else None
        except OSError:
            return None
    return None


def find_sweep_dir(
    sweep_dir: str | os.PathLike[str] | None, auto_search: bool, cwd: str | None = None
) -> Path | None:
    """``--sweep-dir`` if given; else, only when allowed, the nearest ancestor of ``cwd``
    holding ``.dev/sweeps``; else, for a linked worktree, the ``.dev/sweeps`` of its main
    checkout (read from the worktree's ``.git`` pointer file: a filesystem check, no git);
    else None."""
    if sweep_dir is not None and str(sweep_dir) != "":
        return Path(sweep_dir)
    if not auto_search:
        return None
    try:
        start = Path(cwd if cwd is not None else os.getcwd()).absolute()
    except OSError:
        return None
    for folder in (start, *start.parents):
        candidate = folder / ".dev" / "sweeps"
        if candidate.is_dir():
            return candidate
    main = _main_checkout(start)
    if main is not None and (main / ".dev" / "sweeps").is_dir():
        return main / ".dev" / "sweeps"
    return None


def _share_lock(fd: int) -> bool:
    """Shared advisory lock, polled every 50 ms up to ``LOCK_WAIT_S``; False only when the sweep
    holds it for that long. A platform or folder that cannot lock reads without one."""
    try:
        import fcntl  # shortcut: Linux and macOS only, a Windows port needs another lock call
    except ImportError:
        return True
    deadline = time.monotonic() + LOCK_WAIT_S
    while True:
        try:
            fcntl.flock(fd, fcntl.LOCK_SH | fcntl.LOCK_NB)
            return True
        except BlockingIOError:
            if time.monotonic() >= deadline:
                return False
            time.sleep(0.05)
        except OSError:
            return True


def _read_bytes(path: Path) -> tuple[bytes | None, str | None]:
    # O_NONBLOCK: a FIFO with no writer must not hang the open; a regular file ignores the flag, and the
    # fstat check below rejects the FIFO as not-regular.
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | getattr(os, "O_CLOEXEC", 0)
    try:
        fd = os.open(path, flags)
    except FileNotFoundError:
        return None, "no-file"
    except OSError as exc:
        # A symlink fails with ELOOP (or EMLINK on some systems).
        if exc.errno in (errno.ELOOP, errno.EMLINK):
            return None, "not-regular"
        return None, "unreadable"
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            return None, "not-regular"
        if not _share_lock(fd):
            return None, "busy"
        limit = SWEEP_FILE_MAX_BYTES + 1
        chunks: list[bytes] = []
        total = 0
        while total < limit:
            chunk = os.read(fd, min(65536, limit - total))
            if not chunk:
                break
            chunks.append(chunk)
            total += len(chunk)
    except OSError:
        return None, "unreadable"
    finally:
        os.close(fd)
    if total > SWEEP_FILE_MAX_BYTES:
        return None, "too-large"
    return b"".join(chunks), None


def _text(value: object) -> str | None:
    return sanitize(value) if isinstance(value, str) else None


def _epoch(value: object) -> float | None:
    if not isinstance(value, str):
        return None
    text = value[:-1] + "+00:00" if value.endswith("Z") else value  # 3.10 rejects "Z"
    try:
        when = datetime.fromisoformat(text)
    except ValueError:
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return when.timestamp()


def _dict(value: object) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _facts(row: dict[str, Any]) -> SweepRowFacts:
    detail = _dict(row.get("detail"))
    dims = _dict(detail.get("dimensions"))
    issue = _dict(_dict(detail.get("links")).get("issue"))
    number = issue.get("number")
    pull = _dict(_dict(detail.get("links")).get("pull_request"))
    pr_number, pr_url, pr_draft = pull.get("number"), pull.get("url"), pull.get("draft")
    notes = row.get("notes")
    return SweepRowFacts(
        cls=_text(row.get("class")),
        rule=_text(row.get("rule")),
        evidence=_text(row.get("evidence")),
        policy=_text(row.get("policy")),
        safe_to_close_reason=_text(_dict(row.get("safe_to_close")).get("reason")),
        lifecycle=_text(dims.get("lifecycle")),
        health=_text(dims.get("health")),
        result=_text(dims.get("result")),
        summary=_text(detail.get("summary")),
        recommendation=_text(detail.get("recommendation")),
        worktree_path=_text(detail.get("worktree_path")),
        branch=_text(detail.get("branch")),
        issue_number=number
        if isinstance(number, int) and not isinstance(number, bool)
        else None,
        issue_url=_text(issue.get("url")),
        pr_number=pr_number
        if isinstance(pr_number, int) and not isinstance(pr_number, bool)
        else None,
        pr_url=sanitize(pr_url)
        if isinstance(pr_url, str) and _PR_URL.match(pr_url)
        else None,
        pr_draft=pr_draft if isinstance(pr_draft, bool) else None,
        pr_title=(_text(pull.get("title")) or "")[:120] or None,
        waiting_kind=_text(row.get("waiting_kind")),
        retry=_text(dims.get("retry")),
        duplicate_note=_DUPLICATE_NOTE
        if isinstance(notes, list) and _DUPLICATE_NOTE in notes
        else None,
    )


def _rows(raw_rows: list[Any]) -> tuple[dict[str, SweepRowFacts], int, int]:
    """(orca rows by dispatch id, sweep_rows, bad_rows). A row_id seen twice is dropped for
    both copies and counted nowhere."""
    seen: dict[str, dict[str, Any]] = {}
    repeated: set[str] = set()
    bad = 0
    for row in raw_rows:
        row_id = row.get("row_id") if isinstance(row, dict) else None
        if not isinstance(row_id, str):
            bad += 1
        elif row_id in seen:
            repeated.add(row_id)
        else:
            seen[row_id] = row
    kept = {rid: row for rid, row in seen.items() if rid not in repeated}
    keyed: dict[str, SweepRowFacts] = {}
    for rid, row in kept.items():
        if rid.startswith(_ORCA) and len(rid) > len(_ORCA):
            keyed[sanitize(rid[len(_ORCA) :])] = _facts(row)
    return keyed, len(kept), bad


def parse_sweep(data: bytes, file_name: str | None = None) -> SweepRead:
    """Validate and reduce the bytes of one sweep file; never raises."""
    try:
        doc = json.loads(
            data, object_pairs_hook=_no_duplicates, parse_constant=_reject_constant
        )
    except _DuplicateKey:
        return _fail(UNAVAILABLE, "duplicate-key", file_name)
    except (ValueError, RecursionError):
        return _fail(UNAVAILABLE, "parse", file_name)
    if not isinstance(doc, dict):
        return _fail(UNAVAILABLE, "schema", file_name)
    version = doc.get("schema_version")
    if (
        isinstance(version, bool)
        or not isinstance(version, int)
        or version != 1
        or not isinstance(doc.get("observed_at"), str)
        or not isinstance(doc.get("collected"), dict)
        or not isinstance(doc.get("scope"), dict)
        or not isinstance(doc.get("rows"), list)
    ):
        return _fail(UNAVAILABLE, "schema", file_name)
    doc.pop("asks", None)  # question text is never held past this line
    scope = doc["scope"]
    runs = scope.get("runs")
    summary = _dict(doc.get("summary"))
    net = _dict(doc.get("safety_net"))
    lapsed = net.get("lapsed")
    rows, sweep_rows, bad_rows = _rows(doc["rows"])
    consumed = progress_contract.parse_consumer(doc.get("progress"), sanitize)
    return SweepRead(
        state=OK,
        file_name=file_name,
        report_path=_text(doc.get("report_path")),
        collected_end=_epoch(doc["collected"].get("end")),
        scope_runs=tuple(sanitize(r) for r in runs if isinstance(r, str))
        if isinstance(runs, list)
        else (),
        scope_root=_text(scope.get("root")) or "",
        rows=MappingProxyType(rows),
        sweep_rows=sweep_rows,
        bad_rows=bad_rows,
        cut=bool(summary.get("bound_reached"))
        or summary.get("total_is_lower_bound") is True,
        ask_relay_scan=_text(net.get("last_scan_at")),
        ask_relay_lapsed=lapsed if isinstance(lapsed, bool) else None,
        progress=consumed if consumed.state == "ok" else None,
        progress_state=consumed.state,
    )


# A progress document dated more than this far ahead of the observer's clock is not believed.
PROGRESS_FUTURE_S = 30.0


def iso_to_epoch(value: object) -> float | None:
    """Seconds since the epoch of an ISO 8601 text (``Z`` accepted); None when it is not one."""
    return _epoch(value)


def progress_timed(progress: "progress_contract.ConsumedProgress", now: float) -> bool:
    """False when ``generatedAt`` or ``observedAt`` cannot be read as a time, or lies more than
    ``PROGRESS_FUTURE_S`` ahead of ``now`` (the observer's clock); a document that is not
    believed is shown as ``invalid``."""
    for text in (progress.generated_at, progress.observed_at):
        when = _epoch(text)
        if when is None or when - now > PROGRESS_FUTURE_S:
            return False
    return True


def read_sweep(
    sweep_dir: str | os.PathLike[str] | None,
    auto_search: bool = False,
    cwd: str | None = None,
) -> SweepRead:
    """Read ``latest.json`` in the sweep folder; never raises, never scans the folder."""
    try:
        folder = find_sweep_dir(sweep_dir, auto_search, cwd)
        if folder is None:
            return SweepRead(state=NOT_CONFIGURED)
        where = sanitize(str(folder))
        data, reason = _read_bytes(folder / LATEST_NAME)
        if data is None:
            if reason == "no-file":  # nothing exists, so no file name is shown
                return replace(_fail(ABSENT, "no-file"), folder=where)
            return replace(
                _fail(UNAVAILABLE, reason or "unreadable", LATEST_NAME), folder=where
            )
        shown = LATEST_NAME
        read = parse_sweep(data, shown)
        if (
            read.reason == "parse"
        ):  # a write may have been caught half way: look once more
            time.sleep(PARSE_RETRY_DELAY_S)
            again, _ = _read_bytes(folder / LATEST_NAME)
            if again is not None:
                read = parse_sweep(again, shown)
        return replace(read, folder=where)
    except Exception:  # noqa: BLE001 - the observer never stops on this reader
        return _fail(UNAVAILABLE, "unreadable")
