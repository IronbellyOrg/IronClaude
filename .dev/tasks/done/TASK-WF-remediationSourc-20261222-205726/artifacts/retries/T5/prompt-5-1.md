e9c094d32f60f73b0fd4dc2fe6933bfe4abaf613
Review one task for spec compliance.

Task brief: ## Task 5: Replace the exact 755 assertion in `tests/skills/test_release_testing_build_template.py`. In `test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n`, replace `assert stat.S_IMODE(SCRIPT.stat().st_mode) == 0o755` as follows. `SCRIPT` is `Path(os.environ.get("BUILD_TEMPLATE_UNDER_TEST") or SCRIPTS_DIR / "build-template.sh")`, and the test-only `BUILD_TEMPLATE_UNDER_TEST` setting points at an untracked copy in other tests, so: call `assert_git_executable(SCRIPTS_DIR / "build-template.sh")` (imported from `tests.hooks.git_mode`) for the tracked script, and assert `SCRIPT.stat().st_mode & stat.S_IXUSR` for the script under test. Keep the first-line check `startswith("#!/bin/bash\n")`, the `bash -n` syntax check, the `SCRIPT` definition and the replacement-script setting exactly as they are. Keep the `stat` import (still used). Acceptance criteria: T5.AC1 The function no longer compares the on-disk mode with `0o755`, and still checks the `#!/bin/bash` first line and `bash -n` on `SCRIPT`. T5.AC2 `uv run pytest tests/skills/test_release_testing_build_template.py -v` passes in this worktree, and the function passes with the script at mode 700 on disk. T5.AC3 With `BUILD_TEMPLATE_UNDER_TEST` set to a copy that lacks the owner execute bit, the function fails; with it unset the tracked script is checked. T5.AC4 The guard tests that set `BUILD_TEMPLATE_UNDER_TEST` still pass unchanged. T5.AC5 `make lint` reports no new finding for the file.
Global constraints: Test-only change: do not edit `src/superclaude/hooks/scripts/ask-format-check.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` or their file modes. Do not change tests that create or install their own files and compare exact modes (`tests/hooks/test_launch_level_pre_push.py`, `tests/skills/test_issue_l2_install.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/engine/*`, `tests/cli/test_coordinator_standing_store.py`, `tests/issue_watch/*`), nor the `os.access(..., os.X_OK)` checks on other tracked hooks; they already pass when the owner can execute. Never run `chmod` on a tracked script to make a test pass. Do not touch anything under `.claude/`.
Start sha: e9c094d32f60f73b0fd4dc2fe6933bfe4abaf613
Diff against the start snapshot: diff --git a/tests/skills/test_release_testing_build_template.py b/tests/skills/test_release_testing_build_template.py
--- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -23,6 +23,7 @@ import pytest
 
+from tests.hooks.git_mode import assert_git_executable
 from tests.skills.release_testing_fakes import BASH, Result, ScratchRepo, random_roles
@@ -310,3 +311,5 @@ def test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n() -> None:
-    assert stat.S_IMODE(SCRIPT.stat().st_mode) == 0o755
+    # the tracked script is stored as 100755; the script under test may be a copy (see SCRIPT)
+    assert_git_executable(SCRIPTS_DIR / "build-template.sh")
+    assert SCRIPT.stat().st_mode & stat.S_IXUSR
     assert SCRIPT.read_text(encoding="utf-8").startswith("#!/bin/bash\n")
Implementer notes for context, verify them yourself: the implementer ran the whole test file three times. With the script at 755 (153 passed), with the script temporarily set to 700 on disk to simulate a umask 077 checkout and then set back to 755 at once (153 passed; the final mode is 755 and git's stored mode 100755 never changed; this is not a chmod made to make a test pass), and with `BUILD_TEMPLATE_UNDER_TEST` pointing at a temporary copy of mode 600 (the one function failed, as AC3 requires). Logs: `/home/coder/workspaces/worktrees/IronClaude/issue-1639/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-205726/artifacts/t5-test.log`, `.../artifacts/t5-test-mode700.log`, `.../artifacts/t5-test-copy-no-owner-exec.log` and `.../artifacts/t5-lint.log`. Codegraph context: index_state: stale, checked_at: 2026-12-22T21:03:22Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1639, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1639. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: dependents of the changed function outside the touched set: none (pytest collects it); `stat` is still imported and used.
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
