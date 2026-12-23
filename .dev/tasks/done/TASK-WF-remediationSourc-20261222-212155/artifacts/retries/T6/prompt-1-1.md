5d32eef2e6b252790a39fc1acedfbdd11cf587b0
Review one task for spec compliance.

Task brief: Task T6 of /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/TASK-WF-remediationSourc-20261222-212155.md (section "## Task 6: Add the `skills` rows to the bound-worker guard tests"). Its text: In `tests/hooks/test_launch_level_guard_worker.py`, `_bind_worker` binds a session the way the guard binds a launched worker. The refused list in `test_every_other_orca_word_stays_blocked_for_a_bound_worker` (parametrize block at lines 283-301) is the place to extend here; the allowed list in `test_the_read_only_orca_forms_stay_allowed_for_a_bound_worker` already holds the five new allowed rows from Task 1 (F1). Append to the refused list: `orca skills install x`, `orca skills update x`, `orca skills share x`, `orca skills installed foo`, `orca skills get *` and `orca --json skills get x`.
AC ids:
T6.AC1: The two lists in `tests/hooks/test_launch_level_guard_worker.py` hold the six refused rows added here and the five allowed rows added in Task 1, and no other line of that file changes.
T6.AC2: `uv run pytest tests/hooks/test_launch_level_guard_worker.py -q` passes, with the new refused rows giving `LL-ESCAPE` for a worker bound at level W and the new allowed rows exiting with no output; the 5 worker cases that `before-edit-refusals.txt` lists as failing now pass (F1).
T6.AC3: `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_l2_tokens.py tests/hooks/test_launch_level_guard_with_identity.py tests/hooks/test_launch_level_guard_registration.py -q` passes, so the stamp, mirror and registration tests still hold.
T6.AC4: `uv run ruff check tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py` reports no errors.
Global constraints: Change only these files: src/superclaude/hooks/scripts/launch-level-guard.sh, plugins/superclaude/hooks/scripts/launch-level-guard.sh, tests/hooks/test_launch_level_guard.py and tests/hooks/test_launch_level_guard_worker.py. Leave the version stamp `# launch-level-guard-version: 6` as it is. Do not change the deny message text of any message id. Never stage anything under `.claude/`.
Start sha: 5d32eef2e6b252790a39fc1acedfbdd11cf587b0
Diff against the start snapshot: git diff 5d32eef2e6b252790a39fc1acedfbdd11cf587b0 -- tests/hooks/test_launch_level_guard_worker.py

diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
@@ -297,6 +297,12 @@ (refused list of test_every_other_orca_word_stays_blocked_for_a_bound_worker)
         "orca worktree list *",
         "orca * status orchestration send --to dispatch:ctx_o",
         "orca agent launch --name w --help",
+        "orca skills install x",
+        "orca skills update x",
+        "orca skills share x",
+        "orca skills installed foo",
+        "orca skills get *",
+        "orca --json skills get x",
     ],
 )
 def test_every_other_orca_word_stays_blocked_for_a_bound_worker(tmp_path, command):

For AC1 (whole-file view), the diff of this file against the commit HEAD (git diff HEAD -- tests/hooks/test_launch_level_guard_worker.py) is exactly the two hunks below: this task's six refused rows above, and the five allowed rows of Task 1 (already reviewed and complete before this task started):
@@ -314,6 +320,11 @@ (allowed list of test_the_read_only_orca_forms_stay_allowed_for_a_bound_worker)
         "orca agent launch -h",
+        "orca skills get orchestration",
+        "orca skills list",
+        "orca skills list --json",
+        "orca skills get orchestration --reference recovery-and-cleanup",
+        "/usr/local/bin/orca skills get orchestration",
     ],
 )

New untracked evidence files of this task (read them): the worker run /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/artifacts/t6-worker.log (ends with `pytest-rc=<n>`), the four-file run /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/artifacts/t6-four-files.log (ends with `pytest-rc=<n>`), and the ruff run /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/artifacts/t6-ruff.log (ends with `ruff-rc=<n>`). The earlier evidence file for the 5 worker cases is /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/artifacts/before-edit-refusals.txt. The worker test functions assert LL-ESCAPE at level W through `_assert_decision(..., "LL-ESCAPE", "W", text=True)` and the allowed ones through `_allowed(_run(...))`, in tests/hooks/test_launch_level_guard_worker.py.

Codegraph context: index_state: fresh; checked_at: 2026-12-22T21:34:21Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1636; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1636. Standing line: call codegraph only when index_state: fresh, never to widen scope. Q2b: the diff only appends string rows to one parametrized list; it changes no definition, signature or behaviour of any symbol, so there are no dependents to list.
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
