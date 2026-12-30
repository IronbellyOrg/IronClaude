"""The read-only listing the coordinator reads at each wake (issue 770).

``claims`` joins the watcher's claimed entries (``dispatch.json``), the level words of
the launch prompt vocabulary and the adoption rows of the coordinator's approvals
directory, and says which level-``none`` claims nobody adopted yet. Its output is
data: it authorizes nothing, and ``claim-status``, ``steps-check``, the grant row and
``adopt-create`` still decide. Every printed word comes from a closed set; no issue
text and no file body is ever returned.

Only reads happen here: ``lstat`` (the type, the size and, for rule D1 below, the
modification time of the two claim files), one bounded read of a ``next-steps.md`` and
``adopt_show`` (which takes no lock). Nothing is written, renamed, locked or run.

Rule D1 (issue 1626): a claim whose latest adoption round is ``settled`` is listed
``unadopted`` again, with ``ready: true``, when both claim files were written after that
round was reserved (their ``lstat`` modification time is later than the row's
``created_at`` plus one second); otherwise it stays ``adopted``. The rule compares a
file-system time with the coordinator's own ``created_at`` stamp, so the one clock limit
applies: a coordinator clock behind the file-system clock makes the original claim files
read as a later claim, and one ahead of it hides a later claim until the files are newer
than the stamp. It only lists; ``adopt-create`` and its own refusals still decide.
"""

from __future__ import annotations

import calendar
import os
import re
import stat
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.issue_watch import cycle, launch, notice, predicates, record

from . import approval_record, handoff, stage_steps

SCHEMA = "sc-pending-list/v1"

LEVEL_UNKNOWN = "level-unknown"
LEVEL_CONFLICT = "level-conflict"
PROMPT_INVALID = "launch-prompt-invalid"
STAGE_NO_BRIEF = "stage-no-brief"
ROW_INVALID = "adoption-row-invalid"
STEPS_UNREADABLE = "next-steps-unreadable"
WORKTREE_TOO_LARGE = "worktree-too-large"
APPROVAL_CANCELLED = "approval-cancelled"
MANUAL_CLAIM = handoff.MANUAL_CLAIM
REPORT_WORDS = (
    LEVEL_UNKNOWN,
    LEVEL_CONFLICT,
    PROMPT_INVALID,
    STAGE_NO_BRIEF,
    ROW_INVALID,
    STEPS_UNREADABLE,
    WORKTREE_TOO_LARGE,
    APPROVAL_CANCELLED,
    MANUAL_CLAIM,
)
"""The closed ``report`` word set: six words of the design, ``worktree-too-large``,
``approval-cancelled`` (issue 775: an approval the watcher found cancelled) and
``manual-claim`` (issue 985: a claimed entry the watcher never launched)."""

BRIEF_STAGES = ("research", "spec", "plan", "debug")
"""The stages of level ``none`` that have a brief row; ``implement`` has none."""

SOURCE_ENTRY = "entry"
SOURCE_KEPT_LINE = "kept-line"
SOURCE_NEXT_STEPS = "next-steps"

_CLAIM_FILES = ("issue-summary.md", "next-steps.md")


class _Report(Exception):
    """One claim ends as a ``report`` row; ``word`` is one of ``REPORT_WORDS``."""

    def __init__(self, word: str) -> None:
        super().__init__(word)
        self.word = word


def claim_file(cwd: str | None, issue: int, name: str) -> tuple[str, Path | None, int]:
    """``(status, path, size)`` of ``<cwd>/.dev/issues/<issue>/<name>``, by ``lstat`` only.

    ``status`` is ``ok`` for a regular file, ``missing`` when nothing is there (or the
    ``cwd`` is unknown or not absolute), and ``unreadable`` for a symlink, a non-regular
    file or a folder on the way that is not a real directory. No file is opened.
    """
    if not cwd or not os.path.isabs(cwd):
        return "missing", None, 0
    path = Path(cwd)
    try:
        for part in (".dev", "issues", str(issue)):
            path = path / part
            if not stat.S_ISDIR(os.lstat(path).st_mode):
                return "unreadable", None, 0
        path = path / name
        info = os.lstat(path)
    except (FileNotFoundError, NotADirectoryError):
        return "missing", None, 0
    except OSError:
        return "unreadable", None, 0
    if not stat.S_ISREG(info.st_mode):
        return "unreadable", None, 0
    return "ok", path, info.st_size


def _read_next_steps(cwd: str | None, issue: int) -> str | None:
    """The text of ``next-steps.md``; ``None`` when there is none to read."""
    status, path, size = claim_file(cwd, issue, "next-steps.md")
    if status == "missing":
        return None
    if status != "ok" or path is None or size > stage_steps.MAX_BYTES:
        raise _Report(STEPS_UNREADABLE)
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
        try:
            data = os.read(fd, stage_steps.MAX_BYTES + 1)
        finally:
            os.close(fd)
        if len(data) > stage_steps.MAX_BYTES:
            raise _Report(STEPS_UNREADABLE)
        return data.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        raise _Report(STEPS_UNREADABLE) from None


def _declared(text: str) -> tuple[str | None, str | None]:
    """``stage_steps.declared``, kept only when each value is in its closed set."""
    stage, level = stage_steps.declared(text)
    if stage is not None and stage not in stage_steps.STAGES:
        raise _Report(LEVEL_UNKNOWN)
    if level is not None and level not in stage_steps.LEVELS:
        raise _Report(LEVEL_UNKNOWN)
    return stage, level


def _resolve(
    entry: record.Entry, kept: dict[str, str]
) -> tuple[tuple[str, str | None], str]:
    """``((level, stage), source)`` in the contract order: entry, kept line, next-steps."""
    n = entry.issue
    if entry.launch_prompt is not None:
        parsed = launch.parse_prompt(entry.launch_prompt)
        if parsed is None:
            raise _Report(PROMPT_INVALID)
        return parsed, SOURCE_ENTRY
    line = launch.parse_prompt(kept.get(str(n)))
    if line is not None:  # a kept line that does not parse is skipped
        text = _read_next_steps(entry.launch_cwd, n)
        if text is not None:
            stage, level = _declared(text)
            if (level is not None and level != line[0]) or (
                stage is not None and line[1] is not None and stage != line[1]
            ):
                raise _Report(LEVEL_CONFLICT)
        return line, SOURCE_KEPT_LINE
    text = _read_next_steps(entry.launch_cwd, n)
    if text is None:
        raise _Report(LEVEL_UNKNOWN)
    stage, level = _declared(text)
    if level is None or (level == "none" and stage is None):
        raise _Report(LEVEL_UNKNOWN)
    return (level, stage), SOURCE_NEXT_STEPS


def _claim_files_mtime_ns(cwd: str | None, issue: int) -> tuple[int, ...] | None:
    """``st_mtime_ns`` of each claim file of ``<cwd>/.dev/issues/<issue>``; ``None`` if any is not one.

    Each folder on the way is opened without following links, from the descriptor of the
    one before, and every claim file is read with ``stat`` relative to that one opened
    issue folder, without following a link. No path is looked up twice, so a link or a
    folder swapped in after any check cannot change which entry is read, and both files
    always come from the same folder: the type and the time of a file come from one call.
    """
    if not cwd or not os.path.isabs(cwd):
        return None
    fd = -1
    try:
        fd = os.open(cwd, os.O_RDONLY | os.O_DIRECTORY)
        for part in (".dev", "issues", str(issue)):
            below = os.open(
                part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd
            )
            os.close(fd)
            fd = below
        times = []
        for name in _CLAIM_FILES:
            info = os.stat(name, dir_fd=fd, follow_symlinks=False)
            if not stat.S_ISREG(info.st_mode):
                return None
            times.append(info.st_mtime_ns)
    except OSError:
        return None
    finally:
        if fd >= 0:
            os.close(fd)
    return tuple(times)


def _claimed_again(cwd: str | None, issue: int, created_at: str) -> bool:
    """Rule D1: both claim files are newer than ``created_at`` plus one second (strictly).

    ``False`` when a file is not a regular file there, when a folder on the way is a link,
    when a read fails or when ``created_at`` is no date: the claim then stays ``adopted``.
    """
    try:
        cutoff = (
            calendar.timegm(time.strptime(created_at, "%Y-%m-%dT%H:%M:%SZ")) + 1
        ) * 10**9
    except (ValueError, OverflowError):
        return False
    times = _claim_files_mtime_ns(cwd, issue)
    return times is not None and all(t > cutoff for t in times)


def _classify(
    entry: record.Entry, kept: dict[str, str], approvals_dir: Path
) -> tuple[str, dict[str, Any]]:
    """``(kind, row)``: ``unadopted``, ``adopted`` or ``governed``; a ``_Report`` otherwise."""
    n = entry.issue
    (level, stage), source = _resolve(entry, kept)
    claimed_at = predicates.format_utc(entry.updated_at)
    if level != "none":
        return "governed", {
            "issue": n,
            "level": level,
            "claimed_at": claimed_at,
            "level_source": source,
        }
    if stage == "implement":
        raise _Report(STAGE_NO_BRIEF)
    if stage not in BRIEF_STAGES:
        raise _Report(LEVEL_UNKNOWN)
    try:
        row = approval_record.adopt_show(approvals_dir, n, stage)
    except approval_record.ApprovalError as exc:
        if exc.reason == "no-row":
            ready = all(
                claim_file(entry.launch_cwd, n, name)[0] == "ok"
                for name in _CLAIM_FILES
            )
            return "unadopted", {
                "issue": n,
                "stage": stage,
                "approval_event_id": entry.approval_event_id,
                "claimed_at": claimed_at,
                "level_source": source,
                "ready": ready,
            }
        # a bad stage word cannot reach here (the stage is closed); any other refusal
        # means the row cannot be read, which is never read as absent
        raise _Report(
            LEVEL_UNKNOWN if exc.reason == "bad-stage" else ROW_INVALID
        ) from None
    except OSError:
        raise _Report(ROW_INVALID) from None
    if row["state"] == "settled" and _claimed_again(
        entry.launch_cwd, n, row["created_at"]
    ):
        return "unadopted", {
            "issue": n,
            "stage": stage,
            "approval_event_id": entry.approval_event_id,
            "claimed_at": claimed_at,
            "level_source": source,
            "ready": True,
        }
    return "adopted", {
        "issue": n,
        "stage": stage,
        "state": row["state"],
        "updated_at": row["updated_at"],
        "claimed_at": claimed_at,
        "level_source": source,
    }


def claim_origin(entry: record.Entry | None, claim_started_at: datetime) -> str:
    """'watcher' only with positive proof that the watcher launched this claim."""
    if entry is None or entry.last_reason == "spawn_error":
        return "manual"
    # A claim session starts right after its launch, so an older attempt proves nothing.
    # retry_at is also written when no retry was sent, so it counts only with these.
    launches = [entry.pending_at]
    if entry.last_reason in record.RETRY_SENT_REASONS:
        launches.append(entry.retry_at)
    if not any(
        sent is not None
        and sent - record.RETRY_ID_FUTURE_SLACK
        <= claim_started_at
        <= sent + record.LEASE
        for sent in launches
    ):
        return "manual"
    if entry.state in ("pending", "launched", "unknown", "abandoned"):
        return "watcher"
    if (
        entry.state == "claimed"
        and entry.launches == 1
        and entry.updated_at >= claim_started_at
    ):
        return "watcher"
    return "manual"


def claims(
    doc: record.StoreDoc, state_dir: Path, approvals_dir: Path
) -> dict[str, list[dict[str, Any]]]:
    """Sort every ``claimed`` entry into ``unadopted``, ``adopted``, ``governed`` or ``report``.

    Entries in any other state are not listed. A ``claimed`` entry the watcher never
    launched (``launches`` 0 and no ``pending_at``) is a ``report`` row with
    ``manual-claim`` (issue 985); an entry rebuilt from a compact row has a
    ``pending_at``. Trouble with one entry becomes one ``report`` row and never stops
    the listing. Every list is sorted by issue.
    """
    kept = cycle.read_prompts(state_dir)
    out: dict[str, list[dict[str, Any]]] = {
        "unadopted": [],
        "adopted": [],
        "governed": [],
        "report": [],
    }
    for n in sorted(doc.entries):
        entry = doc.entries[n]
        if entry.state != "claimed":
            continue
        if entry.launches == 0 and entry.pending_at is None:
            out["report"].append({"issue": n, "word": MANUAL_CLAIM})
            continue
        try:
            kind, row = _classify(entry, kept, approvals_dir)
        except _Report as report:
            out["report"].append({"issue": n, "word": report.word})
        except Exception:  # one bad entry must not abort the listing
            out["report"].append({"issue": n, "word": LEVEL_UNKNOWN})
        else:
            out[kind].append(row)
    return out


REFUSAL_WORDS = (
    "approvals-dir-missing",
    "worktrees-root-missing",
    "store_missing",
    "store_invalid",
)
"""The closed words of a refusal: the listing as a whole cannot be trusted."""

RESULT_KINDS = ("result", "stage")
"""``result.md`` and ``stage.md``: the two files a worker leaves for the coordinator."""

MAX_NAMES = 500
"""The most names read from one ``.dev/issues`` folder; the rest is not scanned."""

_ISSUE_NAME = re.compile(r"[1-9][0-9]{0,8}")


class Refused(Exception):
    """The listing is untrustworthy as a whole; ``word`` is one of ``REFUSAL_WORDS``."""

    def __init__(self, word: str) -> None:
        super().__init__(word)
        self.word = word


def _real_dir(path: Path) -> bool:
    """True for a real directory: a symlink (even to a directory) is not one."""
    try:
        return stat.S_ISDIR(os.lstat(path).st_mode)
    except OSError:
        return False


def _path_has_symlink(path: Path) -> bool:
    """True when any component of the absolute ``path``, its ancestors included, is a symlink.

    A component that cannot be read counts as a symlink, so the path is refused.
    """
    current = Path(path.anchor)
    for part in path.parts[1:]:
        current = current / part
        try:
            if stat.S_ISLNK(os.lstat(current).st_mode):
                return True
        except OSError:
            return True
    return False


def _scan_worktree(
    child: Path, claimed: frozenset[int]
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], frozenset[int]]:
    """The ``result.md`` and ``stage.md`` rows of one worktree, its too-large row, and the
    claimed issue numbers whose folders were skipped because the folder was too large.

    Directory listings and ``lstat`` only: no file is opened. Every component on the
    way (``.dev``, ``issues``, the issue folder) must be a real directory.
    """
    issues = child / ".dev" / "issues"
    if not (_real_dir(child / ".dev") and _real_dir(issues)):
        return [], [], frozenset()
    try:
        names = sorted(os.listdir(issues))
    except OSError:
        return [], [], frozenset()
    too_large: list[dict[str, Any]] = []
    skipped: frozenset[int] = frozenset()
    if len(names) > MAX_NAMES:
        # names are only compared here, never opened: a skipped claimed issue may hold a copy
        skipped = frozenset(
            int(n)
            for n in names[MAX_NAMES:]
            if _ISSUE_NAME.fullmatch(n) and int(n) in claimed
        )
        names = names[:MAX_NAMES]
        too_large.append({"worktree": str(child), "word": WORKTREE_TOO_LARGE})
    rows: list[dict[str, Any]] = []
    for name in names:
        if not _ISSUE_NAME.fullmatch(name) or int(name) not in claimed:
            continue
        folder = issues / name
        if not _real_dir(folder):
            continue
        for kind in RESULT_KINDS:
            try:
                info = os.lstat(folder / f"{kind}.md")
            except OSError:
                continue
            if stat.S_ISREG(info.st_mode):
                rows.append(
                    {
                        "issue": int(name),
                        "kind": kind,
                        "worktree": str(child),
                        "size": info.st_size,
                    }
                )
    return rows, too_large, skipped


def scan_files(
    worktrees_root: Path, claimed: frozenset[int]
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """``(files, report)``: every ``result.md`` or ``stage.md`` of a claimed issue.

    Only the immediate children of ``worktrees_root`` that are real directories are
    looked at; a symlinked child, a worktree outside the root and issue numbers with no
    claimed entry are never listed. ``result.done`` and ``stage.done`` are other names and
    never match.

    ``copies`` is the number of worktrees that hold the same (issue, kind), plus one for
    each too-large worktree whose folder for that issue was skipped (it may hold a copy
    that was not looked at). A truncated scan therefore can never make a duplicate read
    as one copy: any row it might have hidden has ``copies`` above 1, and the coordinator
    reports such a row and acts on none of them.
    """
    root = Path(os.path.abspath(worktrees_root))
    files: list[dict[str, Any]] = []
    report: list[dict[str, Any]] = []
    unscanned: Counter[int] = Counter()
    try:
        names = sorted(os.listdir(root))
    except OSError:
        raise Refused("worktrees-root-missing") from None
    for name in names:
        child = root / name
        if not _real_dir(child):
            continue
        rows, too_large, skipped = _scan_worktree(child, claimed)
        files.extend(rows)
        report.extend(too_large)
        unscanned.update(skipped)
    copies = Counter((row["issue"], row["kind"]) for row in files)
    for row in files:
        row["copies"] = copies[(row["issue"], row["kind"])] + unscanned[row["issue"]]
    files.sort(key=lambda r: (r["issue"], r["kind"], r["worktree"]))
    return files, report


def _report_key(row: dict[str, Any]) -> tuple[int, str, str]:
    return row.get("issue", 0), row["word"], row.get("worktree", "")


_WORK_STARTED = ("pending", "launched", "claimed")


def _cancelled_rows(
    doc: record.StoreDoc, state_dir: Path, now: datetime
) -> list[dict[str, Any]]:
    """One ``report`` row per cancelled approval the watcher noted (issue 775).

    A note is left out only when the store holds an entry for that issue in state
    ``pending``, ``launched`` or ``claimed`` whose approval id is greater than the
    note's: the ids are approval times in whole seconds, so a greater id means work
    was started on a newer approval. An equal id, a smaller id or no id keeps the row.
    The three values are checked integers and a re-formatted time; ``last_seen`` is not
    returned. A notes file that cannot be read adds no row and refuses nothing.
    """
    try:
        notes = notice.read_cancelled(state_dir, now)
    except Exception:  # noqa: BLE001 - the listing never fails on the notes file
        return []
    rows: list[dict[str, Any]] = []
    for note in notes:
        held = doc.entries.get(note.issue)
        if (
            held is not None
            and held.state in _WORK_STARTED
            and held.approval_event_id is not None
            and held.approval_event_id > note.approval_event_id
        ):
            continue
        rows.append(
            {
                "issue": note.issue,
                "word": APPROVAL_CANCELLED,
                "approval_event_id": note.approval_event_id,
                "noted_at": predicates.format_utc(note.noted_at),
            }
        )
    return rows


def build(
    state_dir: Path,
    approvals_dir: Path,
    worktrees_root: Path,
    include_all: bool = False,
    now: datetime | None = None,
) -> dict[str, Any]:
    """The whole ``sc-pending-list/v1`` object; ``repo`` is left to the caller.

    ``Refused`` (a closed word) when the approvals directory is missing or a symlink, when
    the worktrees root is missing, is not a directory, has a ``..`` component or has a
    symlink anywhere on its path (ancestors included), or when ``dispatch.json`` is
    missing or invalid. The check of the approvals directory comes first because a
    missing one would read every claim as unadopted. ``dispatch.json`` is read once and
    never saved. With ``include_all`` the ``adopted`` and ``governed`` rows are listed
    too; otherwise they are only counted. The ``report`` rows also name the approvals the
    watcher found cancelled (``approval-cancelled``); ``now`` (default: the current UTC
    time) decides which of those notes are still kept.
    """
    if not _real_dir(Path(approvals_dir)):
        raise Refused("approvals-dir-missing")
    root = Path(worktrees_root)
    if (
        ".." in root.parts
        or _path_has_symlink(Path(os.path.abspath(root)))
        or not _real_dir(root)
    ):
        raise Refused("worktrees-root-missing")
    try:
        doc = record.FileStore(Path(state_dir)).load()
    except record.StoreError as exc:
        raise Refused(
            "store_missing" if exc.reason == "store_missing" else "store_invalid"
        ) from None
    # W13 stage 2: a compact row is listed as the claim it stands for
    doc = record.expand_completed(doc)
    found = claims(doc, Path(state_dir), Path(approvals_dir))
    claimed = frozenset(n for n, e in doc.entries.items() if e.state == "claimed")
    files, too_large = scan_files(Path(worktrees_root), claimed)
    cancelled = _cancelled_rows(
        doc, Path(state_dir), datetime.now(timezone.utc) if now is None else now
    )
    report = sorted([*found["report"], *too_large, *cancelled], key=_report_key)
    out: dict[str, Any] = {
        "schema": SCHEMA,
        "unadopted": found["unadopted"],
        "report": report,
        "files": files,
        "counts": {
            "claimed": len(claimed),
            "unadopted": len(found["unadopted"]),
            "adopted": len(found["adopted"]),
            "governed": len(found["governed"]),
            "report": len(report),
            "files": len(files),
        },
    }
    if include_all:
        out["adopted"] = found["adopted"]
        out["governed"] = found["governed"]
    return out
