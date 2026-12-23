7422ec299fcc81705f8c905111e3aa503ac13cbf
Review one task for spec compliance.

Task brief: ## Task 3: Replace the exact 755 assertion in `tests/hooks/test_ask_format_check.py`. In `test_the_script_is_executable_and_stored_as_755` (the function that holds `mode = stat.S_IMODE(HOOK.stat().st_mode)` and `assert mode == 0o755`), replace those two lines with `assert_git_executable(HOOK)` imported from `tests.hooks.git_mode`. Keep `assert os.access(HOOK, os.X_OK)` and the function name. Remove the `stat` import only if nothing else in the file uses it. Acceptance criteria: T3.AC1 The function no longer compares the on-disk mode with `0o755` and still asserts `os.access(HOOK, os.X_OK)`. T3.AC2 `uv run pytest tests/hooks/test_ask_format_check.py -v` passes in this worktree and when the file set is copied under `umask 077` so the hook is 700 on disk. T3.AC3 If git stores the hook as 100644, or the owner execute bit is removed, the function fails (shown by Task 2's cases for the same helper). T3.AC4 `make lint` reports no new finding for the file.
Global constraints: Test-only change: do not edit `src/superclaude/hooks/scripts/ask-format-check.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` or their file modes. Do not change tests that create or install their own files and compare exact modes (`tests/hooks/test_launch_level_pre_push.py`, `tests/skills/test_issue_l2_install.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/engine/*`, `tests/cli/test_coordinator_standing_store.py`, `tests/issue_watch/*`), nor the `os.access(..., os.X_OK)` checks on other tracked hooks; they already pass when the owner can execute. Never run `chmod` on a tracked script to make a test pass. Do not touch anything under `.claude/`.
Start sha: 7422ec299fcc81705f8c905111e3aa503ac13cbf
Diff against the start snapshot: diff --git a/tests/hooks/test_ask_format_check.py b/tests/hooks/test_ask_format_check.py
--- a/tests/hooks/test_ask_format_check.py
+++ b/tests/hooks/test_ask_format_check.py
@@ -11,12 +11,13 @@ import json
 import os
 import re
 import shutil
-import stat
 import subprocess
 from pathlib import Path
 
 import pytest
 
+from tests.hooks.git_mode import assert_git_executable
+
 HOOK = (
@@ -182,8 +183,7 @@ FILE_BLOCK = (
 def test_the_script_is_executable_and_stored_as_755():
-    mode = stat.S_IMODE(HOOK.stat().st_mode)
-    assert mode == 0o755
+    assert_git_executable(HOOK)
     assert os.access(HOOK, os.X_OK)
Implementer notes for context, verify them yourself: the implementer ran the test file twice, once with the hook at 755 and once with the hook temporarily set to mode 700 on disk to simulate a umask 077 checkout, then set it back to 755 at once (the hook's final mode is 755 and git's stored mode 100755 never changed; this simulation is not a chmod made to make a test pass). Logs: `/home/coder/workspaces/worktrees/IronClaude/issue-1639/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-205726/artifacts/t3-test.log` (80 passed), `.../artifacts/t3-test-mode700.log` (80 passed, hook at 700) and `.../artifacts/t3-lint.log` (ruff check). Codegraph context: index_state: stale, checked_at: 2026-12-22T21:03:22Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1639, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1639. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: dependents of the changed function outside the touched set: none (pytest collects it); `stat` has no other use in the file.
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
