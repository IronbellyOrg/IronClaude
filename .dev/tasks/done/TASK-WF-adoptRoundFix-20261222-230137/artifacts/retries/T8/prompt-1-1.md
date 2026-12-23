f3e5037ff938aeaafaae03c30b274f5bdd326745
Review one task for spec compliance.

Task brief: ## Task 8: Add the crash test for round 2 in `test_approval_crash.py`

Depends on: Task 4

Edit `tests/issue_pipeline/test_approval_crash.py`. Add a test that kills the creating process after the round-2 reserve and shows the retry gives `uncertain-launch` and never creates a round 3. Keep the exact-count assertion near line 86 valid for round-1 cases. This task is green-only.

Acceptance criteria:
- The new crash test passes, `test_a_kill_between_worker_start_and_adopt_mark_blocks_a_second_start` and `test_a_killed_record_create_is_on_disk_as_recorded` stay green.
- After the retry the folder holds the round-1 file and the `.r2` file only.
- Green log `./artifacts/t8-green.log` exists (green-only, no red run).

Acceptance criterion ids (in source order):
T8.AC1: The new crash test passes, `test_a_kill_between_worker_start_and_adopt_mark_blocks_a_second_start` and `test_a_killed_record_create_is_on_disk_as_recorded` stay green.
T8.AC2: After the retry the folder holds the round-1 file and the `.r2` file only.
T8.AC3: Green log `./artifacts/t8-green.log` exists (green-only, no red run).
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: f3e5037ff938aeaafaae03c30b274f5bdd326745
Diff against the start snapshot: diff --git a/tests/issue_pipeline/test_approval_crash.py b/tests/issue_pipeline/test_approval_crash.py
index f86b904aa..667303f6f 100644
--- a/tests/issue_pipeline/test_approval_crash.py
+++ b/tests/issue_pipeline/test_approval_crash.py
@@ -6,6 +6,7 @@ and is killed before its caller can proceed; the parent then reads the disk.
 
 from __future__ import annotations
 
+import os
 import subprocess
 import sys
 from pathlib import Path
@@ -59,6 +60,35 @@ def test_a_kill_between_worker_start_and_adopt_mark_blocks_a_second_start(
         raise AssertionError("a second start was allowed")
 
 
+def test_a_kill_after_the_round_2_reserve_blocks_a_second_start_and_makes_no_round_3(
+    tmp_path: Path,
+) -> None:
+    """Issue 1626 Task 8 (green-only: the settle step and the round helpers exist)."""
+    d = tmp_path / "e"
+    ar.init_dir(d)
+    ar.adopt_create(d, 9, "plan", T)
+    ar.adopt_mark(d, 9, "plan", "started", "ctx_1", T)
+    ar.adopt_mark(d, 9, "plan", "settled", "ctx_1", T)
+    _killed_after(
+        f"ar.adopt_create(d, 9, 'plan', {T!r})", d
+    )  # round 2 reserved, worker-start ran, adopt-mark never did
+    row = ar.adopt_show(d, 9, "plan")
+    assert (row["round"], row["state"]) == (2, "reserved")
+    try:
+        ar.adopt_create(d, 9, "plan", T)
+    except ar.ApprovalError as exc:
+        assert exc.reason == "uncertain-launch"
+    else:
+        raise AssertionError("a second start of round 2 was allowed")
+    # no round 3: the adoption files are the round-1 file and the .r2 file only (plus lock)
+    assert sorted(os.listdir(d)) == [
+        "adoption-9-plan.json",
+        "adoption-9-plan.r2.json",
+        "lock",
+    ]
+    assert len(list(d.glob("adoption-*.json"))) == 2
+
+
 def test_duplicate_approval_and_a_crash_before_the_reply_give_at_most_one_instruction(
     tmp_path: Path,
 ) -> None:

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): this task edits only tests/issue_pipeline/test_approval_crash.py (it also adds `import os`); no source file changes. The green-only exemption of the plan's Constraints applies (the settle step and the round helpers exist when the task runs). The existing crash tests (test_a_kill_between_worker_start_and_adopt_mark_blocks_a_second_start and test_a_killed_record_create_is_on_disk_as_recorded) are unchanged and all of tests/issue_pipeline passes (t8-green.log). The plan's "round-1 file and the .r2 file only" check is written as the adoption files plus the lock file, which init_dir always creates.
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t8-red.log and t8-green.log (a green-only task has only the green log) in the same folder.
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
