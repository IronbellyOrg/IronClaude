d5879f2112087081145b500e9bb54860a0d00636
Review one task for spec compliance.

Task brief: ## Task 10: Add rule D1 to `_classify` in `discover.py` with tests in `test_discover.py`

Depends on: Task 4

Edit `src/superclaude/cli/issue_pipeline/discover.py`. In `_classify` (line 150), after `adopt_show` returns a row at line 169: when `row["state"] == "settled"` and both `issue-summary.md` and `next-steps.md` come back `ok` from `claim_file` (lines 65 to 88) with `os.lstat(path).st_mtime_ns` strictly greater than `(calendar.timegm(time.strptime(row["created_at"], "%Y-%m-%dT%H:%M:%SZ")) + 1) * 10**9`, return `unadopted` with the existing field set and `ready: true`; otherwise return the existing `adopted` row. An `OSError` on the second `lstat`, or a `created_at` that does not parse, leaves the claim `adopted`. Put the comparison in a small private helper taking the working folder, the issue and `created_at`. Do not use `claimed_at`, `datetime.replace` (a forbidden call name, `tests/issue_pipeline/test_discover.py` lines 622 to 641, which also forbids `str.replace` and other call names there) or any lock or write; add `lstat` mtimes to the module docstring's list of what is read, and state the one-clock limit in the module docstring: the rule compares claim file times with the coordinator's `created_at` stamp, so a coordinator clock behind the filesystem clock makes original claim files read as a later claim (the plan has no Risks section, so the docstring is the home of this limit). Write the tests first in `tests/issue_pipeline/test_discover.py`, with `os.utime` on the claim files; tests build settled rows through the public `adopt_mark` of Task 3.

Acceptance criteria:
- Tests show: both files newer than `created_at` plus one second gives `unadopted` with `ready: true` (the `os.utime` case); one new and one old file stays `adopted`; both older stays `adopted`; a file exactly at `created_at` plus one second stays `adopted` (strict); a re-claim made while round 1 still ran (settle later than the re-claim) gives `unadopted`; a second `lstat` `OSError` stays `adopted`; an unparseable `created_at` stays `adopted`.
- A test pins the one-clock behaviour: with a `created_at` ahead of the claim files' times by more than one second the claim stays `adopted`, and with the coordinator clock behind (claim files newer than a `created_at` that predates them by more than a second) it reads `unadopted`, and the module docstring states this limit.
- The pinned `adopted` row in `test_each_adoption_state_is_adopted_and_not_listed` (test_discover.py near lines 207 to 216) is unchanged for the other states, and the AST read-only test (lines 622 to 662) stays green.
- `_classify` still has the callers `claims` (line 201) and the `pending-list` verb (`pending_list_command` in `src/superclaude/cli/issue_pipeline/cli.py` line 1058) unchanged.
- Red and green logs `./artifacts/t10-red.log` and `./artifacts/t10-green.log` exist.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/discover.py:169

Acceptance criterion ids (in source order):
T10.AC1: Tests show: both files newer than `created_at` plus one second gives `unadopted` with `ready: true` (the `os.utime` case); one new and one old file stays `adopted`; both older stays `adopted`; a file exactly at `created_at` plus one second stays `adopted` (strict); a re-claim made while round 1 still ran (settle later than the re-claim) gives `unadopted`; a second `lstat` `OSError` stays `adopted`; an unparseable `created_at` stays `adopted`.
T10.AC2: A test pins the one-clock behaviour: with a `created_at` ahead of the claim files' times by more than one second the claim stays `adopted`, and with the coordinator clock behind (claim files newer than a `created_at` that predates them by more than a second) it reads `unadopted`, and the module docstring states this limit.
T10.AC3: The pinned `adopted` row in `test_each_adoption_state_is_adopted_and_not_listed` (test_discover.py near lines 207 to 216) is unchanged for the other states, and the AST read-only test (lines 622 to 662) stays green.
T10.AC4: `_classify` still has the callers `claims` (line 201) and the `pending-list` verb (`pending_list_command` in `src/superclaude/cli/issue_pipeline/cli.py` line 1058) unchanged.
T10.AC5: Red and green logs `./artifacts/t10-red.log` and `./artifacts/t10-green.log` exist.
T10.AC6: Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/discover.py:169
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: d5879f2112087081145b500e9bb54860a0d00636
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/discover.py b/src/superclaude/cli/issue_pipeline/discover.py
index 066393ed3..c80d05596 100644
--- a/src/superclaude/cli/issue_pipeline/discover.py
+++ b/src/superclaude/cli/issue_pipeline/discover.py
@@ -7,15 +7,27 @@ data: it authorizes nothing, and ``claim-status``, ``steps-check``, the grant ro
 ``adopt-create`` still decide. Every printed word comes from a closed set; no issue
 text and no file body is ever returned.
 
-Only reads happen here: ``lstat``, one bounded read of a ``next-steps.md`` and
+Only reads happen here: ``lstat`` (the type, the size and, for rule D1 below, the
+modification time of the two claim files), one bounded read of a ``next-steps.md`` and
 ``adopt_show`` (which takes no lock). Nothing is written, renamed, locked or run.
+
+Rule D1 (issue 1626): a claim whose latest adoption round is ``settled`` is listed
+``unadopted`` again, with ``ready: true``, when both claim files were written after that
+round was reserved (their ``lstat`` modification time is later than the row's
+``created_at`` plus one second); otherwise it stays ``adopted``. The rule compares a
+file-system time with the coordinator's own ``created_at`` stamp, so the one clock limit
+applies: a coordinator clock behind the file-system clock makes the original claim files
+read as a later claim, and one ahead of it hides a later claim until the files are newer
+than the stamp. It only lists; ``adopt-create`` and its own refusals still decide.
 """
 
 from __future__ import annotations
 
+import calendar
 import os
 import re
 import stat
+import time
 from collections import Counter
 from pathlib import Path
 from typing import Any
@@ -147,6 +159,30 @@ def _resolve(
     return (level, stage), SOURCE_NEXT_STEPS
 
 
+def _claimed_again(cwd: str | None, issue: int, created_at: str) -> bool:
+    """Rule D1: both claim files are newer than ``created_at`` plus one second (strictly).
+
+    ``False`` when a file is not a regular file there, when its second ``lstat`` fails
+    or when ``created_at`` is no date: the claim then stays ``adopted``.
+    """
+    try:
+        cutoff = (
+            calendar.timegm(time.strptime(created_at, "%Y-%m-%dT%H:%M:%SZ")) + 1
+        ) * 10**9
+    except (ValueError, OverflowError):
+        return False
+    for name in _CLAIM_FILES:
+        status, path, _size = claim_file(cwd, issue, name)
+        if status != "ok" or path is None:
+            return False
+        try:
+            if os.lstat(path).st_mtime_ns <= cutoff:
+                return False
+        except OSError:
+            return False
+    return True
+
+
 def _classify(
     entry: record.Entry, kept: dict[str, str], approvals_dir: Path
 ) -> tuple[str, dict[str, Any]]:
@@ -188,6 +224,17 @@ def _classify(
         ) from None
     except OSError:
         raise _Report(ROW_INVALID) from None
+    if row["state"] == "settled" and _claimed_again(
+        entry.launch_cwd, n, row["created_at"]
+    ):
+        return "unadopted", {
+            "issue": n,
+            "stage": stage,
+            "approval_event_id": entry.approval_event_id,
+            "claimed_at": claimed_at,
+            "level_source": source,
+            "ready": True,
+        }
     return "adopted", {
         "issue": n,
         "stage": stage,
diff --git a/tests/issue_pipeline/test_discover.py b/tests/issue_pipeline/test_discover.py
index c110a6dd3..ed14c2343 100644
--- a/tests/issue_pipeline/test_discover.py
+++ b/tests/issue_pipeline/test_discover.py
@@ -9,12 +9,14 @@ from __future__ import annotations
 
 import ast
 import builtins
+import calendar
 import contextlib
 import json
 import os
 import re
 import socket
 import subprocess
+import time
 from collections.abc import Iterator
 from dataclasses import replace
 from datetime import datetime, timedelta, timezone
@@ -222,6 +224,152 @@ def test_an_adoption_row_for_another_stage_does_not_adopt_this_one(world):
     assert [r["stage"] for r in out["unadopted"]] == ["spec"]
 
 
+# --- issue 1626 Task 10: rule D1, a settled round and a later claim ---------------------------
+
+
+def _epoch(text: str) -> int:
+    return calendar.timegm(time.strptime(text, "%Y-%m-%dT%H:%M:%SZ"))
+
+
+def _settle(world: World, n: int, stage: str, created: str, settled: str | None = None):
+    """Round 1 of (n, stage): reserved at ``created``, started, then settled at ``settled``."""
+    approval_record.adopt_create(world.approvals, n, stage, created)
+    approval_record.adopt_mark(world.approvals, n, stage, "started", "d-1", created)
+    approval_record.adopt_mark(
+        world.approvals, n, stage, "settled", "d-1", settled or created
+    )
+
+
+def _stamp_claim_files(world: World, n: int, *when_ns: int) -> None:
+    """Set the modification time of ``issue-summary.md`` and ``next-steps.md`` (in that order)."""
+    folder = world.root / f"issue-{n}" / ".dev" / "issues" / str(n)
+    for name, ns in zip(("issue-summary.md", "next-steps.md"), when_ns):
+        os.utime(folder / name, ns=(ns, ns))
+
+
+def _claim(world: World):
+    cwd = world.cwd(9, steps="Stage: plan\nLevel: none\n")
+    return entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd)
+
+
+def test_both_claim_files_newer_than_the_settled_round_make_the_claim_unadopted_again(
+    world,
+):
+    claim = _claim(world)
+    _settle(world, 9, "plan", ROW_TIME)
+    newer = (_epoch(ROW_TIME) + 2) * 10**9
+    _stamp_claim_files(world, 9, newer, newer)
+    out = world.run(claim)
+    assert out["adopted"] == [] and out["report"] == []
+    assert out["unadopted"] == [
+        {
+            "issue": 9,
+            "stage": "plan",
+            "approval_event_id": 1009,
+            "claimed_at": NOW_TEXT,
+            "level_source": "entry",
+            "ready": True,
+        }
+    ]
+
+
+def test_one_new_and_one_old_claim_file_stay_adopted(world):
+    claim = _claim(world)
+    _settle(world, 9, "plan", ROW_TIME)
+    old = (_epoch(ROW_TIME) - 60) * 10**9
+    new = (_epoch(ROW_TIME) + 60) * 10**9
+    for pair in ((new, old), (old, new), (old, old)):
+        _stamp_claim_files(world, 9, *pair)
+        out = world.run(claim)
+        assert out["unadopted"] == []
+        assert [(r["state"], r["stage"]) for r in out["adopted"]] == [
+            ("settled", "plan")
+        ]
+
+
+def test_a_file_exactly_one_second_after_created_at_stays_adopted_and_one_ns_more_does_not(
+    world,
+):
+    claim = _claim(world)
+    _settle(world, 9, "plan", ROW_TIME)
+    edge = (_epoch(ROW_TIME) + 1) * 10**9
+    _stamp_claim_files(world, 9, edge, edge)  # strictly greater is required
+    assert world.run(claim)["unadopted"] == []
+    _stamp_claim_files(world, 9, edge + 1, edge + 1)
+    assert [r["ready"] for r in world.run(claim)["unadopted"]] == [True]
+
+
+def test_a_re_claim_made_while_round_1_still_ran_is_unadopted_after_the_settle(world):
+    claim = _claim(world)
+    # the round was reserved at ROW_TIME; the settle came an hour later; the re-claim wrote
+    # its files ten minutes after the reservation, so created_at, not the settle time, decides
+    _settle(world, 9, "plan", ROW_TIME, "2026-12-03T01:00:00Z")
+    during = (_epoch(ROW_TIME) + 600) * 10**9
+    _stamp_claim_files(world, 9, during, during)
+    assert [r["issue"] for r in world.run(claim)["unadopted"]] == [9]
+
+
+def test_a_second_lstat_oserror_leaves_the_claim_adopted(world, monkeypatch):
+    claim = _claim(world)
+    _settle(world, 9, "plan", ROW_TIME)
+    newer = (_epoch(ROW_TIME) + 2) * 10**9
+    _stamp_claim_files(world, 9, newer, newer)
+    real = os.lstat
+    seen: dict[str, int] = {}
+
+    def second_fails(path, *args, **kwargs):
+        text = str(path)
+        if text.endswith("issue-summary.md"):
+            seen[text] = seen.get(text, 0) + 1
+            if (
+                seen[text] == 2
+            ):  # the first lstat is claim_file's, the second the rule's
+                raise PermissionError("denied")
+        return real(path, *args, **kwargs)
+
+    monkeypatch.setattr(discover.os, "lstat", second_fails)
+    out = world.run(claim)
+    assert out["unadopted"] == [] and out["report"] == []
+    assert [r["state"] for r in out["adopted"]] == ["settled"]
+    assert any(count >= 2 for count in seen.values())
+
+
+def test_an_unparseable_created_at_leaves_the_claim_adopted(world):
+    claim = _claim(world)
+    row = {
+        "kind": "adoption",
+        "issue": 9,
+        "stage": "plan",
+        "state": "settled",
+        "dispatch_id": "d-1",
+        "created_at": "2026-13-45T00:00:00Z",  # fits the stored pattern, is no date
+        "updated_at": ROW_TIME,
+    }
+    approval_record._write_row(world.approvals / "adoption-9-plan.json", row)
+    newer = (_epoch(ROW_TIME) + 2) * 10**9
+    _stamp_claim_files(world, 9, newer, newer)
+    out = world.run(claim)
+    assert out["unadopted"] == [] and out["report"] == []
+    assert [r["state"] for r in out["adopted"]] == ["settled"]
+
+
+def test_the_one_clock_limit_is_pinned_in_both_directions_and_stated(world):
+    claim = _claim(world)
+    _settle(world, 9, "plan", ROW_TIME)
+    created = _epoch(ROW_TIME)
+    # coordinator clock ahead: created_at is later than both claim files, claim stays adopted
+    ahead = (created - 120) * 10**9
+    _stamp_claim_files(world, 9, ahead, ahead)
+    assert world.run(claim)["unadopted"] == []
+    # coordinator clock behind the filesystem: a created_at that predates the (original)
+    # claim files by more than a second reads those files as a later claim
+    behind = (created + 120) * 10**9
+    _stamp_claim_files(world, 9, behind, behind)
+    assert [r["issue"] for r in world.run(claim)["unadopted"]] == [9]
+    doc = discover.__doc__ or ""
+    assert "one clock" in doc and "created_at" in doc and "lstat" in doc
+
+
 @pytest.mark.parametrize("text", ["{not json", "[]", '{"kind": "adoption"}'])
 def test_an_invalid_adoption_row_is_reported_and_never_read_as_absent(world, text):
     (world.approvals / "adoption-9-spec.json").write_text(text)

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): _classify (src/superclaude/cli/issue_pipeline/discover.py) has one caller, claims (discover.py), which the pending-list verb (pending_list_command in src/superclaude/cli/issue_pipeline/cli.py) calls through build; their signatures and the row shapes are unchanged: the new unadopted row has the same six keys as the existing no-row unadopted row. The new helper _claimed_again calls claim_file and os.lstat only (no call name of the read-only AST test's forbidden set: tests/issue_pipeline/test_discover.py test_the_module_imports_no_process_or_network_and_calls_no_writer). The new tests build settled rows through the public adopt_create and adopt_mark of the approval record module, plus one hand-written row for the unparseable created_at case. All of tests/issue_pipeline passes (t10-green.log).
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t10-red.log and t10-green.log (a green-only task has only the green log) in the same folder.
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
