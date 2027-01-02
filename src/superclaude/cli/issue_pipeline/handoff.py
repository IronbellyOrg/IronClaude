"""The handoff record: model and read side (issue 949, plan Task 1).

After a watcher claim at level ``worktree``, ``full`` or ``full-submit`` the claim
agent writes one durable JSON record per attempt, ``<issue folder>/handoff/<handoff_id>.json``
(mode 0600 in a folder of mode 0700), and ends. The project's coordinator reads it
and starts the only work agent. This module holds the closed vocabulary, the
validator and ``read_all``; the write paths come in later tasks.

A record has a *setup part* (written once by the claim) and a *progress part*
(changed only through a revision-checked mark). Nothing here keeps or prints
free text from a record: every stored value matches a fixed pattern or a closed
list, and a refusal carries only a closed ``reason``.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import uuid
from pathlib import Path
from typing import Any

from . import start_mark
from .approval_record import (
    HASH_PATTERN,
    ID_PATTERN,
    STAGE_PATTERN,
    TIME_PATTERN,
    ApprovalError,
    FileGuard,
    fsync_dir,
    has_unsettled_row,
    init_dir,
    utc_now,
)

SCHEMA = "sc-handoff/v1"
HANDOFF_DIR = "handoff"
# The reason of the ``blocked`` record of a claim the watcher did not make (issue 985):
# only the person's hand launch may start it.
MANUAL_CLAIM = "manual-claim"
# The ``error_code`` with which a person closes a ``ready`` record still ``handed-off``.
PERSON_SETTLED = "person-settled"
# Files of the claim's issue folder that the hand launch writes.
WORKTREE_RECORD = "worktree.json"
SAVED_LAUNCH = "launch-result.json"
LEVELS = ("worktree", "full", "full-submit")
STATES = (
    "handed-off",
    "start-reserved",
    "coordinator-agent-started",
    "cleaned-up",
    "settled",
)
OUTCOMES = ("ready", "blocked", "failed")
CLEANUP_CLAIMS = ("pending", "retired", "already_gone", "blocked")
CLEANUP_REASONS = ("claim-handle-unknown", "claim-not-idle", "own-terminal")
# State of the archive backup of the worker's evidence spool. The key is optional:
# a cleanup record without it stays valid and means ``pending``.
CLEANUP_BACKUPS = ("verified", "pending", "failed", "local-only")
ERROR_CODES = (
    "malformed-record",
    "input-hash-mismatch",
    "not-ready",
    "level-mismatch",
    "approval-mismatch",
    "submit-not-authorized",
    "foreign-agent",
    "enforcement-absent",
    "uncertain-launch",
    "already-started",
    PERSON_SETTLED,
)
WORKTREE_STATUSES = ("created", "reused", "none")
FIRST_TABS = ("closed", "left", "unknown")
INPUT_NAMES = ("launch-prompt.md", "next-steps.md", "issue-summary.md")

SETUP_KEYS = (
    "schema",
    "handoff_id",
    "repo",
    "issue",
    "stage",
    "level",
    "worktree_path",
    "worktree_key",
    "branch",
    "claim",
    "inputs",
    "worktree",
    "outcome",
    "reason",
    "created_at",
)
PROGRESS_KEYS = (
    "state",
    "revision",
    "approval_event_id",
    "cleanup",
    "execution",
    "coordinator_id",
    "updated_at",
    "error_code",
)
RECORD_KEYS = frozenset((*SETUP_KEYS, *PROGRESS_KEYS, "handoff_sha256"))

_REPO = re.compile(
    r"(?!\.\.?/)[A-Za-z0-9_.-]{1,100}/(?!\.\.?(?![A-Za-z0-9_.-]))[A-Za-z0-9_.-]{1,100}"
)
_CODE = re.compile(r"[a-z][a-z0-9-]{0,63}")
_WARNING = re.compile(r"W-[A-Z0-9][A-Z0-9-]{0,60}")
_NONCE = re.compile(r"[0-9a-f]{32}")
_CLAIM_KEYS = frozenset({"operation_id", "session_id", "terminal", "started_at"})
_WORKTREE_KEYS = frozenset({"status", "first_tab", "warnings"})
_INPUT_KEYS = frozenset({"path", "sha256"})
_CLEANUP_KEYS = frozenset({"claim", "reason", "by", "at"})
_EXECUTION_KEYS = frozenset(
    {"start_intent_id", "nonce", "dispatch_id", "run_id", "terminal"}
)


class HandoffError(ApprovalError):
    """A closed refusal; ``reason`` never holds record text."""


def handoff_id(
    repo: str, issue: int, stage: str, match_key: str | None, claim_started_at: str
) -> str:
    """First 32 hex characters of SHA-256 over ``repo|issue|stage|match_key|claim_started_at``."""
    raw = f"{repo}|{issue}|{stage}|{match_key or ''}|{claim_started_at}"
    return hashlib.sha256(raw.encode()).hexdigest()[:32]


def setup_part(doc: dict[str, Any]) -> dict[str, Any]:
    return {k: doc[k] for k in SETUP_KEYS}


def setup_hash(doc: dict[str, Any]) -> str:
    """SHA-256 over the canonical JSON of the setup part (the partition check)."""
    text = json.dumps(
        setup_part(doc), sort_keys=True, separators=(",", ":"), ensure_ascii=True
    )
    return hashlib.sha256(text.encode()).hexdigest()


def _ok(pattern: re.Pattern[str], value: object) -> bool:
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def _opt(pattern: re.Pattern[str], value: object) -> bool:
    return value is None or _ok(pattern, value)


def _text(value: object, limit: int) -> bool:
    """A bounded one-line string with no control characters."""
    return (
        isinstance(value, str)
        and 0 < len(value) <= limit
        and all(32 <= ord(c) != 127 for c in value)
    )


def _need(ok: bool, reason: str) -> None:
    if not ok:
        raise HandoffError(reason)


def _validate_setup(doc: dict[str, Any]) -> None:
    _need(doc.get("schema") == SCHEMA, "bad-schema")
    repo, issue, stage = doc["repo"], doc["issue"], doc["stage"]
    _need(_ok(_REPO, repo), "bad-repo")
    _need(type(issue) is int and issue >= 1, "bad-issue")
    _need(_ok(STAGE_PATTERN, stage), "bad-stage")
    _need(doc["level"] in LEVELS, "bad-level")
    _need(doc["outcome"] in OUTCOMES, "bad-outcome")
    ready = doc["outcome"] == "ready"
    reason = doc["reason"]
    _need(_opt(_CODE, reason) and (ready or reason is not None), "bad-reason")

    path, key, branch = doc["worktree_path"], doc["worktree_key"], doc["branch"]
    if ready:
        _need(_text(path, 1024) and os.path.isabs(path), "bad-worktree-path")
        _need(_text(branch, 255), "bad-branch")
    else:
        _need(
            path is None or (_text(path, 1024) and os.path.isabs(path)),
            "bad-worktree-path",
        )
        _need(branch is None or _text(branch, 255), "bad-branch")
    _need(key is None or _text(key, 512), "bad-worktree-key")

    claim = doc["claim"]
    _need(isinstance(claim, dict) and set(claim) == _CLAIM_KEYS, "bad-claim")
    _need(
        _opt(ID_PATTERN, claim["operation_id"])
        and _opt(ID_PATTERN, claim["session_id"])
        and _opt(ID_PATTERN, claim["terminal"])
        and _ok(TIME_PATTERN, claim["started_at"]),
        "bad-claim",
    )

    inputs = doc["inputs"]
    _need(isinstance(inputs, dict) and set(inputs) == set(INPUT_NAMES), "bad-inputs")
    for entry in inputs.values():
        _need(isinstance(entry, dict) and set(entry) == _INPUT_KEYS, "bad-inputs")
        _need(
            _text(entry["path"], 1024) and _ok(HASH_PATTERN, entry["sha256"]),
            "bad-inputs",
        )

    wt = doc["worktree"]
    _need(isinstance(wt, dict) and set(wt) == _WORKTREE_KEYS, "bad-worktree")
    warnings = wt["warnings"]
    _need(
        wt["status"] in WORKTREE_STATUSES
        and wt["first_tab"] in FIRST_TABS
        and isinstance(warnings, list)
        and len(warnings) <= 16
        and all(_ok(_WARNING, w) for w in warnings),
        "bad-worktree",
    )
    _need(_ok(TIME_PATTERN, doc["created_at"]), "bad-time")
    _need(
        doc["handoff_id"] == handoff_id(repo, issue, stage, key, claim["started_at"]),
        "bad-handoff-id",
    )


def _validate_progress(doc: dict[str, Any]) -> None:
    _need(doc["state"] in STATES, "bad-state")
    rev = doc["revision"]
    _need(type(rev) is int and rev >= 1, "bad-revision")
    _need(_opt(ID_PATTERN, doc["approval_event_id"]), "bad-approval-event")
    cleanup = doc["cleanup"]
    _need(
        isinstance(cleanup, dict) and set(cleanup) - {"backup"} == _CLEANUP_KEYS,
        "bad-cleanup",
    )
    _need(
        cleanup["claim"] in CLEANUP_CLAIMS
        and (cleanup["reason"] is None or cleanup["reason"] in CLEANUP_REASONS)
        and _opt(ID_PATTERN, cleanup["by"])
        and _opt(TIME_PATTERN, cleanup["at"])
        and cleanup.get("backup", "pending") in CLEANUP_BACKUPS,
        "bad-cleanup",
    )
    ex = doc["execution"]
    _need(isinstance(ex, dict) and set(ex) == _EXECUTION_KEYS, "bad-execution")
    _need(
        _opt(_NONCE, ex["nonce"])
        and all(
            _opt(ID_PATTERN, ex[k])
            for k in ("start_intent_id", "dispatch_id", "run_id", "terminal")
        ),
        "bad-execution",
    )
    _need(_opt(ID_PATTERN, doc["coordinator_id"]), "bad-coordinator")
    _need(_ok(TIME_PATTERN, doc["updated_at"]), "bad-time")
    _need(
        doc["error_code"] is None or doc["error_code"] in ERROR_CODES, "bad-error-code"
    )


def validate_record(doc: object) -> dict[str, Any]:
    """Return ``doc`` when it is exactly a valid record; else raise ``HandoffError``."""
    if not isinstance(doc, dict) or set(doc) != RECORD_KEYS:
        raise HandoffError("bad-record")
    _need(_ok(HASH_PATTERN, doc["handoff_sha256"]), "bad-record")
    try:
        _validate_setup(doc)
        _validate_progress(doc)
    except (TypeError, KeyError, AttributeError):
        raise HandoffError("bad-record") from None
    return doc


def read_one(path: Path) -> dict[str, Any]:
    """Read and validate one record file; the file name must be its ``handoff_id``."""
    try:
        st = os.lstat(path)
    except OSError:
        raise HandoffError("record-unreadable") from None
    if not stat.S_ISREG(st.st_mode):
        raise HandoffError("record-not-regular")
    if stat.S_IMODE(st.st_mode) & ~0o600:
        raise HandoffError("record-mode")
    try:
        doc = json.loads(path.read_bytes())
    except (OSError, ValueError):
        raise HandoffError("record-malformed") from None
    validate_record(doc)
    if path.stem != doc["handoff_id"]:
        raise HandoffError("bad-handoff-id")
    return doc


def read_all(issue_dir: str | Path) -> list[dict[str, Any]]:
    """Every validated record of ``<issue_dir>/handoff/*.json``, oldest name first.

    ``lock``, ``*.start-intent``, temp files and ``by-dispatch/`` are not records.
    A bad record is refused, never treated as absent.
    """
    base = Path(issue_dir)
    folder = base / HANDOFF_DIR
    if base.is_symlink() or folder.is_symlink():
        raise HandoffError("symlink-parent")
    if not folder.exists():
        return []
    if not folder.is_dir():
        raise HandoffError("bad-dir")
    records = []
    for name in sorted(os.listdir(folder)):
        if name.endswith(".json"):
            records.append(read_one(folder / name))
    return records


def _publish_no_replace(dir_fd: int, name: str, data: bytes, mode: int) -> bool:
    """Write ``data`` as ``name`` only if no entry has that name; False when it exists.

    Own copy of ``publish_no_replace`` in the skill's ``orca_worktree.py`` (a
    standalone script that package code cannot import): private temp file, fsync,
    hard link to the final name, so a reader never sees a partial file.
    """
    tmp = f".{name}.{uuid.uuid4().hex}"
    fd = os.open(
        tmp,
        os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
        0o600,
        dir_fd=dir_fd,
    )
    try:
        try:
            view = memoryview(data)
            while view:
                view = view[os.write(fd, view) :]
            os.fchmod(fd, mode)
            os.fsync(fd)
        finally:
            os.close(fd)
        try:
            os.link(
                tmp, name, src_dir_fd=dir_fd, dst_dir_fd=dir_fd, follow_symlinks=False
            )
        except FileExistsError:
            return False
        return True
    finally:
        os.unlink(tmp, dir_fd=dir_fd)
        os.fsync(dir_fd)


def _publish(folder: Path, name: str, data: bytes) -> bool:
    dir_fd = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        return _publish_no_replace(dir_fd, name, data, 0o600)
    finally:
        os.close(dir_fd)


_NULLABLE = ("worktree_path", "worktree_key", "branch", "reason")
_FIELD_KEYS = frozenset(SETUP_KEYS) - {"schema", "handoff_id"}


def _result(
    status: str, doc: dict[str, Any] | None, reason: str | None, hid: str | None
) -> dict[str, Any]:
    return {
        "status": status,
        "state": doc["state"] if doc else None,
        "revision": doc["revision"] if doc else None,
        "reason": reason,
        "handoff_id": hid,
    }


def _new_record(fields: dict[str, Any]) -> dict[str, Any]:
    unknown = set(fields) - _FIELD_KEYS - {"created_at"}
    _need(not unknown, "bad-fields")
    doc: dict[str, Any] = {k: fields.get(k) for k in _NULLABLE}
    try:
        for k in ("repo", "issue", "stage", "level", "claim", "inputs", "worktree"):
            doc[k] = fields[k]
        doc["outcome"] = fields["outcome"]
        claim = fields["claim"]
        now = utc_now()
        doc["schema"] = SCHEMA
        doc["created_at"] = fields.get("created_at") or now
        doc["handoff_id"] = handoff_id(
            doc["repo"],
            doc["issue"],
            doc["stage"],
            doc["worktree_key"],
            claim["started_at"],
        )
    except (KeyError, TypeError):
        raise HandoffError("bad-record") from None
    doc.update(
        state="handed-off",
        revision=1,
        approval_event_id=None,
        cleanup={"claim": "pending", "reason": None, "by": None, "at": None},
        execution={k: None for k in _EXECUTION_KEYS},
        coordinator_id=None,
        updated_at=now,
        error_code=None,
    )
    doc["handoff_sha256"] = setup_hash(doc)
    return validate_record(doc)


def _same_or_collision(
    old: dict[str, Any], new: dict[str, Any], hid: str
) -> dict[str, Any]:
    """``already`` when the stored record has the new one's whole setup part.

    Only ``created_at`` may differ between an identical retry and the stored record.
    """

    def shape(d: dict[str, Any]) -> dict[str, Any]:
        out = setup_part(d)
        out.pop("created_at")
        out["inputs"] = {
            k: (v.get("path"), v.get("sha256")) for k, v in sorted(d["inputs"].items())
        }
        return out

    if shape(old) != shape(new):
        return _result("blocked", None, "handoff-id-collision", hid)
    return _result("already", old, None, hid)


def create(issue_dir: str | Path, fields: dict[str, Any]) -> dict[str, Any]:
    """Publish a new ``handed-off`` record, never replacing a file.

    Order of checks, under the folder lock: an identical ``handoff_id`` with the
    same setup part (all of it except ``created_at``, so each input is compared
    by its path and its hash, and the claim by its session and terminal) is
    ``already``; with any other difference it is ``blocked``,
    ``handoff-id-collision``, and nothing is written. Any other record of the
    issue that is not ``settled`` is ``blocked`` (rule L, ``handoff-open``); else
    the record is written.
    """
    doc = _new_record(fields)
    hid = doc["handoff_id"]
    base = Path(issue_dir)
    if base.is_symlink():
        raise HandoffError("symlink-parent")
    folder = base / HANDOFF_DIR
    init_dir(folder)
    with FileGuard(folder):
        if os.path.lexists(folder / f"{hid}.json"):
            return _same_or_collision(read_one(folder / f"{hid}.json"), doc, hid)
        if any(r["state"] != "settled" for r in read_all(base)):
            return _result("blocked", None, "handoff-open", hid)
        data = json.dumps(doc, sort_keys=True, indent=2).encode() + b"\n"
        try:
            written = _publish(folder, f"{hid}.json", data)
        except OSError:
            return _result("failed", None, "write-failed", hid)
        if not written:
            return _same_or_collision(read_one(folder / f"{hid}.json"), doc, hid)
        return _result("written", doc, None, hid)


def open_claim_start(
    issue_dir: str | Path,
    same: dict[str, Any],
    session_id: str | None,
    terminal: str | None,
) -> str | None:
    """The claim start of the open record a retry of this failed claim made, or None.

    A claim that failed or was blocked may have no start time. A retry reuses the
    one of the unsettled record with the same ``same`` fields and claimer, so it
    keeps one id; after that record is settled a new failure gets its own. A
    ``manual-claim`` record is a rewritten ``ready`` claim, so it is never reused.
    """
    for record in read_all(issue_dir):
        claim = record["claim"]
        if (
            record["state"] != "settled"
            and record["outcome"] != "ready"
            and record["reason"] != MANUAL_CLAIM
            and all(record[key] == value for key, value in same.items())
            and (claim["session_id"], claim["terminal"]) == (session_id, terminal)
        ):
            return claim["started_at"]
    return None


# ---- mark: revision-checked progress writes (plan Task 3) ----

_HID = re.compile(r"[0-9a-f]{32}")
_FORWARD = {
    "handed-off": "start-reserved",
    "start-reserved": "coordinator-agent-started",
    "coordinator-agent-started": "cleaned-up",
    "cleaned-up": "settled",
}
# Execution keys are written only together with the move that the design ties to them.
_EXEC_WITH = {
    "execution.nonce": "start-reserved",
    "execution.start_intent_id": "start-reserved",
    "execution.dispatch_id": "coordinator-agent-started",
    "execution.run_id": "coordinator-agent-started",
    "execution.terminal": "coordinator-agent-started",
}
_PLAIN_SETS = (
    "approval_event_id",
    "coordinator_id",
    "error_code",
    "cleanup.claim",
    "cleanup.reason",
    "cleanup.by",
    "cleanup.at",
    "cleanup.backup",
)
SET_KEYS = frozenset((*_PLAIN_SETS, *_EXEC_WITH))
# A closed record takes no further coordinator write; ``cleanup.backup`` stays writable.
_FROZEN_WHEN_SETTLED = frozenset(
    {
        "approval_event_id",
        "coordinator_id",
        "cleanup.claim",
        "cleanup.reason",
        "cleanup.by",
        "cleanup.at",
    }
)


def _check_move(doc: dict[str, Any], to_state: str, sets: dict[str, Any]) -> None:
    """Refuse a move the state machine does not allow; never a backward one."""
    cur = doc["state"]
    _need(to_state in STATES, "bad-state")
    if to_state == cur:
        _need(bool(sets), "no-change")
        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
        return
    if cur == "handed-off" and to_state == "settled":
        _need(
            doc["outcome"] != "ready" or sets.get("error_code") == PERSON_SETTLED,
            "settle-not-allowed",
        )
        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
        return
    _need(STATES.index(to_state) > STATES.index(cur), "backward-move")
    _need(_FORWARD[cur] == to_state, "skipped-state")
    for key in sets:
        _need(_EXEC_WITH.get(key, to_state) == to_state, "execution-key-misplaced")


def _apply_sets(doc: dict[str, Any], sets: dict[str, Any]) -> dict[str, Any]:
    new = json.loads(json.dumps(doc))
    for key, value in sets.items():
        _need(value is not None or key == "error_code", "bad-set-value")
        head, _, leaf = key.partition(".")
        if leaf:
            new[head][leaf] = value
        else:
            new[head] = value
    return new


def _rewrite(folder: Path, name: str, doc: dict[str, Any]) -> None:
    """Replace ``name`` with ``doc`` (mode 0600): temp file, fsync, rename, fsync dir."""
    data = json.dumps(doc, sort_keys=True, indent=2).encode() + b"\n"
    tmp = folder / f".{name}.{uuid.uuid4().hex}"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, folder / name)
    except BaseException:
        if os.path.lexists(tmp):
            os.unlink(tmp)
        raise
    fsync_dir(folder)


# ---- start intent and by-dispatch pointer (plan Task 4) ----

# Refusal switch for level full-submit. The owner approved amendment A5 on
# 2026-12-03 (issue 771), so it is True; setting it back to False restores the
# `submit-not-authorized` refusal at the start-reserved mark.
SUBMIT_AUTHORIZED = True

INTENT_SUFFIX = ".start-intent"
DISPATCH_DIR = "by-dispatch"


def create_start_intent(issue_dir: str | Path, hid: str) -> bool:
    """Exclusively create ``handoff/<hid>.start-intent``; False when it exists.

    The intent is the one start. The only removal is ``mark`` undoing an intent
    that its own failed reserve made while the record is still not reserved.
    ``mark`` calls it under the folder lock; the create itself is atomic.
    """
    _need(isinstance(hid, str) and _HID.fullmatch(hid) is not None, "bad-handoff-id")
    base = Path(issue_dir)
    folder = base / HANDOFF_DIR
    if base.is_symlink() or folder.is_symlink() or not folder.is_dir():
        raise HandoffError("symlink-parent")
    return _publish(folder, f"{hid}{INTENT_SUFFIX}", f"{hid}\n".encode())


def write_dispatch_pointer(issue_dir: str | Path, dispatch_id: str, hid: str) -> str:
    """Write ``handoff/by-dispatch/<dispatch_id>`` holding only ``hid``.

    Returns ``written`` or ``already`` (identical content); a pointer that
    names a different handoff is refused with ``pointer-conflict``.
    """
    _need(
        _ok(ID_PATTERN, dispatch_id) and dispatch_id not in (".", ".."),
        "bad-dispatch-id",
    )
    _need(isinstance(hid, str) and _HID.fullmatch(hid) is not None, "bad-handoff-id")
    base = Path(issue_dir)
    folder = base / HANDOFF_DIR
    if base.is_symlink() or folder.is_symlink() or not folder.is_dir():
        raise HandoffError("symlink-parent")
    sub = folder / DISPATCH_DIR
    if sub.is_symlink() or (sub.exists() and not sub.is_dir()):
        raise HandoffError("bad-dir")
    sub.mkdir(mode=0o700, exist_ok=True)
    os.chmod(sub, 0o700)
    data = f"{hid}\n".encode()
    try:
        if _publish(sub, dispatch_id, data):
            return "written"
        fd = os.open(sub / dispatch_id, os.O_RDONLY | os.O_NOFOLLOW)
        with os.fdopen(fd, "rb") as handle:
            same = handle.read(256) == data
    except OSError:
        raise HandoffError("pointer-unreadable") from None
    _need(same, "pointer-conflict")
    return "already"


# ---- settle rules (issue 985) ----


def _issue_json(issue_dir: Path, name: str) -> dict[str, Any] | None:
    """A JSON object file of the issue folder: ``None`` when absent, ``ValueError``
    when it is there but cannot be read or is not an object."""
    try:
        doc = json.loads((issue_dir / name).read_bytes())
    except FileNotFoundError:
        return None
    except (OSError, ValueError, RecursionError):
        raise ValueError(name) from None
    if not isinstance(doc, dict):
        raise ValueError(name)
    return doc


def _uncertain_launch(issue_dir: Path) -> bool:
    """True when a hand launch of this folder may have started an agent unconfirmed.

    That is a saved failed result with a ``hand_command`` and no ``launch`` entry, or a
    saved result that cannot be read.
    """
    try:
        saved = _issue_json(issue_dir, SAVED_LAUNCH)
    except ValueError:
        return True
    if not saved or saved.get("status") != "failed" or not saved.get("hand_command"):
        return False
    try:
        record = _issue_json(issue_dir, WORKTREE_RECORD)
    except ValueError:
        return True
    return not (record and isinstance(record.get("launch"), dict))


def _settle_mark(doc: dict[str, Any]) -> dict[str, Any] | None:
    """The issue's start mark, after the two refusals that stop every settle."""
    try:
        found = start_mark.read(doc["repo"], doc["issue"])
    except start_mark.MarkInvalid:
        raise HandoffError("start-mark-invalid") from None
    _need(
        not (
            found
            and found["owner"] == "hand"
            and found["handoff_id"] == doc["handoff_id"]
            and found["state"] == "sending"
        ),
        "start-in-flight",
    )
    return found


def _check_backstop(
    issue_dir: Path, doc: dict[str, Any], found: dict[str, Any] | None
) -> None:
    """Refuse a person's close of a ``ready`` record while something may still start it.

    A ``launched`` hand mark ends the question; otherwise any sign of a coordinator
    (a field it writes, a start intent, an unsettled adoption row) refuses. Row 7 takes
    the approvals lock while the handoff lock is held; ``adopt_create`` never takes the
    handoff lock, so the two cannot deadlock.
    """
    _need(not _uncertain_launch(issue_dir), "launch-uncertain")
    if found and found["owner"] == "hand" and found["state"] == "launched":
        return
    cleanup = doc["cleanup"]
    intent = issue_dir / HANDOFF_DIR / f"{doc['handoff_id']}{INTENT_SUFFIX}"
    busy = (
        doc["approval_event_id"] is not None
        or doc["coordinator_id"] is not None
        or cleanup["claim"] != "pending"
        or any(cleanup[key] is not None for key in ("reason", "by", "at"))
        or os.path.lexists(intent)
    )
    if not busy and found and found["owner"] == "coordinator":
        try:
            busy = has_unsettled_row(found["approvals_dir"], doc["issue"])
        except ApprovalError as exc:
            if exc.reason == "lock-held":
                raise
            busy = True
    _need(not busy, "coordinator-active")


def mark(
    issue_dir: str | Path,
    hid: str,
    expect_revision: int,
    to_state: str | None,
    sets: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Change the progress part of one record, under the folder lock.

    A stale ``expect_revision`` is ``conflict`` and writes nothing. ``to_state``
    ``None`` (or the current state) is a same-state write of ``sets`` only. The
    ``sets`` apply together with the move and the preconditions are checked on
    the result. A refusal raises ``HandoffError`` and never moves a state back.

    Every move to ``settled`` first checks the issue's start mark
    (``start-mark-invalid``; ``start-in-flight`` for this record's ``sending`` hand
    mark). A ``ready`` record still ``handed-off`` settles only with
    ``error_code=person-settled`` and passes ``_check_backstop``. A ``settled`` record
    refuses the coordinator's keys with ``already-settled``.
    """
    sets = dict(sets or {})
    _need(isinstance(hid, str) and _HID.fullmatch(hid) is not None, "bad-handoff-id")
    _need(type(expect_revision) is int and expect_revision >= 1, "bad-revision")
    _need(set(sets) <= SET_KEYS, "bad-set-key")
    base = Path(issue_dir)
    if base.is_symlink():
        raise HandoffError("symlink-parent")
    folder = base / HANDOFF_DIR
    name = f"{hid}.json"
    with FileGuard(folder):
        if not os.path.lexists(folder / name):
            raise HandoffError("not-found")
        doc = read_one(folder / name)
        _need(setup_hash(doc) == doc["handoff_sha256"], "partition-mismatch")
        if doc["revision"] != expect_revision:
            return _result("conflict", doc, None, hid)
        target = to_state or doc["state"]
        if doc["state"] == "settled":
            _need(not (set(sets) & _FROZEN_WHEN_SETTLED), "already-settled")
        settling = target == "settled" and doc["state"] != "settled"
        found = _settle_mark(doc) if settling else None
        _check_move(doc, target, sets)
        new = _apply_sets(doc, sets)
        new["state"] = target
        new["revision"] = doc["revision"] + 1
        new["updated_at"] = utc_now()
        if target == "start-reserved":
            _need(new["outcome"] == "ready", "outcome-not-ready")
            _need(
                new["cleanup"]["claim"] in ("retired", "already_gone", "blocked"),
                "cleanup-missing",
            )
            if new["level"] == "full-submit" and not SUBMIT_AUTHORIZED:
                return _result("blocked", doc, "submit-not-authorized", hid)
            if doc["state"] != target:
                _need(
                    bool(
                        new["execution"]["nonce"]
                        and new["execution"]["start_intent_id"]
                    ),
                    "execution-missing",
                )
        if target == "coordinator-agent-started":
            _need(new["execution"]["dispatch_id"] is not None, "dispatch-missing")
        validate_record(new)
        _need(setup_hash(new) == new["handoff_sha256"], "partition-mismatch")
        if settling and doc["state"] == "handed-off" and doc["outcome"] == "ready":
            _check_backstop(base, new, found)
        # Every refusal above ran first, so a refused mark never burns the one start.
        intent = folder / f"{hid}{INTENT_SUFFIX}"
        own_intent = False  # true only for an intent this call is creating
        try:
            if target == "start-reserved" and doc["state"] != target:
                own_intent = not os.path.lexists(intent)
                if not create_start_intent(base, hid):
                    return _result("blocked", doc, "intent-exists", hid)
            elif target == "coordinator-agent-started" and doc["state"] != target:
                write_dispatch_pointer(base, new["execution"]["dispatch_id"], hid)
            _rewrite(folder, name, new)
        except OSError:
            if own_intent:
                _drop_unused_intent(folder, name, intent)
            return _result("failed", doc, "write-failed", hid)
        return _result("written", new, None, hid)


def _drop_unused_intent(folder: Path, name: str, intent: Path) -> None:
    """Remove the intent a failed reserve made, unless the record reached start-reserved.

    Call only under the folder lock. Any doubt (unreadable record, failed
    removal) keeps the intent: a stuck handoff is safer than a second start.
    """
    try:
        if read_one(folder / name)["state"] == "start-reserved":
            return
        os.unlink(intent)
        fsync_dir(folder)
    except (OSError, HandoffError):
        pass


# ---- the hand start: reserve before the send, confirm after it (issue 985) ----


def _earlier_start(issue_dir: Path) -> bool:
    """True when the claim folder shows that a hand launch already sent a start.

    A ``launch`` entry in the worktree record, or a saved launch result that holds a
    ``hand_command``; either file that is there but cannot be read counts too.
    """
    try:
        record = _issue_json(issue_dir, WORKTREE_RECORD)
        saved = _issue_json(issue_dir, SAVED_LAUNCH)
    except ValueError:
        return True
    return bool(
        (record and record.get("launch") is not None)
        or (saved and saved.get("hand_command") is not None)
    )


def reserve_hand_start(
    issue_dir: str | Path, issue: int, hid: str, level: str, worktree_path: str
) -> dict[str, Any]:
    """Create the ``sending`` hand mark; only ``reserved`` allows the one send.

    Under the folder lock: the only record not ``settled`` must be ``hid``, a
    ``handed-off`` manual claim of the same worktree and level (``full`` matches a
    ``full-submit`` record); the issue has no mark; the folder shows no earlier start;
    the repository is registered.
    """
    _need(isinstance(hid, str) and _HID.fullmatch(hid) is not None, "bad-handoff-id")
    base = Path(issue_dir)
    if base.is_symlink():
        raise HandoffError("symlink-parent")
    with FileGuard(base / HANDOFF_DIR):
        records = [r for r in read_all(base) if r["state"] != "settled"]
        doc = records[0] if len(records) == 1 else None
        _need(
            doc is not None
            and doc["handoff_id"] == hid
            and doc["issue"] == issue
            and doc["outcome"] == "blocked"
            and doc["reason"] == MANUAL_CLAIM
            and doc["state"] == "handed-off",
            "record-not-manual-claim",
        )
        _need(
            doc["level"] == level
            or (doc["level"] == "full-submit" and level == "full"),
            "level-mismatch",
        )
        real = os.path.realpath(worktree_path)
        _need(
            doc["worktree_path"] is not None
            and os.path.realpath(doc["worktree_path"]) == real,
            "path-mismatch",
        )
        try:
            _need(start_mark.read(doc["repo"], issue) is None, "start-exists")
            _need(not _earlier_start(base), "earlier-start")
            _need(start_mark.registered(doc["repo"]), "not-registered")
            made = start_mark.hand_mark(doc["repo"], issue, hid, real, utc_now())
            _need(start_mark.create(made), "start-exists")
        except start_mark.MarkInvalid:
            raise HandoffError("start-mark-invalid") from None
    return {"status": "reserved"}


def confirm_hand_start(
    issue_dir: str | Path, issue: int, hid: str, only_if_launched: bool = False
) -> dict[str, Any]:
    """Mark the hand start ``launched``, then settle its record, under one folder lock.

    It checks no send and trusts its caller: only the launch script, after a clear
    success, may call it with ``only_if_launched`` false. With it true a ``sending``
    mark is refused ``start-unconfirmed``. A crash between the two writes leaves a
    ``launched`` mark and an open record, which the next call settles.
    """
    _need(isinstance(hid, str) and _HID.fullmatch(hid) is not None, "bad-handoff-id")
    base = Path(issue_dir)
    if base.is_symlink():
        raise HandoffError("symlink-parent")
    folder = base / HANDOFF_DIR
    name = f"{hid}.json"
    with FileGuard(folder):
        _need(os.path.lexists(folder / name), "not-found")
        doc = read_one(folder / name)
        _need(setup_hash(doc) == doc["handoff_sha256"], "partition-mismatch")
        try:
            found = start_mark.read(doc["repo"], issue)
            _need(
                found is not None
                and found["owner"] == "hand"
                and found["handoff_id"] == hid
                and doc["issue"] == issue,
                "no-mark",
            )
            if found["state"] == "sending":
                _need(not only_if_launched, "start-unconfirmed")
                start_mark.set_launched(doc["repo"], issue, hid)
        except start_mark.MarkInvalid:
            raise HandoffError("start-mark-invalid") from None
        except OSError:
            raise HandoffError("write-failed") from None
        if doc["state"] == "settled":
            return {"status": "already"}
        _check_move(doc, "settled", {})
        new = {
            **doc,
            "state": "settled",
            "revision": doc["revision"] + 1,
            "updated_at": utc_now(),
        }
        validate_record(new)
        try:
            _rewrite(folder, name, new)
        except OSError:
            raise HandoffError("write-failed") from None
    return {"status": "settled"}
