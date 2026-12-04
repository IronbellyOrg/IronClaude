a702ce29f41c168c6b025fe08a7be00e19eefbe1
Review one task for spec compliance.

Task brief: ## Task 4: Resolve each claimed entry to a level, a stage and an adoption state

Depends on: Task 1, Task 2, Task 3

Create `src/superclaude/cli/issue_pipeline/discover.py` with the claim half of source sections 4 and 5, as pure functions over paths and a loaded `StoreDoc` that return plain dicts. Keep only entries in state `claimed`. For each, resolve `(level, stage, source)` in the contract order of source section 5, step 3: first `launch.parse_prompt(entry.launch_prompt)` (source `entry`; a set but invalid prompt is `launch-prompt-invalid`); else the kept line from `cycle.read_prompts(state_dir)` for that issue, parsed the same way and trusted only when it agrees with `stage_steps.declared` of `<launch_cwd>/.dev/issues/<N>/next-steps.md` where those lines exist (source `kept-line`; a disagreement is `level-conflict`); else the `Stage:` and `Level:` lines of that file (source `next-steps`); else `level-unknown`. Level `none` needs a stage from the same source or the row is `level-unknown`. Read `next-steps.md` only when it is a regular file, not a symlink, at most `stage_steps.MAX_BYTES` bytes; an unreadable file that the resolution needs is `next-steps-unreadable`. A `launch_cwd` that is missing or not an absolute path counts as missing evidence. Before any classification or adoption lookup, check, for values read from `next-steps.md` only, the stage against `research`, `spec`, `plan`, `implement`, `debug` and the level against `none`, `worktree`, `full`, `full-submit`: a value outside them (blank and upper case included) is `level-unknown`, the existing word, so the seven words stay seven; an `ApprovalError` with reason `bad-stage` is also `level-unknown`, and any other per-item exception is a `report` row, never an abort of the listing (finding B1). An entry prompt that `launch.parse_prompt` rejects stays `launch-prompt-invalid`, and a kept line it rejects is skipped, so the resolution falls through to `next-steps.md`. For level `none`: stage `implement` is `stage-no-brief`; only `research`, `spec`, `plan` and `debug` go to `approval_record.adopt_show(approvals_dir, issue, stage)`, where `ApprovalError` reason `no-row` means unadopted, a row in `reserved`, `uncertain` or `started` means adopted, and reason `row-invalid` is `adoption-row-invalid`, never read as absent. Governed levels are only counted. Emit the `unadopted` rows (`issue`, `stage`, `approval_event_id`, `claimed_at` from the entry `updated_at` formatted with `predicates.format_utc` of `src/superclaude/cli/issue_watch/predicates.py` (the formatter `status_report` in `cycle.py` uses), `level_source`, `ready`), the `report` rows, the counts, and the `adopted` and `governed` arrays for the `--all` mode (with the adoption row state and `updated_at` beside `claimed_at`). `ready` is true only when `issue-summary.md` and `next-steps.md` both exist as regular files in `<launch_cwd>/.dev/issues/<N>/`. Create `tests/issue_pipeline/test_discover.py` with the claim cases.

Acceptance criteria:
- The module imports no `subprocess`, `socket` or network module, calls no writing function, takes no lock (`adopt_show` and `FileStore.load` only), and contains no write sign of the scan in `tests/issue_watch/test_security_invariants.py` and no `in approvers` test of `tests/issue_watch/test_membership_single_path.py`; both scans pass with the new file present.
- Tests cover: an unadopted level-`none` claim lists with its stage, source and `ready`; each adoption state is counted as adopted and not listed; an invalid adoption row is `adoption-row-invalid`; governed levels are counted and never listed under `unadopted`; the entry prompt beats the kept line; a kept line that disagrees with the `Stage:` or `Level:` lines of `next-steps.md` is `level-conflict`; no prompt and no `next-steps.md` is `level-unknown`; a set but invalid entry prompt is `launch-prompt-invalid`; `none` with `implement` is `stage-no-brief`; an unknown, a blank and an upper-case stage and level in `next-steps.md` are `level-unknown` and never reach `adopt_show`; an invalid entry prompt is `launch-prompt-invalid`, and an unparsable kept line falls through to `next-steps.md`; a `bad-stage` error and a per-item exception become a row and the rest of the listing still prints (finding B1); an oversized, symlinked or non-regular `next-steps.md` is never read and gives `next-steps-unreadable` when needed; `ready` is false while either claim file is missing; only `claimed` entries are considered.
- Schema-1 and schema-2 stores (the in-memory migrations of `src/superclaude/cli/issue_watch/record.py`) are read without any change: the store file bytes and modification time are identical before and after.
- Real callers and dependents named: `record.FileStore.load` and `record.StoreError`, `approval_record.adopt_show` and `ApprovalError`, `cycle.read_prompts`, `launch.parse_prompt`, `stage_steps.declared`; none of them is modified by this task.

AC ids (source order):
T4.AC1: The module imports no `subprocess`, `socket` or network module, calls no writing function, takes no lock (`adopt_show` and `FileStore.load` only), and contains no write sign of the scan in `tests/issue_watch/test_security_invariants.py` and no `in approvers` test of `tests/issue_watch/test_membership_single_path.py`; both scans pass with the new file present.
T4.AC2: Tests cover: an unadopted level-`none` claim lists with its stage, source and `ready`; each adoption state is counted as adopted and not listed; an invalid adoption row is `adoption-row-invalid`; governed levels are counted and never listed under `unadopted`; the entry prompt beats the kept line; a kept line that disagrees with the `Stage:` or `Level:` lines of `next-steps.md` is `level-conflict`; no prompt and no `next-steps.md` is `level-unknown`; a set but invalid entry prompt is `launch-prompt-invalid`; `none` with `implement` is `stage-no-brief`; an unknown, a blank and an upper-case stage and level in `next-steps.md` are `level-unknown` and never reach `adopt_show`; an invalid entry prompt is `launch-prompt-invalid`, and an unparsable kept line falls through to `next-steps.md`; a `bad-stage` error and a per-item exception become a row and the rest of the listing still prints (finding B1); an oversized, symlinked or non-regular `next-steps.md` is never read and gives `next-steps-unreadable` when needed; `ready` is false while either claim file is missing; only `claimed` entries are considered.
T4.AC3: Schema-1 and schema-2 stores (the in-memory migrations of `src/superclaude/cli/issue_watch/record.py`) are read without any change: the store file bytes and modification time are identical before and after.
T4.AC4: Real callers and dependents named: `record.FileStore.load` and `record.StoreError`, `approval_record.adopt_show` and `ApprovalError`, `cycle.read_prompts`, `launch.parse_prompt`, `stage_steps.declared`; none of them is modified by this task.
Global constraints: ## Constraints

- Scope is option (c) of the source (section 1). Governed levels (`worktree`, `full`, `full-submit`) stay with the handoff duty (steps H1 to H10 of `src/superclaude/core/WORKER-CONTRACT.md`) and are only counted by the new command. Out of scope, each its own issue: a scheduler or wake timer (issue 757), any change to `/sc:sweep` or `src/superclaude/cli/sweep/`, any change to watcher launching, to the adoption row schema or to `dispatch.json`, a second claim store, and the proposed verbs of `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`.
- The command is read-only: no write, no lock, no rename, no subprocess, no network, no GitHub or ClickUp call, no migration save. Its output is data and authorizes nothing; claim-status, steps-check, the grant row and `adopt-create` still decide.
- Edit sources only under `src/superclaude/`, `tests/` and `docs/designs/`. The generated project mirrors made by `make sync-dev` are never edited by hand.
- Existing pinned tests must stay green. The wake-order bullet of the contract must stay word for word inside `docs/designs/issue-watcher-status-pipelines.md` (parity test in `tests/skills/test_worker_contract.py`); the step markers `(1) read` of `claim-status`, `(2) Leftover files`, `(3) Stage progress` and `(4) Continuations` keep their order. The write-sign scan of `tests/issue_watch/test_security_invariants.py` (only `complete.py` and `repo_init.py` may contain a write sign), the membership scan of `tests/issue_watch/test_membership_single_path.py`, and the import-boundary scan of `tests/issue_watch/test_module_boundaries.py` all cover the new module and the edited watcher files.
- The closed `report` word set is one module constant with seven words: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief`, `adoption-row-invalid`, `next-steps-unreadable` (source section 4.1) and `worktree-too-large` (source section 5, step 5, which section 4.1 omits). A `worktree-too-large` row carries the `worktree` path in place of an `issue`.
- The live run of source section 10 needs a test issue named by the owner and the outward-action grants of the contract. This plan only prepares its record; no task runs it, and every row stays `Not observed` until a run exists.
Start sha: a702ce29f41c168c6b025fe08a7be00e19eefbe1
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/discover.py b/src/superclaude/cli/issue_pipeline/discover.py
new file mode 100644
index 000000000..fcd2420fd
--- /dev/null
+++ b/src/superclaude/cli/issue_pipeline/discover.py
@@ -0,0 +1,226 @@
+"""The read-only listing the coordinator reads at each wake (issue 770).
+
+``claims`` joins the watcher's claimed entries (``dispatch.json``), the level words of
+the launch prompt vocabulary and the adoption rows of the coordinator's approvals
+directory, and says which level-``none`` claims nobody adopted yet. Its output is
+data: it authorizes nothing, and ``claim-status``, ``steps-check``, the grant row and
+``adopt-create`` still decide. Every printed word comes from a closed set; no issue
+text and no file body is ever returned.
+
+Only reads happen here: ``lstat``, one bounded read of a ``next-steps.md`` and
+``adopt_show`` (which takes no lock). Nothing is written, renamed, locked or run.
+"""
+
+from __future__ import annotations
+
+import os
+import stat
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.issue_watch import cycle, launch, predicates, record
+
+from . import approval_record, stage_steps
+
+SCHEMA = "sc-pending-list/v1"
+
+LEVEL_UNKNOWN = "level-unknown"
+LEVEL_CONFLICT = "level-conflict"
+PROMPT_INVALID = "launch-prompt-invalid"
+STAGE_NO_BRIEF = "stage-no-brief"
+ROW_INVALID = "adoption-row-invalid"
+STEPS_UNREADABLE = "next-steps-unreadable"
+WORKTREE_TOO_LARGE = "worktree-too-large"
+REPORT_WORDS = (
+    LEVEL_UNKNOWN,
+    LEVEL_CONFLICT,
+    PROMPT_INVALID,
+    STAGE_NO_BRIEF,
+    ROW_INVALID,
+    STEPS_UNREADABLE,
+    WORKTREE_TOO_LARGE,
+)
+"""The closed ``report`` word set: six words of the design plus ``worktree-too-large``."""
+
+BRIEF_STAGES = ("research", "spec", "plan", "debug")
+"""The stages of level ``none`` that have a brief row; ``implement`` has none."""
+
+SOURCE_ENTRY = "entry"
+SOURCE_KEPT_LINE = "kept-line"
+SOURCE_NEXT_STEPS = "next-steps"
+
+_CLAIM_FILES = ("issue-summary.md", "next-steps.md")
+
+
+class _Report(Exception):
+    """One claim ends as a ``report`` row; ``word`` is one of ``REPORT_WORDS``."""
+
+    def __init__(self, word: str) -> None:
+        super().__init__(word)
+        self.word = word
+
+
+def claim_file(cwd: str | None, issue: int, name: str) -> tuple[str, Path | None, int]:
+    """``(status, path, size)`` of ``<cwd>/.dev/issues/<issue>/<name>``, by ``lstat`` only.
+
+    ``status`` is ``ok`` for a regular file, ``missing`` when nothing is there (or the
+    ``cwd`` is unknown or not absolute), and ``unreadable`` for a symlink, a non-regular
+    file or a folder on the way that is not a real directory. No file is opened.
+    """
+    if not cwd or not os.path.isabs(cwd):
+        return "missing", None, 0
+    path = Path(cwd)
+    try:
+        for part in (".dev", "issues", str(issue)):
+            path = path / part
+            if not stat.S_ISDIR(os.lstat(path).st_mode):
+                return "unreadable", None, 0
+        path = path / name
+        info = os.lstat(path)
+    except (FileNotFoundError, NotADirectoryError):
+        return "missing", None, 0
+    except OSError:
+        return "unreadable", None, 0
+    if not stat.S_ISREG(info.st_mode):
+        return "unreadable", None, 0
+    return "ok", path, info.st_size
+
+
+def _read_next_steps(cwd: str | None, issue: int) -> str | None:
+    """The text of ``next-steps.md``; ``None`` when there is none to read."""
+    status, path, size = claim_file(cwd, issue, "next-steps.md")
+    if status == "missing":
+        return None
+    if status != "ok" or path is None or size > stage_steps.MAX_BYTES:
+        raise _Report(STEPS_UNREADABLE)
+    try:
+        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
+        try:
+            data = os.read(fd, stage_steps.MAX_BYTES + 1)
+        finally:
+            os.close(fd)
+        if len(data) > stage_steps.MAX_BYTES:
+            raise _Report(STEPS_UNREADABLE)
+        return data.decode("utf-8")
+    except (OSError, UnicodeDecodeError):
+        raise _Report(STEPS_UNREADABLE) from None
+
+
+def _declared(text: str) -> tuple[str | None, str | None]:
+    """``stage_steps.declared``, kept only when each value is in its closed set."""
+    stage, level = stage_steps.declared(text)
+    if stage is not None and stage not in stage_steps.STAGES:
+        raise _Report(LEVEL_UNKNOWN)
+    if level is not None and level not in stage_steps.LEVELS:
+        raise _Report(LEVEL_UNKNOWN)
+    return stage, level
+
+
+def _resolve(
+    entry: record.Entry, kept: dict[str, str]
+) -> tuple[tuple[str, str | None], str]:
+    """``((level, stage), source)`` in the contract order: entry, kept line, next-steps."""
+    n = entry.issue
+    if entry.launch_prompt is not None:
+        parsed = launch.parse_prompt(entry.launch_prompt)
+        if parsed is None:
+            raise _Report(PROMPT_INVALID)
+        return parsed, SOURCE_ENTRY
+    line = launch.parse_prompt(kept.get(str(n)))
+    if line is not None:  # a kept line that does not parse is skipped
+        text = _read_next_steps(entry.launch_cwd, n)
+        if text is not None:
+            stage, level = _declared(text)
+            if (level is not None and level != line[0]) or (
+                stage is not None and line[1] is not None and stage != line[1]
+            ):
+                raise _Report(LEVEL_CONFLICT)
+        return line, SOURCE_KEPT_LINE
+    text = _read_next_steps(entry.launch_cwd, n)
+    if text is None:
+        raise _Report(LEVEL_UNKNOWN)
+    stage, level = _declared(text)
+    if level is None or (level == "none" and stage is None):
+        raise _Report(LEVEL_UNKNOWN)
+    return (level, stage), SOURCE_NEXT_STEPS
+
+
+def _classify(
+    entry: record.Entry, kept: dict[str, str], approvals_dir: Path
+) -> tuple[str, dict[str, Any]]:
+    """``(kind, row)``: ``unadopted``, ``adopted`` or ``governed``; a ``_Report`` otherwise."""
+    n = entry.issue
+    (level, stage), source = _resolve(entry, kept)
+    claimed_at = predicates.format_utc(entry.updated_at)
+    if level != "none":
+        return "governed", {
+            "issue": n,
+            "level": level,
+            "claimed_at": claimed_at,
+            "level_source": source,
+        }
+    if stage == "implement":
+        raise _Report(STAGE_NO_BRIEF)
+    if stage not in BRIEF_STAGES:
+        raise _Report(LEVEL_UNKNOWN)
+    try:
+        row = approval_record.adopt_show(approvals_dir, n, stage)
+    except approval_record.ApprovalError as exc:
+        if exc.reason == "no-row":
+            ready = all(
+                claim_file(entry.launch_cwd, n, name)[0] == "ok"
+                for name in _CLAIM_FILES
+            )
+            return "unadopted", {
+                "issue": n,
+                "stage": stage,
+                "approval_event_id": entry.approval_event_id,
+                "claimed_at": claimed_at,
+                "level_source": source,
+                "ready": ready,
+            }
+        # a bad stage word cannot reach here (the stage is closed); any other refusal
+        # means the row cannot be read, which is never read as absent
+        raise _Report(
+            LEVEL_UNKNOWN if exc.reason == "bad-stage" else ROW_INVALID
+        ) from None
+    except OSError:
+        raise _Report(ROW_INVALID) from None
+    return "adopted", {
+        "issue": n,
+        "stage": stage,
+        "state": row["state"],
+        "updated_at": row["updated_at"],
+        "claimed_at": claimed_at,
+        "level_source": source,
+    }
+
+
+def claims(
+    doc: record.StoreDoc, state_dir: Path, approvals_dir: Path
+) -> dict[str, list[dict[str, Any]]]:
+    """Sort every ``claimed`` entry into ``unadopted``, ``adopted``, ``governed`` or ``report``.
+
+    Entries in any other state are not listed. Trouble with one entry becomes one
+    ``report`` row and never stops the listing. Every list is sorted by issue.
+    """
+    kept = cycle.read_prompts(state_dir)
+    out: dict[str, list[dict[str, Any]]] = {
+        "unadopted": [],
+        "adopted": [],
+        "governed": [],
+        "report": [],
+    }
+    for n in sorted(doc.entries):
+        entry = doc.entries[n]
+        if entry.state != "claimed":
+            continue
+        try:
+            kind, row = _classify(entry, kept, approvals_dir)
+        except _Report as report:
+            out["report"].append({"issue": n, "word": report.word})
+        except Exception:  # one bad entry must not abort the listing
+            out["report"].append({"issue": n, "word": LEVEL_UNKNOWN})
+        else:
+            out[kind].append(row)
+    return out
diff --git a/tests/issue_pipeline/test_discover.py b/tests/issue_pipeline/test_discover.py
new file mode 100644
index 000000000..fbae7792f
--- /dev/null
+++ b/tests/issue_pipeline/test_discover.py
@@ -0,0 +1,682 @@
+"""Issue 770: the read-only listing of unadopted claims and of result and stage files.
+
+``discover.claims`` joins the watcher's claimed entries, the launch prompt words and the
+adoption rows. These tests build real ``record.Entry`` values, real adoption rows
+(``approval_record``) and real files, and patch only the one call a case needs to fail.
+"""
+
+from __future__ import annotations
+
+import ast
+import json
+import os
+import re
+from dataclasses import replace
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.issue_pipeline import approval_record, discover, stage_steps
+from superclaude.cli.issue_watch import cycle, record
+
+NOW = datetime(2026, 12, 4, 5, 0, 0, tzinfo=timezone.utc)
+NOW_TEXT = "2026-12-04T05:00:00Z"
+ROW_TIME = "2026-12-03T00:00:00Z"
+
+
+def entry(n: int, **fields: object) -> record.Entry:
+    base: dict[str, object] = {
+        "issue": n,
+        "state": "claimed",
+        "attempts": 0,
+        "launches": 0,
+        "operation_id": None,
+        "approver_id": 7,
+        "approval_event_id": 1000 + n,
+        "approved_at": NOW,
+        "launch_cwd": None,
+        "launch_login": "bot",
+        "launch_account_id": 5,
+        "consumed_at": None,
+        "pending_at": None,
+        "created_at": NOW,
+        "updated_at": NOW,
+        "lease_expires_at": None,
+        "last_reason": "claimed",
+        "retry_at": None,
+        "launch_prompt": None,
+    }
+    base.update(fields)
+    return record.Entry(**base)  # type: ignore[arg-type]
+
+
+def doc_of(*entries: record.Entry) -> record.StoreDoc:
+    return record.StoreDoc(
+        schema_version=record.SCHEMA_VERSION,
+        created_at=NOW,
+        next_permitted_at=None,
+        last_completed_cycle_at=None,
+        considered={},
+        consumed_log=(),
+        entries={e.issue: e for e in entries},
+        seen_status={},
+        rearmed={},
+    )
+
+
+def prompt(n: int, level: str, stage: str) -> str:
+    return f"/sc:issue --claim {n} --pipeline {level} --stage {stage}"
+
+
+class World:
+    """One state directory, one approvals directory and one worktree folder."""
+
+    def __init__(self, tmp_path: Path) -> None:
+        self.state = tmp_path / "state"
+        self.state.mkdir()
+        self.approvals = tmp_path / "approvals"
+        approval_record.init_dir(self.approvals)
+        self.root = tmp_path / "worktrees"
+        self.root.mkdir()
+
+    def cwd(self, n: int, *, summary: bool = True, steps: str | None = None) -> str:
+        """A worktree for issue ``n`` holding the claim files asked for."""
+        folder = self.root / f"issue-{n}" / ".dev" / "issues" / str(n)
+        folder.mkdir(parents=True)
+        if summary:
+            (folder / "issue-summary.md").write_text("summary")
+        if steps is not None:
+            (folder / "next-steps.md").write_text(steps)
+        return str(self.root / f"issue-{n}")
+
+    def steps_path(self, n: int) -> Path:
+        return self.root / f"issue-{n}" / ".dev" / "issues" / str(n) / "next-steps.md"
+
+    def keep(self, **prompts: str) -> None:
+        (self.state / cycle.PROMPTS_FILE).write_text(
+            json.dumps({k.removeprefix("n"): v for k, v in prompts.items()})
+        )
+
+    def run(self, *entries: record.Entry) -> dict:
+        return discover.claims(doc_of(*entries), self.state, self.approvals)
+
+
+@pytest.fixture
+def world(tmp_path: Path) -> World:
+    return World(tmp_path)
+
+
+def words(out: dict) -> list[tuple[int, str]]:
+    return [(r["issue"], r["word"]) for r in out["report"]]
+
+
+# --- unadopted claims ----------------------------------------------------------------
+
+
+def test_an_unadopted_level_none_claim_lists_with_stage_source_and_ready(world):
+    cwd = world.cwd(9, steps="Stage: spec\nLevel: none\n")
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec"), launch_cwd=cwd))
+    assert out["unadopted"] == [
+        {
+            "issue": 9,
+            "stage": "spec",
+            "approval_event_id": 1009,
+            "claimed_at": NOW_TEXT,
+            "level_source": "entry",
+            "ready": True,
+        }
+    ]
+    assert out["adopted"] == out["governed"] == out["report"] == []
+
+
+@pytest.mark.parametrize("stage", ["research", "spec", "plan", "debug"])
+def test_each_stage_with_a_brief_row_lists_when_unadopted(world, stage):
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", stage)))
+    assert [r["stage"] for r in out["unadopted"]] == [stage]
+
+
+@pytest.mark.parametrize("missing", ["issue-summary.md", "next-steps.md"])
+def test_ready_is_false_while_either_claim_file_is_missing(world, missing):
+    cwd = world.cwd(9, steps="Stage: plan\nLevel: none\n")
+    (world.root / "issue-9" / ".dev" / "issues" / "9" / missing).unlink()
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd))
+    assert [r["ready"] for r in out["unadopted"]] == [False]
+
+
+def test_ready_is_false_for_a_symlinked_or_non_regular_claim_file(world):
+    cwd = world.cwd(9, steps="Stage: plan\nLevel: none\n")
+    folder = world.root / "issue-9" / ".dev" / "issues" / "9"
+    (folder / "issue-summary.md").unlink()
+    (folder / "issue-summary.md").symlink_to(folder / "next-steps.md")
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd))
+    assert [r["ready"] for r in out["unadopted"]] == [False]
+    (folder / "issue-summary.md").unlink()
+    (folder / "issue-summary.md").mkdir()
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd))
+    assert [r["ready"] for r in out["unadopted"]] == [False]
+
+
+def test_a_missing_or_relative_launch_cwd_is_missing_evidence_not_ready(world):
+    for cwd in (None, "relative/path"):
+        out = world.run(
+            entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd)
+        )
+        assert [r["ready"] for r in out["unadopted"]] == [False]
+    out = world.run(entry(9, launch_cwd="relative/path"))
+    assert words(out) == [(9, "level-unknown")]
+
+
+def test_only_claimed_entries_are_considered(world):
+    states = ["pending", "launched", "unknown", "failed", "abandoned"]
+    entries = [
+        entry(n, state=s, launch_prompt=prompt(n, "none", "plan"))
+        for n, s in enumerate(states, start=1)
+    ]
+    out = world.run(*entries)
+    assert out == {"unadopted": [], "adopted": [], "governed": [], "report": []}
+
+
+def test_every_list_is_sorted_by_issue(world):
+    out = world.run(
+        *[entry(n, launch_prompt=prompt(n, "none", "plan")) for n in (12, 3, 40, 9)]
+    )
+    assert [r["issue"] for r in out["unadopted"]] == [3, 9, 12, 40]
+
+
+# --- adoption rows -------------------------------------------------------------------
+
+
+@pytest.mark.parametrize("state", ["reserved", "uncertain", "started"])
+def test_each_adoption_state_is_adopted_and_not_listed(world, state):
+    approval_record.adopt_create(world.approvals, 9, "spec", ROW_TIME)
+    stamp = ROW_TIME
+    if state == "uncertain":
+        stamp = "2026-12-03T01:00:00Z"
+        approval_record.adopt_mark(world.approvals, 9, "spec", "uncertain", None, stamp)
+    if state == "started":
+        stamp = "2026-12-03T02:00:00Z"
+        approval_record.adopt_mark(world.approvals, 9, "spec", "started", "d-1", stamp)
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec")))
+    assert out["unadopted"] == [] and out["report"] == []
+    assert out["adopted"] == [
+        {
+            "issue": 9,
+            "stage": "spec",
+            "state": state,
+            "updated_at": stamp,
+            "claimed_at": NOW_TEXT,
+            "level_source": "entry",
+        }
+    ]
+
+
+def test_an_adoption_row_for_another_stage_does_not_adopt_this_one(world):
+    approval_record.adopt_create(world.approvals, 9, "plan", ROW_TIME)
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec")))
+    assert [r["stage"] for r in out["unadopted"]] == ["spec"]
+
+
+@pytest.mark.parametrize("text", ["{not json", "[]", '{"kind": "adoption"}'])
+def test_an_invalid_adoption_row_is_reported_and_never_read_as_absent(world, text):
+    (world.approvals / "adoption-9-spec.json").write_text(text)
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec")))
+    assert out["unadopted"] == [] and out["adopted"] == []
+    assert words(out) == [(9, "adoption-row-invalid")]
+
+
+def test_a_non_regular_adoption_row_is_reported(world):
+    (world.approvals / "adoption-9-spec.json").mkdir()
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec")))
+    assert words(out) == [(9, "adoption-row-invalid")]
+
+
+# --- levels --------------------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    ("text", "level"),
+    [
+        ("worktree", "worktree"),
+        ("full", "full"),
+        ("full --submit", "full-submit"),
+    ],
+)
+def test_governed_levels_are_counted_and_never_listed_as_unadopted(world, text, level):
+    out = world.run(entry(9, launch_prompt=prompt(9, text, "plan")))
+    assert out["unadopted"] == [] and out["report"] == []
+    assert out["governed"] == [
+        {"issue": 9, "level": level, "claimed_at": NOW_TEXT, "level_source": "entry"}
+    ]
+
+
+def test_a_ready_claim_without_a_stage_is_governed(world):
+    out = world.run(entry(9, launch_prompt="/sc:issue --claim 9 --pipeline worktree"))
+    assert [r["level"] for r in out["governed"]] == ["worktree"]
+
+
+def test_none_with_implement_is_stage_no_brief_from_every_source(world):
+    world.keep(n11=prompt(11, "none", "implement"))
+    cwd12 = world.cwd(12, steps="Stage: implement\nLevel: none\n")
+    out = world.run(
+        entry(10, launch_prompt=prompt(10, "none", "implement")),
+        entry(11),
+        entry(12, launch_cwd=cwd12),
+    )
+    assert out["unadopted"] == []
+    assert words(out) == [
+        (10, "stage-no-brief"),
+        (11, "stage-no-brief"),
+        (12, "stage-no-brief"),
+    ]
+
+
+# --- the three sources ---------------------------------------------------------------
+
+
+def test_the_entry_prompt_beats_the_kept_line(world):
+    world.keep(n9=prompt(9, "worktree", "plan"))
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec")))
+    assert [(r["stage"], r["level_source"]) for r in out["unadopted"]] == [
+        ("spec", "entry")
+    ]
+    assert out["governed"] == []
+
+
+def test_the_kept_line_is_used_when_the_entry_has_no_prompt(world):
+    world.keep(n9=prompt(9, "none", "debug"))
+    out = world.run(entry(9))
+    assert [(r["stage"], r["level_source"]) for r in out["unadopted"]] == [
+        ("debug", "kept-line")
+    ]
+
+
+@pytest.mark.parametrize(
+    "steps",
+    [
+        "Stage: plan\nLevel: none\n",
+        "Stage: plan\n",
+        "Level: none\n",
+        "no declared lines\n",
+    ],
+)
+def test_a_kept_line_that_agrees_with_next_steps_is_trusted(world, steps):
+    world.keep(n9=prompt(9, "none", "plan"))
+    out = world.run(entry(9, launch_cwd=world.cwd(9, steps=steps)))
+    assert [(r["stage"], r["level_source"]) for r in out["unadopted"]] == [
+        ("plan", "kept-line")
+    ]
+
+
+@pytest.mark.parametrize(
+    "steps",
+    [
+        "Stage: spec\nLevel: none\n",
+        "Stage: plan\nLevel: worktree\n",
+        "Stage: spec\n",
+        "Level: full\n",
+        "Level: full --submit\n",
+    ],
+)
+def test_a_kept_line_that_disagrees_with_next_steps_is_level_conflict(world, steps):
+    world.keep(n9=prompt(9, "none", "plan"))
+    out = world.run(entry(9, launch_cwd=world.cwd(9, steps=steps)))
+    assert out["unadopted"] == [] and out["governed"] == []
+    assert words(out) == [(9, "level-conflict")]
+
+
+def test_a_kept_line_that_does_not_parse_falls_through_to_next_steps(world):
+    world.keep(n9="/sc:issue --claim 9 --pipeline none --stage plan --extra")
+    out = world.run(
+        entry(9, launch_cwd=world.cwd(9, steps="Stage: research\nLevel: none\n"))
+    )
+    assert [(r["stage"], r["level_source"]) for r in out["unadopted"]] == [
+        ("research", "next-steps")
+    ]
+
+
+@pytest.mark.parametrize(
+    ("steps", "kind", "expected"),
+    [
+        ("Stage: research\nLevel: none\n", "unadopted", ("research", "next-steps")),
+        ("Stage: spec\nLevel: none \n", "unadopted", ("spec", "next-steps")),
+        (
+            "Stage: debug\nLevel: full --submit\n",
+            "governed",
+            ("full-submit", "next-steps"),
+        ),
+        ("Stage: plan\nLevel: worktree\n", "governed", ("worktree", "next-steps")),
+    ],
+)
+def test_next_steps_is_the_last_source(world, steps, kind, expected):
+    out = world.run(entry(9, launch_cwd=world.cwd(9, steps=steps)))
+    row = out[kind][0]
+    assert (row.get("stage") or row["level"], row["level_source"]) == expected
+
+
+@pytest.mark.parametrize("steps", [None, "Level: none\n", "Stage: plan\n", "text\n"])
+def test_no_usable_source_is_level_unknown(world, steps):
+    out = world.run(entry(9, launch_cwd=world.cwd(9, steps=steps)))
+    assert words(out) == [(9, "level-unknown")]
+
+
+def test_no_prompt_and_no_next_steps_file_is_level_unknown(world):
+    assert words(world.run(entry(9))) == [(9, "level-unknown")]
+
+
+@pytest.mark.parametrize(
+    "bad",
+    [
+        "",
+        "/sc:issue --claim 9 --pipeline bogus --stage plan",
+        "/sc:issue --claim 9 --pipeline none --stage bogus",
+        "/sc:issue --claim 9 --pipeline none",
+        "/sc:issue --claim 9 --pipeline none --stage plan --submit",
+        "run something else",
+    ],
+)
+def test_a_set_but_invalid_entry_prompt_is_launch_prompt_invalid(world, bad):
+    world.keep(n9=prompt(9, "none", "plan"))
+    cwd = world.cwd(9, steps="Stage: plan\nLevel: none\n")
+    out = world.run(entry(9, launch_prompt=bad, launch_cwd=cwd))
+    assert out["unadopted"] == [] and out["governed"] == []
+    assert words(out) == [(9, "launch-prompt-invalid")]
+
+
+# --- values outside the closed sets never reach the adoption lookup -------------------
+
+
+@pytest.fixture
+def lookups(monkeypatch):
+    calls: list[tuple[int, str]] = []
+
+    def spy(directory, issue, stage):
+        calls.append((issue, stage))
+        raise approval_record.ApprovalError("no-row")
+
+    monkeypatch.setattr(approval_record, "adopt_show", spy)
+    return calls
+
+
+@pytest.mark.parametrize(
+    "steps",
+    [
+        "Stage: bogus\nLevel: none\n",
+        "Stage:\nLevel: none\n",
+        "Stage: Spec\nLevel: none\n",
+        "Stage: PLAN\nLevel: none\n",
+        "Stage: spec\nLevel: bogus\n",
+        "Stage: spec\nLevel:\n",
+        "Stage: spec\nLevel: None\n",
+        "Stage: spec\nLevel: FULL\n",
+        "Stage: spec\nLevel: full-submit-x\n",
+    ],
+)
+def test_an_unknown_blank_or_upper_case_value_in_next_steps_never_reaches_adopt_show(
+    world, lookups, steps
+):
+    cwd = world.cwd(9, steps=steps)
+    out = world.run(entry(9, launch_cwd=cwd))
+    assert words(out) == [(9, "level-unknown")]
+    world.keep(n9=prompt(9, "none", "spec"))  # the same bad file beside a kept line
+    out = world.run(entry(9, launch_cwd=cwd))
+    assert words(out) == [(9, "level-unknown")]
+    assert lookups == []
+
+
+def test_a_bad_stage_error_and_any_other_per_item_failure_become_rows(
+    world, monkeypatch
+):
+    def fake(directory, issue, stage):
+        if issue == 9:
+            raise approval_record.ApprovalError("bad-stage")
+        if issue == 10:
+            raise RuntimeError("boom")
+        if issue == 11:
+            raise OSError("denied")
+        if issue == 12:
+            raise approval_record.ApprovalError("unexpected")
+        raise approval_record.ApprovalError("no-row")
+
+    monkeypatch.setattr(approval_record, "adopt_show", fake)
+    out = world.run(
+        *[entry(n, launch_prompt=prompt(n, "none", "plan")) for n in range(9, 14)]
+    )
+    assert words(out) == [
+        (9, "level-unknown"),
+        (10, "level-unknown"),
+        (11, "adoption-row-invalid"),
+        (12, "adoption-row-invalid"),
+    ]
+    assert [r["issue"] for r in out["unadopted"]] == [13]  # the rest still prints
+
+
+def test_a_failing_entry_does_not_stop_the_listing(world, monkeypatch):
+    monkeypatch.setattr(
+        discover.predicates,
+        "format_utc",
+        lambda value: (_ for _ in ()).throw(ValueError("naive")),
+    )
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "plan")))
+    assert words(out) == [(9, "level-unknown")]
+
+
+# --- next-steps.md that cannot be read ------------------------------------------------
+
+
+def _break_next_steps(world: World, kind: str) -> str:
+    cwd = world.cwd(9)
+    path = world.steps_path(9)
+    if kind == "oversize":
+        path.write_text("Stage: plan\nLevel: none\n" + "x" * stage_steps.MAX_BYTES)
+    elif kind == "symlink":
+        target = path.parent / "real.md"
+        target.write_text("Stage: plan\nLevel: none\n")
+        path.symlink_to(target)
+    elif kind == "directory":
+        path.mkdir()
+    elif kind == "not-utf8":
+        path.write_bytes(b"Stage: plan\n\xff\xfe\nLevel: none\n")
+    elif kind == "linked-folder":
+        target_dir = world.root / "elsewhere" / "9"
+        target_dir.mkdir(parents=True)
+        (target_dir / "next-steps.md").write_text("Stage: plan\nLevel: none\n")
+        issues = world.root / "issue-9" / ".dev" / "issues"
+        (issues / "9" / "issue-summary.md").unlink()
+        (issues / "9").rmdir()
+        (issues / "9").symlink_to(target_dir)
+    return cwd
+
+
+@pytest.mark.parametrize(
+    "kind", ["oversize", "symlink", "directory", "not-utf8", "linked-folder"]
+)
+def test_an_unreadable_next_steps_is_never_read_and_is_reported_when_needed(
+    world, monkeypatch, kind
+):
+    cwd = _break_next_steps(world, kind)
+    opened: list[str] = []
+    real_open = os.open
+
+    def spy(path, flags, *args, **kwargs):
+        opened.append(str(path))
+        return real_open(path, flags, *args, **kwargs)
+
+    monkeypatch.setattr(os, "open", spy)
+    out = world.run(entry(9, launch_cwd=cwd))  # no prompt: the file is needed
+    assert words(out) == [(9, "next-steps-unreadable")]
+    if kind != "not-utf8":  # the others are refused before any open
+        assert opened == []
+    world.keep(n9=prompt(9, "none", "plan"))  # a kept line needs the file to be checked
+    out = world.run(entry(9, launch_cwd=cwd))
+    assert words(out) == [(9, "next-steps-unreadable")]
+
+
+@pytest.mark.parametrize("kind", ["oversize", "symlink", "directory", "linked-folder"])
+def test_a_valid_entry_prompt_never_reads_next_steps(world, monkeypatch, kind):
+    cwd = _break_next_steps(world, kind)
+    opened: list[str] = []
+    real_open = os.open
+    monkeypatch.setattr(
+        os,
+        "open",
+        lambda p, f, *a, **k: opened.append(str(p)) or real_open(p, f, *a, **k),
+    )
+    out = world.run(entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd))
+    assert [r["stage"] for r in out["unadopted"]] == ["plan"]
+    assert opened == []
+
+
+# --- the real store, the old schemas and the read-only promise -------------------------
+
+_T = NOW_TEXT
+_STORE_V1 = {
+    "schema_version": 1,
+    "created_at": _T,
+    "next_permitted_at": None,
+    "last_completed_cycle_at": None,
+    "considered": {},
+    "consumed_log": [],
+    "entries": {},
+}
+
+
+def _raw_entry(n: int) -> dict:
+    keys = (
+        "operation_id approver_id approval_event_id approved_at launch_cwd "
+        "launch_login launch_account_id consumed_at pending_at lease_expires_at"
+    ).split()
+    raw: dict = {k: None for k in keys}
+    raw.update(
+        issue=n,
+        state="claimed",
+        attempts=0,
+        launches=0,
+        created_at=_T,
+        updated_at=_T,
+        last_reason="claimed",
+        approval_event_id=77,
+    )
+    return raw
+
+
+@pytest.mark.parametrize("version", [1, 2])
+def test_an_older_store_is_read_and_its_bytes_and_time_do_not_change(world, version):
+    raw = {**_STORE_V1, "entries": {"9": _raw_entry(9)}}
+    if version == 2:
+        raw = {**raw, "schema_version": 2, "seen_status": {}, "rearmed": {}}
+    path = world.state / record.STORE_FILE
+    path.write_text(json.dumps(raw, sort_keys=True, indent=2))
+    world.keep(n9=prompt(9, "none", "research"))
+    before = (path.read_bytes(), path.stat().st_mtime_ns)
+    names = sorted(p.name for p in world.state.iterdir())
+    doc = record.FileStore(world.state).load()
+    out = discover.claims(doc, world.state, world.approvals)
+    assert [
+        (r["issue"], r["stage"], r["approval_event_id"]) for r in out["unadopted"]
+    ] == [(9, "research", 77)]
+    assert (path.read_bytes(), path.stat().st_mtime_ns) == before
+    assert sorted(p.name for p in world.state.iterdir()) == names
+
+
+def test_the_closed_report_words_are_seven_and_every_row_uses_one(world):
+    assert len(discover.REPORT_WORDS) == 7 and len(set(discover.REPORT_WORDS)) == 7
+    assert set(discover.REPORT_WORDS) == {
+        "level-unknown",
+        "level-conflict",
+        "launch-prompt-invalid",
+        "stage-no-brief",
+        "adoption-row-invalid",
+        "next-steps-unreadable",
+        "worktree-too-large",
+    }
+    (world.approvals / "adoption-4-plan.json").write_text("junk")
+    world.keep(n5=prompt(5, "none", "plan"))
+    out = world.run(
+        entry(1),
+        entry(2, launch_prompt="junk"),
+        entry(3, launch_prompt=prompt(3, "none", "implement")),
+        entry(4, launch_prompt=prompt(4, "none", "plan")),
+        entry(5, launch_cwd=world.cwd(5, steps="Stage: spec\nLevel: none\n")),
+    )
+    assert {r["word"] for r in out["report"]} == set(discover.REPORT_WORDS) - {
+        "next-steps-unreadable",
+        "worktree-too-large",
+    }
+
+
+_FORBIDDEN_IMPORTS = {
+    "subprocess",
+    "socket",
+    "urllib",
+    "http",
+    "requests",
+    "shutil",
+    "tempfile",
+}
+_FORBIDDEN_CALLS = {
+    "save",
+    "lock",
+    "adopt_create",
+    "adopt_mark",
+    "init_dir",
+    "write_text",
+    "write_bytes",
+    "rename",
+    "replace",
+    "unlink",
+    "remove",
+    "mkdir",
+    "makedirs",
+    "system",
+    "Popen",
+    "run",
+    "fsync",
+    "chmod",
+}
+
+
+def test_the_module_imports_no_process_or_network_and_calls_no_writer():
+    source = Path(discover.__file__).read_text("utf-8")
+    tree = ast.parse(source)
+    imported: set[str] = set()
+    called: set[str] = set()
+    for node in ast.walk(tree):
+        if isinstance(node, ast.Import):
+            imported |= {a.name.split(".")[0] for a in node.names}
+        elif isinstance(node, ast.ImportFrom) and node.module:
+            imported.add(node.module.split(".")[0])
+        elif isinstance(node, ast.Call):
+            func = node.func
+            called.add(
+                func.attr
+                if isinstance(func, ast.Attribute)
+                else getattr(func, "id", "")
+            )
+    assert not imported & _FORBIDDEN_IMPORTS
+    assert not called & _FORBIDDEN_CALLS
+    # no write flag is ever passed to os.open: its only flags are the read-only pair
+    flags = re.findall(r"os\.O_[A-Z_]+", source)
+    assert set(flags) <= {"os.O_RDONLY", "os.O_NOFOLLOW"}
+    assert not re.search(r"""["'](POST|PUT|PATCH|DELETE)["']""", source)
+
+
+def test_a_claims_run_changes_nothing_on_disk(world):
+    cwd = world.cwd(9, steps="Stage: spec\nLevel: none\n")
+    world.keep(n9=prompt(9, "none", "spec"))
+    (world.approvals / "adoption-8-plan.json").write_text("junk")
+
+    def snapshot() -> list[tuple[str, int, int]]:
+        return sorted(
+            (str(p), p.lstat().st_size, p.lstat().st_mtime_ns)
+            for root in (world.state, world.approvals, world.root)
+            for p in [root, *root.rglob("*")]
+        )
+
+    before = snapshot()
+    world.run(
+        entry(9, launch_cwd=cwd),
+        entry(8, launch_prompt=prompt(8, "none", "plan")),
+        replace(entry(7), launch_prompt=None),
+    )
+    assert snapshot() == before

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:54:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-770
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-770
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): `discover.py` and its test file are new, so nothing imports them yet (Task 5 and Task 6 add the importers). The module only reads these existing symbols and edits none of them: `record.Entry`/`record.StoreDoc`, `approval_record.adopt_show` and `approval_record.ApprovalError`, `cycle.read_prompts`, `launch.parse_prompt`, `predicates.format_utc`, `stage_steps.declared`, `stage_steps.STAGES`, `LEVELS` and `MAX_BYTES`. `record.FileStore.load` and `record.StoreError` are used by Task 5 and by the store test in the diff. Task 4 verification run: `uv run pytest tests/issue_pipeline tests/issue_watch -q` gave 5069 passed, which includes `tests/issue_watch/test_security_invariants.py` (the write-sign scan over `src/superclaude/cli/issue_pipeline/*.py`), `tests/issue_watch/test_membership_single_path.py` and `tests/issue_watch/test_module_boundaries.py` with the new file present.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
