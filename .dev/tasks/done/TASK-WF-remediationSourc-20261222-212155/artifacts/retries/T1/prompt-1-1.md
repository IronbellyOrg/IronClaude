96c34c406c6d0bba6e4e6d58980e173486d629cc
Review one task for spec compliance.

Task brief: Task T1 of /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/TASK-WF-remediationSourc-20261222-212155.md (section "## Task 1: Add the allowed `skills` rows and record that the unedited hook refuses them"; read that section of the plan for the full text). Summary of its text: before the hook edit, add every row that must be allowed and run it against the unedited hook (F1). In tests/hooks/test_launch_level_guard.py append these seven rows at the end of NONE_BASH after "ls ~/.claude/skills": `orca skills get orchestration`, `orca skills list`, `orca skills list --json`, `orca skills get orchestration --reference recovery-and-cleanup`, `orca skills get orchestration --full`, `/usr/local/bin/orca skills get orchestration`, `/usr/local/bin/orca skills list`, with a one-line comment above the new rows naming issue 1636 and saying they are the read-only Orca skills pairs. In tests/hooks/test_launch_level_guard_worker.py append to the allowed list in test_the_read_only_orca_forms_stay_allowed_for_a_bound_worker: `orca skills get orchestration`, `orca skills list`, `orca skills list --json`, `orca skills get orchestration --reference recovery-and-cleanup`, `/usr/local/bin/orca skills get orchestration`. Then run `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py -vv` and save the full output, with no truncation, to ./artifacts/before-edit-refusals.txt (F1). The hook edit itself belongs to a later task (Task 2) and is not done yet, which is intended.
AC ids:
T1.AC1: `NONE_BASH` holds the seven new rows and the worker allowed list holds the five new rows, and the rows go through the real hook script (the `_run` helper), not a stand-in.
T1.AC2: `before-edit-refusals.txt` holds the full `-vv` output of that run against the unedited hook (F1).
T1.AC3: Exactly the new allowed cases fail in that output: the seven rows at W, WA, F and FS (28 cases) and the five worker rows (5 cases); each failure shows an `LL-ESCAPE` refusal and no other error, and every other test passes (F1).
Global constraints: Change only these files: src/superclaude/hooks/scripts/launch-level-guard.sh, plugins/superclaude/hooks/scripts/launch-level-guard.sh, tests/hooks/test_launch_level_guard.py and tests/hooks/test_launch_level_guard_worker.py. Leave the version stamp `# launch-level-guard-version: 6` (line 10 of both hook files) as it is. Do not change the deny message text of any message id; tests compare it byte for byte. Do not add a new `case` arm or a new code path in the hook. Never stage anything under `.claude/`. (Package evidence files live under the plan's own ./artifacts/ folder, which is not product code.)
Start sha: 96c34c406c6d0bba6e4e6d58980e173486d629cc
Diff against the start snapshot: git diff 96c34c406c6d0bba6e4e6d58980e173486d629cc -- tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py

diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
@@ -3347,6 +3347,14 @@ NONE_BASH = [
     "orca agent launch -h",
     "ls ~/.claude/.cache",
     "ls ~/.claude/skills",
+    # Issue 1636: the read-only Orca skills pairs (skills get, skills list).
+    "orca skills get orchestration",
+    "orca skills list",
+    "orca skills list --json",
+    "orca skills get orchestration --reference recovery-and-cleanup",
+    "orca skills get orchestration --full",
+    "/usr/local/bin/orca skills get orchestration",
+    "/usr/local/bin/orca skills list",
 ]
diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
@@ -314,6 +314,11 @@ def test_every_other_orca_word_stays_blocked_for_a_bound_worker(
         "orca worktree list",
         "orca list --help",
         "orca agent launch -h",
+        "orca skills get orchestration",
+        "orca skills list",
+        "orca skills list --json",
+        "orca skills get orchestration --reference recovery-and-cleanup",
+        "/usr/local/bin/orca skills get orchestration",
     ],
 )
 def test_the_read_only_orca_forms_stay_allowed_for_a_bound_worker(tmp_path, command):

New untracked file in the touched set (read it in full; it is the saved test output): /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/artifacts/before-edit-refusals.txt (about 6,300 lines; its last line is `33 failed, 4586 passed, 1 warning in 513.79s`; its "short test summary info" block lists every failing case).

Codegraph context: index_state: fresh; checked_at: 2026-12-22T21:34:21Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1636; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1636. Standing line: call codegraph only when index_state: fresh, never to widen scope. Q2b: the diff only appends string rows to two parametrized lists; it changes no definition, signature or behaviour of any symbol, so there are no dependents to list (the hook is bash, not indexed; Grep/Read floor).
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
