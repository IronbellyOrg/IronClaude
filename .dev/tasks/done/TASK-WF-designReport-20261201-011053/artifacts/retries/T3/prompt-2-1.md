5b6e499c4cadebff73617430c7951d2b2bf7a2b5
Review one task for spec compliance.

Task brief: ## Task 3: Add the handoff mark path with revision check and state transitions

Depends on: Task 2

In `src/superclaude/cli/issue_pipeline/handoff.py` add `mark(issue_dir, handoff_id, expect_revision, to_state, sets)` from source 3.2.2 to 3.2.5. Under `approval_record._Guard` it reads the record, returns `{"status": "conflict"}` and writes nothing when `expect_revision` differs from the record's `revision`, and allows only these moves: the forward transitions `handed-off` to `start-reserved`, `start-reserved` to `coordinator-agent-started`, `coordinator-agent-started` to `cleaned-up` and `cleaned-up` to `settled`, and `handed-off` to `settled` for a record whose `outcome` is `failed` or `blocked` (a person's decision, source 3.2.4 last row; such a record never starts). A write without a state change is allowed for `error_code`, `approval_event_id`, `coordinator_id` and the `cleanup.*` keys, because steps H3 and H5 record them while the state is still `handed-off`; the `execution.*` keys are allowed only together with the move that the source ties to them (`nonce` and `start_intent_id` with `start-reserved`, `dispatch_id`, `run_id` and `terminal` with `coordinator-agent-started`). A refusal never moves the state backward (FR-5.7). The closed `sets` keys are `approval_event_id`, `cleanup.claim`, `cleanup.reason`, `cleanup.by`, `cleanup.at`, `execution.nonce` (32 lowercase hex, the form checked by `_NONCE` in `src/superclaude/cli/issue_pipeline/brief.py:49`), `execution.start_intent_id`, `execution.dispatch_id` and `execution.run_id` (the `_ID` pattern of `approval_record.py:41`), `execution.terminal`, `coordinator_id` and `error_code`; any other key is refused, so a setup key can never be rewritten. The `sets` are applied to the record in memory together with the transition, the result is validated, and the preconditions are checked on the result, so one call can carry both `cleanup.claim` and the move to `start-reserved`. Before a rewrite it recomputes the setup-part hash and compares it with `handoff_sha256` (partition check, RK-6). `start-reserved` requires, on the resulting record, `outcome` equal to `ready` (else reason `outcome-not-ready`) and `cleanup.claim` equal to `retired`, `already_gone` or `blocked` (a closure attempt is recorded before any start); `coordinator-agent-started` requires `execution.dispatch_id`. The rewrite goes to a temp file in the same folder (mode 0600), flush, fsync, `os.replace`, then `approval_record._fsync_dir` (not `atomic_write_text`, which sets mode 0644 at `orca_worktree.py:197`). Add the tests to `tests/issue_pipeline/test_handoff.py`.

Acceptance criteria:
- A stale `expect_revision` returns `conflict` and the file bytes are unchanged; a fresh one increments `revision` by exactly 1.
- A backward move, a skipped state, a setup key in `sets`, an unknown key and a malformed nonce are each refused with a closed reason; `handed-off` to `settled` is refused when `outcome` is `ready` and accepted when it is `failed` or `blocked`.
- One `mark` to `start-reserved` that carries `cleanup.claim=blocked`, `cleanup.reason=claim-handle-unknown`, `approval_event_id`, `execution.nonce` and `execution.start_intent_id` as `sets` succeeds from `handed-off`; the same call without any `cleanup.claim` is refused, and a record with `outcome: failed` is refused with `outcome-not-ready`.
- Same-state writes of `approval_event_id`, of `cleanup.claim` with its `reason`, `by` and `at`, and of `coordinator_id` are each accepted and each increment `revision` by 1; a same-state write of `execution.nonce` is refused.
- The three claim-closure outcomes of invariant INV-008 are each accepted and stored: handle unknown (`blocked`, `claim-handle-unknown`), not idle (`blocked`, `claim-not-idle`) and closed (`retired`); a `cleanup` entry with claim, reason, by and at is stored on a record that has no `execution.dispatch_id` and no Task (INV-019).
- `coordinator-agent-started` without `execution.dispatch_id` is refused.
- The rewritten file is mode 0600 and a tampered setup field makes the next mark fail the partition check.

AC ids: T3.AC1, T3.AC2, T3.AC3, T3.AC4, T3.AC5, T3.AC6, T3.AC7 (in the order of the Acceptance criteria bullets)
Global constraints: ## Constraints

- Owner decisions already applied (source Section 1): no initial agent exists; the claim terminal is closed only by a recorded identity after it is proven stopped, otherwise `cleanup-blocked` is recorded and escalated; `full --submit` moves to the coordinator but stays refused until amendment A5 is approved; the coordinator starts the work agent with `adopt-create`, `pending`, `brief.build` and `worker-start`.
- Out of scope: level `none` behaviour (its brief output stays byte-identical), the watcher under `src/superclaude/cli/issue_watch/` (its prompt and argv are already pinned by `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py`), the adoption-row contract of `src/superclaude/cli/issue_pipeline/approval_record.py`, and removal of the `launch` subcommand of `orca_worktree.py`.
- Edit only under `src/superclaude/`, `tests/` and `docs/designs/`, plus the two living documents that Task 14 names (`docs/user-guide/commands.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`) and (M-F2) the plugin guard mirror `plugins/superclaude/hooks/scripts/launch-level-guard.sh`. Run `make sync-dev` before running tests that read the installed copies. Never add `.claude/` paths to a commit.
- Installed primitives (`refs/`, `SKILL.md`, `commands/`, `WORKER-CONTRACT.md`) never tell an agent to read a `src/superclaude/...` path; they use `~/.claude/...` installed paths or the `superclaude` CLI.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` is a standalone script run with `uv run --no-project python`; package code under `src/superclaude/cli/` cannot import it. The handoff module therefore carries its own copy of the hard-link exclusive create pattern of `publish_no_replace` (`orca_worktree.py:1166-1201`). This corrects Section 3.2.5 of the source, which names `publish_no_replace` for reuse.
- Handoff folder locking reuses `approval_record.init_dir` (creates the folder 0700 and its `lock` file 0600) and `approval_record._Guard` (flock, `lock-held` refusal); new CLI verbs follow the existing style: a positional directory, one JSON result on stdout, `refused:<reason>` with exit 1 for a closed refusal, `lock-held, retry` with exit 75.
- A Run id, a Dispatch id or an approval event is never taken from a file the claim writes: the coordinator reads them from Orca (`worker-list`) and from the watcher store (read-only).
- Still unverified and not assumed by any task: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, whether a claim can read the watcher's `dispatch.json`, and which worktree holds the claim session that step H4 counts (source Section 3.1 puts the claim in the Coordinator worktree, while step H4 counts agents in the issue worktree). Task 14 records all four as open in the claim documentation.
- Deliberate deviations from the source, each repeated in the task that carries it: Task 2 checks an identical `handoff_id` (`already`) before rule L (`blocked`); Task 3 allows the closed keys to be written without a state change, applies `sets` together with the transition, allows `handed-off` to `settled` for an `outcome` of `failed` or `blocked` (a person's decision; the source table has no such row), and refuses `start-reserved` for an `outcome` other than `ready`; Task 4 has `mark(start-reserved)` create the start intent itself, so the coordinator never creates it (source step H7 says it does, and no verb creates an intent alone); Task 1 lets the three worktree fields be null for a `failed` or `blocked` record.
- Coordinator-side checks: steps H2 to H10 are contract text. The plan verifies them by the text test of Task 18 and by the record-side tests of Tasks 2 to 6. The live scenarios of source Section 4 (AC-12, AC-1, AC-7, INV-001, INV-009, INV-010, INV-016, INV-018) need a running Orca and cannot be unit tested without a new decision API that the source does not specify, so Task 12 lists them as observations of the ship gate (OB-H1), where the source also puts them. No task invents such an API.
- Per-task checks: a task that edits an installed primitive, a script or a document ends with `make sync-dev` and `make verify-sync` passing, and a task that edits Python code also keeps `make lint` clean. The plan has no verification-only task; the whole-plan run of the source gates (`uv run pytest`, `make lint`, `make verify-sync`) is named in the acceptance criteria of the last task and is otherwise the executor's.
Start sha: 5b6e499c4cadebff73617430c7951d2b2bf7a2b5
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/handoff.py b/src/superclaude/cli/issue_pipeline/handoff.py
deleted file mode 100644
index cbba55a77..000000000
--- a/src/superclaude/cli/issue_pipeline/handoff.py
+++ /dev/null
@@ -1,417 +0,0 @@
-"""The handoff record: model and read side (issue 949, plan Task 1).
-
-After a watcher claim at level ``worktree``, ``full`` or ``full-submit`` the claim
-agent writes one durable JSON record per attempt, ``<issue folder>/handoff/<handoff_id>.json``
-(mode 0600 in a folder of mode 0700), and ends. The project's coordinator reads it
-and starts the only work agent. This module holds the closed vocabulary, the
-validator and ``read_all``; the write paths come in later tasks.
-
-A record has a *setup part* (written once by the claim) and a *progress part*
-(changed only through a revision-checked mark). Nothing here keeps or prints
-free text from a record: every stored value matches a fixed pattern or a closed
-list, and a refusal carries only a closed ``reason``.
-"""
-
-from __future__ import annotations
-
-import hashlib
-import json
-import os
-import re
-import stat
-import uuid
-from pathlib import Path
-from typing import Any
-
-from .approval_record import (
-    _HASH,
-    _ID,
-    _STAGE,
-    _TIME,
-    ApprovalError,
-    _Guard,
-    _now,
-    init_dir,
-)
-
-SCHEMA = "sc-handoff/v1"
-HANDOFF_DIR = "handoff"
-LEVELS = ("worktree", "full", "full-submit")
-STATES = (
-    "handed-off",
-    "start-reserved",
-    "coordinator-agent-started",
-    "cleaned-up",
-    "settled",
-)
-OUTCOMES = ("ready", "blocked", "failed")
-CLEANUP_CLAIMS = ("pending", "retired", "already_gone", "blocked")
-CLEANUP_REASONS = ("claim-handle-unknown", "claim-not-idle", "own-terminal")
-ERROR_CODES = (
-    "malformed-record",
-    "input-hash-mismatch",
-    "not-ready",
-    "level-mismatch",
-    "approval-mismatch",
-    "submit-not-authorized",
-    "foreign-agent",
-    "enforcement-absent",
-    "uncertain-launch",
-    "already-started",
-)
-WORKTREE_STATUSES = ("created", "reused", "none")
-FIRST_TABS = ("closed", "left", "unknown")
-INPUT_NAMES = ("launch-prompt.md", "next-steps.md", "issue-summary.md")
-
-SETUP_KEYS = (
-    "schema",
-    "handoff_id",
-    "repo",
-    "issue",
-    "stage",
-    "level",
-    "worktree_path",
-    "worktree_key",
-    "branch",
-    "claim",
-    "inputs",
-    "worktree",
-    "outcome",
-    "reason",
-    "created_at",
-)
-PROGRESS_KEYS = (
-    "state",
-    "revision",
-    "approval_event_id",
-    "cleanup",
-    "execution",
-    "coordinator_id",
-    "updated_at",
-    "error_code",
-)
-RECORD_KEYS = frozenset((*SETUP_KEYS, *PROGRESS_KEYS, "handoff_sha256"))
-
-_REPO = re.compile(r"[A-Za-z0-9_.-]{1,100}/[A-Za-z0-9_.-]{1,100}")
-_CODE = re.compile(r"[a-z][a-z0-9-]{0,63}")
-_WARNING = re.compile(r"W-[A-Z0-9][A-Z0-9-]{0,60}")
-_NONCE = re.compile(r"[0-9a-f]{32}")
-_CLAIM_KEYS = frozenset({"operation_id", "session_id", "terminal", "started_at"})
-_WORKTREE_KEYS = frozenset({"status", "first_tab", "warnings"})
-_INPUT_KEYS = frozenset({"path", "sha256"})
-_CLEANUP_KEYS = frozenset({"claim", "reason", "by", "at"})
-_EXECUTION_KEYS = frozenset(
-    {"start_intent_id", "nonce", "dispatch_id", "run_id", "terminal"}
-)
-
-
-class HandoffError(ApprovalError):
-    """A closed refusal; ``reason`` never holds record text."""
-
-
-def handoff_id(
-    repo: str, issue: int, stage: str, match_key: str | None, claim_started_at: str
-) -> str:
-    """First 32 hex characters of SHA-256 over ``repo|issue|stage|match_key|claim_started_at``."""
-    raw = f"{repo}|{issue}|{stage}|{match_key or ''}|{claim_started_at}"
-    return hashlib.sha256(raw.encode()).hexdigest()[:32]
-
-
-def setup_part(doc: dict[str, Any]) -> dict[str, Any]:
-    return {k: doc[k] for k in SETUP_KEYS}
-
-
-def setup_hash(doc: dict[str, Any]) -> str:
-    """SHA-256 over the canonical JSON of the setup part (the partition check)."""
-    text = json.dumps(
-        setup_part(doc), sort_keys=True, separators=(",", ":"), ensure_ascii=True
-    )
-    return hashlib.sha256(text.encode()).hexdigest()
-
-
-def _ok(pattern: re.Pattern[str], value: object) -> bool:
-    return isinstance(value, str) and pattern.fullmatch(value) is not None
-
-
-def _opt(pattern: re.Pattern[str], value: object) -> bool:
-    return value is None or _ok(pattern, value)
-
-
-def _text(value: object, limit: int) -> bool:
-    """A bounded one-line string with no control characters."""
-    return (
-        isinstance(value, str)
-        and 0 < len(value) <= limit
-        and all(32 <= ord(c) != 127 for c in value)
-    )
-
-
-def _need(ok: bool, reason: str) -> None:
-    if not ok:
-        raise HandoffError(reason)
-
-
-def _validate_setup(doc: dict[str, Any]) -> None:
-    _need(doc.get("schema") == SCHEMA, "bad-schema")
-    repo, issue, stage = doc["repo"], doc["issue"], doc["stage"]
-    _need(_ok(_REPO, repo), "bad-repo")
-    _need(type(issue) is int and issue >= 1, "bad-issue")
-    _need(_ok(_STAGE, stage), "bad-stage")
-    _need(doc["level"] in LEVELS, "bad-level")
-    _need(doc["outcome"] in OUTCOMES, "bad-outcome")
-    ready = doc["outcome"] == "ready"
-    reason = doc["reason"]
-    _need(_opt(_CODE, reason) and (ready or reason is not None), "bad-reason")
-
-    path, key, branch = doc["worktree_path"], doc["worktree_key"], doc["branch"]
-    if ready:
-        _need(_text(path, 1024) and os.path.isabs(path), "bad-worktree-path")
-        _need(_text(branch, 255), "bad-branch")
-    else:
-        _need(
-            path is None or (_text(path, 1024) and os.path.isabs(path)),
-            "bad-worktree-path",
-        )
-        _need(branch is None or _text(branch, 255), "bad-branch")
-    _need(key is None or _text(key, 512), "bad-worktree-key")
-
-    claim = doc["claim"]
-    _need(isinstance(claim, dict) and set(claim) == _CLAIM_KEYS, "bad-claim")
-    _need(
-        _opt(_ID, claim["operation_id"])
-        and _opt(_ID, claim["session_id"])
-        and _opt(_ID, claim["terminal"])
-        and _ok(_TIME, claim["started_at"]),
-        "bad-claim",
-    )
-
-    inputs = doc["inputs"]
-    _need(isinstance(inputs, dict) and set(inputs) == set(INPUT_NAMES), "bad-inputs")
-    for entry in inputs.values():
-        _need(isinstance(entry, dict) and set(entry) == _INPUT_KEYS, "bad-inputs")
-        _need(_text(entry["path"], 1024) and _ok(_HASH, entry["sha256"]), "bad-inputs")
-
-    wt = doc["worktree"]
-    _need(isinstance(wt, dict) and set(wt) == _WORKTREE_KEYS, "bad-worktree")
-    warnings = wt["warnings"]
-    _need(
-        wt["status"] in WORKTREE_STATUSES
-        and wt["first_tab"] in FIRST_TABS
-        and isinstance(warnings, list)
-        and len(warnings) <= 16
-        and all(_ok(_WARNING, w) for w in warnings),
-        "bad-worktree",
-    )
-    _need(_ok(_TIME, doc["created_at"]), "bad-time")
-    _need(
-        doc["handoff_id"] == handoff_id(repo, issue, stage, key, claim["started_at"]),
-        "bad-handoff-id",
-    )
-
-
-def _validate_progress(doc: dict[str, Any]) -> None:
-    _need(doc["state"] in STATES, "bad-state")
-    rev = doc["revision"]
-    _need(type(rev) is int and rev >= 1, "bad-revision")
-    _need(_opt(_ID, doc["approval_event_id"]), "bad-approval-event")
-    cleanup = doc["cleanup"]
-    _need(isinstance(cleanup, dict) and set(cleanup) == _CLEANUP_KEYS, "bad-cleanup")
-    _need(
-        cleanup["claim"] in CLEANUP_CLAIMS
-        and (cleanup["reason"] is None or cleanup["reason"] in CLEANUP_REASONS)
-        and _opt(_ID, cleanup["by"])
-        and _opt(_TIME, cleanup["at"]),
-        "bad-cleanup",
-    )
-    ex = doc["execution"]
-    _need(isinstance(ex, dict) and set(ex) == _EXECUTION_KEYS, "bad-execution")
-    _need(
-        _opt(_NONCE, ex["nonce"])
-        and all(
-            _opt(_ID, ex[k])
-            for k in ("start_intent_id", "dispatch_id", "run_id", "terminal")
-        ),
-        "bad-execution",
-    )
-    _need(_opt(_ID, doc["coordinator_id"]), "bad-coordinator")
-    _need(_ok(_TIME, doc["updated_at"]), "bad-time")
-    _need(
-        doc["error_code"] is None or doc["error_code"] in ERROR_CODES, "bad-error-code"
-    )
-
-
-def validate_record(doc: object) -> dict[str, Any]:
-    """Return ``doc`` when it is exactly a valid record; else raise ``HandoffError``."""
-    if not isinstance(doc, dict) or set(doc) != RECORD_KEYS:
-        raise HandoffError("bad-record")
-    _need(_ok(_HASH, doc["handoff_sha256"]), "bad-record")
-    try:
-        _validate_setup(doc)
-        _validate_progress(doc)
-    except (TypeError, KeyError, AttributeError):
-        raise HandoffError("bad-record") from None
-    return doc
-
-
-def read_one(path: Path) -> dict[str, Any]:
-    """Read and validate one record file; the file name must be its ``handoff_id``."""
-    try:
-        st = os.lstat(path)
-    except OSError:
-        raise HandoffError("record-unreadable") from None
-    if not stat.S_ISREG(st.st_mode):
-        raise HandoffError("record-not-regular")
-    if stat.S_IMODE(st.st_mode) & ~0o600:
-        raise HandoffError("record-mode")
-    try:
-        doc = json.loads(path.read_bytes())
-    except (OSError, ValueError):
-        raise HandoffError("record-malformed") from None
-    validate_record(doc)
-    if path.stem != doc["handoff_id"]:
-        raise HandoffError("bad-handoff-id")
-    return doc
-
-
-def read_all(issue_dir: str | Path) -> list[dict[str, Any]]:
-    """Every validated record of ``<issue_dir>/handoff/*.json``, oldest name first.
-
-    ``lock``, ``*.start-intent``, temp files and ``by-dispatch/`` are not records.
-    A bad record is refused, never treated as absent.
-    """
-    base = Path(issue_dir)
-    folder = base / HANDOFF_DIR
-    if base.is_symlink() or folder.is_symlink():
-        raise HandoffError("symlink-parent")
-    if not folder.exists():
-        return []
-    if not folder.is_dir():
-        raise HandoffError("bad-dir")
-    records = []
-    for name in sorted(os.listdir(folder)):
-        if name.endswith(".json"):
-            records.append(read_one(folder / name))
-    return records
-
-
-def _publish_no_replace(dir_fd: int, name: str, data: bytes, mode: int) -> bool:
-    """Write ``data`` as ``name`` only if no entry has that name; False when it exists.
-
-    Own copy of ``publish_no_replace`` in the skill's ``orca_worktree.py`` (a
-    standalone script that package code cannot import): private temp file, fsync,
-    hard link to the final name, so a reader never sees a partial file.
-    """
-    tmp = f".{name}.{uuid.uuid4().hex}"
-    fd = os.open(
-        tmp,
-        os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
-        0o600,
-        dir_fd=dir_fd,
-    )
-    try:
-        try:
-            view = memoryview(data)
-            while view:
-                view = view[os.write(fd, view) :]
-            os.fchmod(fd, mode)
-            os.fsync(fd)
-        finally:
-            os.close(fd)
-        try:
-            os.link(
-                tmp, name, src_dir_fd=dir_fd, dst_dir_fd=dir_fd, follow_symlinks=False
-            )
-        except FileExistsError:
-            return False
-        return True
-    finally:
-        os.unlink(tmp, dir_fd=dir_fd)
-        os.fsync(dir_fd)
-
-
-def _publish(folder: Path, name: str, data: bytes) -> bool:
-    dir_fd = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
-    try:
-        return _publish_no_replace(dir_fd, name, data, 0o600)
-    finally:
-        os.close(dir_fd)
-
-
-_NULLABLE = ("worktree_path", "worktree_key", "branch", "reason")
-_FIELD_KEYS = frozenset(SETUP_KEYS) - {"schema", "handoff_id"}
-
-
-def _result(
-    status: str, doc: dict[str, Any] | None, reason: str | None, hid: str | None
-) -> dict[str, Any]:
-    return {
-        "status": status,
-        "state": doc["state"] if doc else None,
-        "revision": doc["revision"] if doc else None,
-        "reason": reason,
-        "handoff_id": hid,
-    }
-
-
-def _new_record(fields: dict[str, Any]) -> dict[str, Any]:
-    unknown = set(fields) - _FIELD_KEYS - {"created_at"}
-    _need(not unknown, "bad-fields")
-    doc: dict[str, Any] = {k: fields.get(k) for k in _NULLABLE}
-    try:
-        for k in ("repo", "issue", "stage", "level", "claim", "inputs", "worktree"):
-            doc[k] = fields[k]
-        doc["outcome"] = fields["outcome"]
-        claim = fields["claim"]
-        now = _now()
-        doc["schema"] = SCHEMA
-        doc["created_at"] = fields.get("created_at") or now
-        doc["handoff_id"] = handoff_id(
-            doc["repo"],
-            doc["issue"],
-            doc["stage"],
-            doc["worktree_key"],
-            claim["started_at"],
-        )
-    except (KeyError, TypeError):
-        raise HandoffError("bad-record") from None
-    doc.update(
-        state="handed-off",
-        revision=1,
-        approval_event_id=None,
-        cleanup={"claim": "pending", "reason": None, "by": None, "at": None},
-        execution={k: None for k in _EXECUTION_KEYS},
-        coordinator_id=None,
-        updated_at=now,
-        error_code=None,
-    )
-    doc["handoff_sha256"] = setup_hash(doc)
-    return validate_record(doc)
-
-
-def create(issue_dir: str | Path, fields: dict[str, Any]) -> dict[str, Any]:
-    """Publish a new ``handed-off`` record, never replacing a file.
-
-    Order of checks, under the folder lock: an identical ``handoff_id`` is
-    ``already``; any other record of the issue that is not ``settled`` is
-    ``blocked`` (rule L, ``handoff-open``); else the record is written.
-    """
-    doc = _new_record(fields)
-    hid = doc["handoff_id"]
-    base = Path(issue_dir)
-    if base.is_symlink():
-        raise HandoffError("symlink-parent")
-    folder = base / HANDOFF_DIR
-    init_dir(folder)
-    with _Guard(folder):
-        if os.path.lexists(folder / f"{hid}.json"):
-            return _result("already", read_one(folder / f"{hid}.json"), None, hid)
-        if any(r["state"] != "settled" for r in read_all(base)):
-            return _result("blocked", None, "handoff-open", hid)
-        data = json.dumps(doc, sort_keys=True, indent=2).encode() + b"\n"
-        try:
-            written = _publish(folder, f"{hid}.json", data)
-        except OSError:
-            return _result("failed", None, "write-failed", hid)
-        if not written:
-            return _result("already", read_one(folder / f"{hid}.json"), None, hid)
-        return _result("written", doc, None, hid)
diff --git a/tests/issue_pipeline/test_handoff.py b/tests/issue_pipeline/test_handoff.py
deleted file mode 100644
index cdbea4016..000000000
--- a/tests/issue_pipeline/test_handoff.py
+++ /dev/null
@@ -1,385 +0,0 @@
-"""Plan Task 1: the handoff record model and its read side."""
-
-from __future__ import annotations
-
-import copy
-import json
-import os
-import re
-import subprocess
-import sys
-from pathlib import Path
-from typing import Any
-
-import pytest
-
-from superclaude.cli.issue_pipeline import approval_record as ar
-from superclaude.cli.issue_pipeline import handoff as ho
-
-T = "2026-12-01T10:00:00Z"
-H = "ab" * 32
-
-
-def make_record(**over: Any) -> dict[str, Any]:
-    """A valid ready record; ``over`` replaces top-level keys, then ids and hash are recomputed."""
-    doc: dict[str, Any] = {
-        "schema": ho.SCHEMA,
-        "handoff_id": "",
-        "repo": "Owner/repo",
-        "issue": 9,
-        "stage": "implement",
-        "level": "full",
-        "worktree_path": "/tmp/wt/issue-9",
-        "worktree_key": "wt-key-9",
-        "branch": "me/issue-9",
-        "claim": {
-            "operation_id": None,
-            "session_id": "sess_1",
-            "terminal": "term_1",
-            "started_at": T,
-        },
-        "inputs": {
-            name: {"path": f".dev/issues/9/{name}", "sha256": H}
-            for name in ho.INPUT_NAMES
-        },
-        "worktree": {"status": "reused", "first_tab": "closed", "warnings": []},
-        "outcome": "ready",
-        "reason": None,
-        "created_at": T,
-        "state": "handed-off",
-        "revision": 1,
-        "approval_event_id": None,
-        "cleanup": {"claim": "pending", "reason": None, "by": None, "at": None},
-        "execution": {
-            "start_intent_id": None,
-            "nonce": None,
-            "dispatch_id": None,
-            "run_id": None,
-            "terminal": None,
-        },
-        "coordinator_id": None,
-        "updated_at": T,
-        "error_code": None,
-    }
-    doc.update(over)
-    doc["handoff_id"] = ho.handoff_id(
-        doc["repo"],
-        doc["issue"],
-        doc["stage"],
-        doc["worktree_key"],
-        doc["claim"]["started_at"],
-    )
-    doc["handoff_sha256"] = ho.setup_hash(doc)
-    return doc
-
-
-def put(issue_dir: Path, doc: dict[str, Any], mode: int = 0o600) -> Path:
-    folder = issue_dir / "handoff"
-    folder.mkdir(mode=0o700, exist_ok=True)
-    path = folder / f"{doc['handoff_id']}.json"
-    path.write_text(json.dumps(doc, sort_keys=True))
-    os.chmod(path, mode)
-    return path
-
-
-def refusal(doc: object) -> str:
-    with pytest.raises(ho.HandoffError) as info:
-        ho.validate_record(doc)
-    return info.value.reason
-
-
-def test_handoff_error_is_an_approval_error() -> None:
-    assert issubclass(ho.HandoffError, ar.ApprovalError)
-
-
-def test_handoff_id_is_32_hex_and_depends_on_each_input() -> None:
-    base = ("Owner/repo", 9, "implement", "k", T)
-    one = ho.handoff_id(*base)
-    assert re.fullmatch(r"[0-9a-f]{32}", one)
-    assert one == ho.handoff_id(*base)
-    variants = [
-        ("Other/repo", 9, "implement", "k", T),
-        ("Owner/repo", 10, "implement", "k", T),
-        ("Owner/repo", 9, "plan", "k", T),
-        ("Owner/repo", 9, "implement", "k2", T),
-        ("Owner/repo", 9, "implement", "k", "2026-12-01T10:00:01Z"),
-    ]
-    assert len({one, *(ho.handoff_id(*v) for v in variants)}) == 6
-
-
-def test_a_valid_record_passes() -> None:
-    doc = make_record()
-    assert ho.validate_record(doc) is doc
-
-
-@pytest.mark.parametrize(
-    "over",
-    [
-        {"schema": "sc-handoff/v2"},
-        {"issue": "9"},
-        {"issue": True},
-        {"issue": 0},
-        {"level": "none"},
-        {"inputs": {n: {"path": "p", "sha256": "XY" * 32} for n in ho.INPUT_NAMES}},
-    ],
-)
-def test_bad_setup_values_are_refused_with_a_closed_reason(over: dict) -> None:
-    reason = refusal(make_record(**over))
-    assert re.fullmatch(r"[a-z-]+", reason)
-    assert "SECRET" not in reason
-
-
-def test_reason_text_never_holds_record_content() -> None:
-    doc = make_record()
-    doc["repo"] = "SECRET text/with spaces"
-    assert "SECRET" not in refusal(doc)
-
-
-def test_extra_and_missing_keys_are_refused() -> None:
-    doc = make_record()
-    doc["extra"] = 1
-    assert refusal(doc) == "bad-record"
-    doc = make_record()
-    del doc["revision"]
-    assert refusal(doc) == "bad-record"
-    assert refusal([]) == "bad-record"
-
-
-def test_failed_record_may_have_null_worktree_fields_but_ready_may_not() -> None:
-    nulls = {"worktree_path": None, "worktree_key": None, "branch": None}
-    failed = make_record(
-        outcome="failed",
-        reason="wave7-failed",
-        worktree={"status": "none", "first_tab": "unknown", "warnings": []},
-        **nulls,
-    )
-    ho.validate_record(failed)
-    assert refusal(make_record(**nulls)) in {"bad-worktree-path", "bad-branch"}
-    assert refusal(make_record(worktree_path=None)) == "bad-worktree-path"
-    assert refusal(make_record(branch=None)) == "bad-branch"
-    assert refusal(make_record(outcome="failed")) == "bad-reason"
-
-
-def test_ready_handoff_with_a_new_worktree_may_have_a_null_key() -> None:
-    new = make_record(
-        worktree_key=None,
-        worktree={"status": "created", "first_tab": "closed", "warnings": []},
-    )
-    ho.validate_record(new)
-    # a null key enters the id as an empty string
-    assert new["handoff_id"] == ho.handoff_id("Owner/repo", 9, "implement", "", T)
-    existing = make_record()
-    assert existing["worktree_key"] == "wt-key-9"
-    ho.validate_record(existing)
-
-
-def test_a_relative_worktree_path_and_a_wrong_id_are_refused() -> None:
-    assert refusal(make_record(worktree_path="rel/path")) == "bad-worktree-path"
-    doc = make_record()
-    doc["handoff_id"] = "0" * 32
-    assert refusal(doc) == "bad-handoff-id"
-
-
-def test_progress_part_is_validated() -> None:
-    assert refusal(make_record(state="done")) == "bad-state"
-    assert refusal(make_record(revision=0)) == "bad-revision"
-    assert refusal(make_record(error_code="free text")) == "bad-error-code"
-    bad = copy.deepcopy(make_record())
-    bad["execution"]["nonce"] = "nothex"
-    assert refusal(bad) == "bad-execution"
-    bad = make_record()
-    bad["cleanup"]["claim"] = "gone"
-    assert refusal(bad) == "bad-cleanup"
-
-
-def test_read_all_returns_every_attempt_and_skips_non_records(tmp_path: Path) -> None:
-    first = make_record()
-    second = make_record(
-        claim={
-            "operation_id": None,
-            "session_id": None,
-            "terminal": None,
-            "started_at": "2026-12-01T11:00:00Z",
-        }
-    )
-    put(tmp_path, first)
-    put(tmp_path, second)
-    folder = tmp_path / "handoff"
-    (folder / "lock").write_text("")
-    (folder / f"{first['handoff_id']}.start-intent").write_text("x")
-    (folder / ".tmp-partial").write_text("{not json")
-    (folder / "by-dispatch").mkdir()
-    (folder / "by-dispatch" / "ctx_1").write_text(first["handoff_id"])
-    got = ho.read_all(tmp_path)
-    assert {r["handoff_id"] for r in got} == {first["handoff_id"], second["handoff_id"]}
-
-
-def test_read_all_without_a_folder_is_empty(tmp_path: Path) -> None:
-    assert ho.read_all(tmp_path) == []
-
-
-def test_read_all_refuses_a_wide_mode_a_symlinked_folder_and_bad_json(
-    tmp_path: Path,
-) -> None:
-    wide = tmp_path / "wide"
-    wide.mkdir()
-    put(wide, make_record(), mode=0o644)
-    with pytest.raises(ho.HandoffError) as info:
-        ho.read_all(wide)
-    assert info.value.reason == "record-mode"
-
-    real = tmp_path / "real"
-    real.mkdir()
-    put(real, make_record())
-    linked = tmp_path / "linked"
-    linked.mkdir()
-    (linked / "handoff").symlink_to(real / "handoff")
-    with pytest.raises(ho.HandoffError) as info:
-        ho.read_all(linked)
-    assert info.value.reason == "symlink-parent"
-
-    broken = tmp_path / "broken"
-    (broken / "handoff").mkdir(parents=True)
-    path = broken / "handoff" / f"{'a' * 32}.json"
-    path.write_text("{oops")
-    os.chmod(path, 0o600)
-    with pytest.raises(ho.HandoffError) as info:
-        ho.read_all(broken)
-    assert info.value.reason == "record-malformed"
-
-
-def test_a_symlinked_record_file_is_refused(tmp_path: Path) -> None:
-    doc = make_record()
-    other = tmp_path / "elsewhere.json"
-    other.write_text(json.dumps(doc))
-    os.chmod(other, 0o600)
-    (tmp_path / "handoff").mkdir()
-    (tmp_path / "handoff" / f"{doc['handoff_id']}.json").symlink_to(other)
-    with pytest.raises(ho.HandoffError) as info:
-        ho.read_all(tmp_path)
-    assert info.value.reason == "record-not-regular"
-
-
-def test_first_tab_left_is_recorded_and_listed(tmp_path: Path) -> None:
-    doc = make_record(
-        worktree={
-            "status": "created",
-            "first_tab": "left",
-            "warnings": ["W-FIRST-TAB-LEFT"],
-        }
-    )
-    put(tmp_path, doc)
-    (rec,) = ho.read_all(tmp_path)
-    assert rec["worktree"]["first_tab"] == "left"
-    assert rec["worktree"]["warnings"] == ["W-FIRST-TAB-LEFT"]
-
-
-# ---- Task 2: create with exclusive publication ----
-
-SETUP = (
-    "repo issue stage level worktree_path worktree_key branch claim inputs "
-    "worktree outcome reason created_at"
-).split()
-
-
-def fields(**over: Any) -> dict[str, Any]:
-    rec = make_record(**over)
-    return {k: rec[k] for k in SETUP}
-
-
-def later_claim(started: str = "2026-12-01T11:00:00Z") -> dict[str, Any]:
-    return {
-        "operation_id": None,
-        "session_id": None,
-        "terminal": None,
-        "started_at": started,
-    }
-
-
-def test_create_writes_a_private_handed_off_record(tmp_path: Path) -> None:
-    res = ho.create(tmp_path, fields())
-    assert res["status"] == "written"
-    assert (res["state"], res["revision"]) == ("handed-off", 1)
-    folder = tmp_path / "handoff"
-    path = folder / f"{res['handoff_id']}.json"
-    assert oct(path.stat().st_mode & 0o777) == "0o600"
-    assert oct(folder.stat().st_mode & 0o777) == "0o700"
-    (rec,) = ho.read_all(tmp_path)
-    assert rec["cleanup"]["claim"] == "pending"
-    assert all(v is None for v in rec["execution"].values())
-    assert rec["handoff_sha256"] == ho.setup_hash(rec)
-
-
-def test_an_identical_create_is_already_and_leaves_the_file_alone(
-    tmp_path: Path,
-) -> None:
-    first = ho.create(tmp_path, fields())
-    path = tmp_path / "handoff" / f"{first['handoff_id']}.json"
-    before = path.read_bytes()
-    second = ho.create(tmp_path, fields())
-    assert second["status"] == "already"
-    assert second["handoff_id"] == first["handoff_id"]
-    assert path.read_bytes() == before
-
-
-def test_rule_l_blocks_a_second_attempt_while_one_is_open(tmp_path: Path) -> None:
-    ho.create(tmp_path, fields())
-    res = ho.create(tmp_path, fields(claim=later_claim()))
-    assert (res["status"], res["reason"]) == ("blocked", "handoff-open")
-    assert len(list((tmp_path / "handoff").glob("*.json"))) == 1
-
-
-def test_a_settled_record_lets_a_new_attempt_in(tmp_path: Path) -> None:
-    first = ho.create(tmp_path, fields())
-    path = tmp_path / "handoff" / f"{first['handoff_id']}.json"
-    doc = json.loads(path.read_text())
-    doc["state"] = "settled"
-    path.write_text(json.dumps(doc, sort_keys=True))
-    before = path.read_bytes()
-    res = ho.create(tmp_path, fields(claim=later_claim()))
-    assert res["status"] == "written"
-    assert path.read_bytes() == before
-    assert len(ho.read_all(tmp_path)) == 2
-
-
-def test_a_failed_outcome_is_written_and_listed(tmp_path: Path) -> None:
-    f = fields(
-        outcome="failed",
-        reason="wave7-failed",
-        worktree_path=None,
-        worktree_key=None,
-        branch=None,
-        worktree={"status": "none", "first_tab": "unknown", "warnings": []},
-    )
-    assert ho.create(tmp_path, f)["status"] == "written"
-    (rec,) = ho.read_all(tmp_path)
-    assert (rec["outcome"], rec["reason"]) == ("failed", "wave7-failed")
-
-
-def test_create_refuses_bad_fields(tmp_path: Path) -> None:
-    f = fields()
-    f["extra"] = 1
-    with pytest.raises(ho.HandoffError):
-        ho.create(tmp_path, f)
-    g = fields()
-    del g["claim"]
-    with pytest.raises(ho.HandoffError):
-        ho.create(tmp_path, g)
-
-
-def test_a_kill_before_the_link_leaves_no_visible_record(tmp_path: Path) -> None:
-    script = (
-        "import os, json\n"
-        "from superclaude.cli.issue_pipeline import handoff as ho\n"
-        f"f = json.loads({json.dumps(json.dumps(fields()))})\n"
-        "def boom(*a, **k):\n"
-        "    os._exit(9)\n"
-        "os.link = boom\n"
-        f"ho.create({str(tmp_path)!r}, f)\n"
-    )
-    proc = subprocess.run(
-        [sys.executable, "-c", script], capture_output=True, timeout=60
-    )
-    assert proc.returncode == 9, proc.stderr.decode()[-300:]
-    assert ho.read_all(tmp_path) == []
-    assert not list((tmp_path / "handoff").glob("*.json"))

=== untracked file src/superclaude/cli/issue_pipeline/handoff.py (diff vs start snapshot) ===
--- a/src/superclaude/cli/issue_pipeline/handoff.py
+++ b/src/superclaude/cli/issue_pipeline/handoff.py
@@ -29,6 +29,7 @@
     _STAGE,
     _TIME,
     ApprovalError,
+    _fsync_dir,
     _Guard,
     _now,
     init_dir,
@@ -415,3 +416,133 @@
         if not written:
             return _result("already", read_one(folder / f"{hid}.json"), None, hid)
         return _result("written", doc, None, hid)
+
+
+# ---- mark: revision-checked progress writes (plan Task 3) ----
+
+_HID = re.compile(r"[0-9a-f]{32}")
+_FORWARD = {
+    "handed-off": "start-reserved",
+    "start-reserved": "coordinator-agent-started",
+    "coordinator-agent-started": "cleaned-up",
+    "cleaned-up": "settled",
+}
+# Execution keys are written only together with the move that the design ties to them.
+_EXEC_WITH = {
+    "execution.nonce": "start-reserved",
+    "execution.start_intent_id": "start-reserved",
+    "execution.dispatch_id": "coordinator-agent-started",
+    "execution.run_id": "coordinator-agent-started",
+    "execution.terminal": "coordinator-agent-started",
+}
+_PLAIN_SETS = (
+    "approval_event_id",
+    "coordinator_id",
+    "error_code",
+    "cleanup.claim",
+    "cleanup.reason",
+    "cleanup.by",
+    "cleanup.at",
+)
+SET_KEYS = frozenset((*_PLAIN_SETS, *_EXEC_WITH))
+
+
+def _check_move(doc: dict[str, Any], to_state: str, sets: dict[str, Any]) -> None:
+    """Refuse a move the state machine does not allow; never a backward one."""
+    cur = doc["state"]
+    _need(to_state in STATES, "bad-state")
+    if to_state == cur:
+        _need(bool(sets), "no-change")
+        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
+        return
+    if cur == "handed-off" and to_state == "settled":
+        _need(doc["outcome"] != "ready", "settle-not-allowed")
+        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
+        return
+    _need(STATES.index(to_state) > STATES.index(cur), "backward-move")
+    _need(_FORWARD[cur] == to_state, "skipped-state")
+    for key in sets:
+        _need(_EXEC_WITH.get(key, to_state) == to_state, "execution-key-misplaced")
+
+
+def _apply_sets(doc: dict[str, Any], sets: dict[str, Any]) -> dict[str, Any]:
+    new = json.loads(json.dumps(doc))
+    for key, value in sets.items():
+        _need(value is not None or key == "error_code", "bad-set-value")
+        head, _, leaf = key.partition(".")
+        if leaf:
+            new[head][leaf] = value
+        else:
+            new[head] = value
+    return new
+
+
+def _rewrite(folder: Path, name: str, doc: dict[str, Any]) -> None:
+    """Replace ``name`` with ``doc`` (mode 0600): temp file, fsync, rename, fsync dir."""
+    data = json.dumps(doc, sort_keys=True, indent=2).encode() + b"\n"
+    tmp = folder / f".{name}.{uuid.uuid4().hex}"
+    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
+    try:
+        with os.fdopen(fd, "wb") as handle:
+            handle.write(data)
+            handle.flush()
+            os.fsync(handle.fileno())
+        os.replace(tmp, folder / name)
+    except BaseException:
+        if os.path.lexists(tmp):
+            os.unlink(tmp)
+        raise
+    _fsync_dir(folder)
+
+
+def mark(
+    issue_dir: str | Path,
+    hid: str,
+    expect_revision: int,
+    to_state: str | None,
+    sets: dict[str, Any] | None = None,
+) -> dict[str, Any]:
+    """Change the progress part of one record, under the folder lock.
+
+    A stale ``expect_revision`` is ``conflict`` and writes nothing. ``to_state``
+    ``None`` (or the current state) is a same-state write of ``sets`` only. The
+    ``sets`` apply together with the move and the preconditions are checked on
+    the result. A refusal raises ``HandoffError`` and never moves a state back.
+    """
+    sets = dict(sets or {})
+    _need(isinstance(hid, str) and _HID.fullmatch(hid) is not None, "bad-handoff-id")
+    _need(type(expect_revision) is int and expect_revision >= 1, "bad-revision")
+    _need(set(sets) <= SET_KEYS, "bad-set-key")
+    base = Path(issue_dir)
+    if base.is_symlink():
+        raise HandoffError("symlink-parent")
+    folder = base / HANDOFF_DIR
+    name = f"{hid}.json"
+    with _Guard(folder):
+        if not os.path.lexists(folder / name):
+            raise HandoffError("not-found")
+        doc = read_one(folder / name)
+        _need(setup_hash(doc) == doc["handoff_sha256"], "partition-mismatch")
+        if doc["revision"] != expect_revision:
+            return _result("conflict", doc, None, hid)
+        target = to_state or doc["state"]
+        _check_move(doc, target, sets)
+        new = _apply_sets(doc, sets)
+        new["state"] = target
+        new["revision"] = doc["revision"] + 1
+        new["updated_at"] = _now()
+        if target == "start-reserved":
+            _need(new["outcome"] == "ready", "outcome-not-ready")
+            _need(
+                new["cleanup"]["claim"] in ("retired", "already_gone", "blocked"),
+                "cleanup-missing",
+            )
+        if target == "coordinator-agent-started":
+            _need(new["execution"]["dispatch_id"] is not None, "dispatch-missing")
+        validate_record(new)
+        _need(setup_hash(new) == new["handoff_sha256"], "partition-mismatch")
+        try:
+            _rewrite(folder, name, new)
+        except OSError:
+            return _result("failed", doc, "write-failed", hid)
+        return _result("written", new, None, hid)

=== untracked file tests/issue_pipeline/test_handoff.py (diff vs start snapshot) ===
--- a/tests/issue_pipeline/test_handoff.py
+++ b/tests/issue_pipeline/test_handoff.py
@@ -383,3 +383,173 @@
     assert proc.returncode == 9, proc.stderr.decode()[-300:]
     assert ho.read_all(tmp_path) == []
     assert not list((tmp_path / "handoff").glob("*.json"))
+
+
+# ---- Task 3: mark with revision check and state transitions ----
+
+NONCE = "0123456789abcdef" * 2
+CLOSE = {"cleanup.claim": "retired", "cleanup.by": "coord_1", "cleanup.at": T}
+
+
+def made(tmp_path: Path, **over: Any) -> tuple[str, Path]:
+    res = ho.create(tmp_path, fields(**over))
+    return res["handoff_id"], tmp_path / "handoff" / f"{res['handoff_id']}.json"
+
+
+def reserve_sets() -> dict[str, Any]:
+    return {**CLOSE, "execution.nonce": NONCE, "execution.start_intent_id": "intent_1"}
+
+
+def refused_mark(tmp_path: Path, hid: str, rev: int, to: str | None, sets: dict) -> str:
+    with pytest.raises(ho.HandoffError) as info:
+        ho.mark(tmp_path, hid, rev, to, sets)
+    return info.value.reason
+
+
+def test_stale_revision_is_a_conflict_and_a_fresh_one_increments(
+    tmp_path: Path,
+) -> None:
+    hid, path = made(tmp_path)
+    before = path.read_bytes()
+    res = ho.mark(tmp_path, hid, 5, None, {"coordinator_id": "c1"})
+    assert res["status"] == "conflict"
+    assert path.read_bytes() == before
+    res = ho.mark(tmp_path, hid, 1, None, {"coordinator_id": "c1"})
+    assert (res["status"], res["revision"]) == ("written", 2)
+    assert oct(path.stat().st_mode & 0o777) == "0o600"
+
+
+def test_bad_moves_and_keys_are_refused(tmp_path: Path) -> None:
+    hid, path = made(tmp_path)
+    before = path.read_bytes()
+    assert refused_mark(tmp_path, hid, 1, "coordinator-agent-started", {}) == (
+        "skipped-state"
+    )
+    assert refused_mark(tmp_path, hid, 1, "settled", {}) == "settle-not-allowed"
+    assert refused_mark(tmp_path, hid, 1, None, {"branch": "x"}) == "bad-set-key"
+    assert refused_mark(tmp_path, hid, 1, None, {"bogus": 1}) == "bad-set-key"
+    assert refused_mark(tmp_path, hid, 1, None, {"handoff_sha256": H}) == "bad-set-key"
+    bad = {**reserve_sets(), "execution.nonce": "nothex"}
+    assert refused_mark(tmp_path, hid, 1, "start-reserved", bad) == "bad-execution"
+    assert refused_mark(tmp_path, hid, 1, None, {}) == "no-change"
+    assert refused_mark(tmp_path, "zz", 1, None, {"coordinator_id": "c"}) == (
+        "bad-handoff-id"
+    )
+    assert path.read_bytes() == before
+
+
+def test_a_backward_move_is_refused(tmp_path: Path) -> None:
+    hid, _ = made(tmp_path)
+    ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
+    assert refused_mark(tmp_path, hid, 2, "handed-off", {}) == "backward-move"
+    assert refused_mark(tmp_path, hid, 2, "cleaned-up", {}) == "skipped-state"
+
+
+def test_handed_off_to_settled_only_for_failed_or_blocked(tmp_path: Path) -> None:
+    hid, _ = made(tmp_path, outcome="blocked", reason="wave7-failed")
+    res = ho.mark(tmp_path, hid, 1, "settled", {})
+    assert (res["status"], res["state"]) == ("written", "settled")
+
+
+def test_settling_refuses_execution_keys(tmp_path: Path) -> None:
+    hid, path = made(tmp_path, outcome="failed", reason="wave7-failed")
+    before = path.read_bytes()
+    nonce = {"execution.nonce": "a" * 32}
+    assert refused_mark(tmp_path, hid, 1, "settled", nonce) == "execution-key-misplaced"
+    assert path.read_bytes() == before
+
+
+def test_one_mark_carries_the_closure_and_the_reservation(tmp_path: Path) -> None:
+    hid, _ = made(tmp_path)
+    sets = {
+        "cleanup.claim": "blocked",
+        "cleanup.reason": "claim-handle-unknown",
+        "approval_event_id": "ev_1",
+        "execution.nonce": NONCE,
+        "execution.start_intent_id": "intent_1",
+    }
+    no_close = {k: v for k, v in sets.items() if not k.startswith("cleanup.")}
+    assert refused_mark(tmp_path, hid, 1, "start-reserved", no_close) == (
+        "cleanup-missing"
+    )
+    res = ho.mark(tmp_path, hid, 1, "start-reserved", sets)
+    assert (res["status"], res["state"], res["revision"]) == (
+        "written",
+        "start-reserved",
+        2,
+    )
+    (rec,) = ho.read_all(tmp_path)
+    assert rec["cleanup"]["claim"] == "blocked"
+    assert rec["execution"]["nonce"] == NONCE
+
+
+def test_start_reserved_needs_a_ready_outcome(tmp_path: Path) -> None:
+    hid, path = made(tmp_path, outcome="failed", reason="wave7-failed")
+    before = path.read_bytes()
+    assert refused_mark(tmp_path, hid, 1, "start-reserved", reserve_sets()) == (
+        "outcome-not-ready"
+    )
+    assert path.read_bytes() == before
+
+
+def test_same_state_writes_each_bump_the_revision(tmp_path: Path) -> None:
+    hid, _ = made(tmp_path)
+    steps = [
+        {"approval_event_id": "ev_1"},
+        {
+            "cleanup.claim": "blocked",
+            "cleanup.reason": "claim-not-idle",
+            "cleanup.by": "c1",
+            "cleanup.at": T,
+        },
+        {"coordinator_id": "c1"},
+    ]
+    for rev, sets in enumerate(steps, start=1):
+        res = ho.mark(tmp_path, hid, rev, "handed-off", sets)
+        assert (res["status"], res["revision"]) == ("written", rev + 1)
+    assert refused_mark(tmp_path, hid, 4, None, {"execution.nonce": NONCE}) == (
+        "execution-key-misplaced"
+    )
+
+
+@pytest.mark.parametrize(
+    "sets",
+    [
+        {"cleanup.claim": "blocked", "cleanup.reason": "claim-handle-unknown"},
+        {"cleanup.claim": "blocked", "cleanup.reason": "claim-not-idle"},
+        {"cleanup.claim": "retired", "cleanup.by": "c1", "cleanup.at": T},
+    ],
+)
+def test_the_three_claim_closure_outcomes_are_stored_without_a_task(
+    tmp_path: Path, sets: dict[str, Any]
+) -> None:
+    hid, _ = made(tmp_path)
+    ho.mark(tmp_path, hid, 1, None, sets)
+    (rec,) = ho.read_all(tmp_path)
+    assert rec["cleanup"]["claim"] == sets["cleanup.claim"]
+    assert rec["execution"]["dispatch_id"] is None
+
+
+def test_started_needs_a_dispatch_id_and_the_chain_completes(tmp_path: Path) -> None:
+    hid, _ = made(tmp_path)
+    ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
+    assert refused_mark(tmp_path, hid, 2, "coordinator-agent-started", {}) == (
+        "dispatch-missing"
+    )
+    started = {"execution.dispatch_id": "ctx_1", "execution.run_id": "run_1"}
+    assert (
+        ho.mark(tmp_path, hid, 2, "coordinator-agent-started", started)["revision"] == 3
+    )
+    assert ho.mark(tmp_path, hid, 3, "cleaned-up", {})["state"] == "cleaned-up"
+    assert ho.mark(tmp_path, hid, 4, "settled", {})["state"] == "settled"
+
+
+def test_a_tampered_setup_field_fails_the_partition_check(tmp_path: Path) -> None:
+    hid, path = made(tmp_path)
+    doc = json.loads(path.read_text())
+    doc["branch"] = "someone/else"
+    path.write_text(json.dumps(doc, sort_keys=True))
+    os.chmod(path, 0o600)
+    assert refused_mark(tmp_path, hid, 1, None, {"coordinator_id": "c1"}) == (
+        "partition-mismatch"
+    )

Delta diff from the previous reviewed tree (empty on the first review): In src/superclaude/cli/issue_pipeline/handoff.py _check_move, after the line `_need(doc["outcome"] != "ready", "settle-not-allowed")` added `_need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")`; in tests/issue_pipeline/test_handoff.py added test_settling_refuses_execution_keys.
Earlier blocking findings of this start (empty on the first review): F3.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/issue_pipeline/handoff.py:458-460 anchor="the `execution.*` keys are allowed only together with the move that the source ties to them" chk=amiss:n,false:n,harm:n,constraint:y family=exec-key-binding fix=In `_check_move`, apply the `_EXEC_WITH` loop to the `handed-off` to `settled` branch too, so any `execution.*` key is refused there with `execution-key-misplaced`. Add a test. covers="the `execution.*` keys are allowed only together with the move that the source ties to them" first=A1 origin=unknown: The `handed-off` to `settled` branch returns before the `execution.*` check. A failed or blocked record can therefore take `execution.nonce`, `execution.dispatch_id` and the other execution keys in the settling move.
Saved-probe re-check hit locations (may be empty): 431:_EXEC_WITH = {
447:SET_KEYS = frozenset((*_PLAIN_SETS, *_EXEC_WITH))
456:        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
459:        _need(doc["outcome"] != "ready", "settle-not-allowed")
460:        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
465:        _need(_EXEC_WITH.get(key, to_state) == to_state, "execution-key-misplaced")

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
