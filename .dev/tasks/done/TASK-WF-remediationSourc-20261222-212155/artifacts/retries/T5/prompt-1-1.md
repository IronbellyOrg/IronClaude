c89e5493b511e4aaf460f230f7865c9d6b61fc3f
Review one task for spec compliance.

Task brief: Task T5 of /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/TASK-WF-remediationSourc-20261222-212155.md (section "## Task 5: Add the refused `skills` rows to the main guard test file"). Its text: In `tests/hooks/test_launch_level_guard.py`, the list `ESCAPE_BASH` (line 3292) holds commands the guard must refuse with the ESCAPE class at every level; `test_tamper_escape_bash_oracle` runs each row at W, WA, F and FS via `_oracle_params("ESC", ...)` (line 3374). Append these rows at the end of `ESCAPE_BASH`, after `"/usr/local/bin/ccsession -h"`: `orca skills install x`, `orca skills update x`, `orca skills share x`, `orca skills installed foo`, `orca skills`, `orca --json skills get x`, `orca skills get *`, `orca skills list *` and `orca skills get orchestratio[n]`. The last three exercise the glob rule: `LL_GLOB` is set when the command text holds `*`, `?`, `[` or `{`, and the read-only arm then adds ESCAPE even for the two new pairs. `orca --json skills get x` exercises the option-before-the-verb rule (line 610 gives `- -`, line 629 refuses). Add a one-line comment above the new rows naming issue 1636.
AC ids:
T5.AC1: `ESCAPE_BASH` holds the nine new rows, and each is refused at the four levels with the ESCAPE message id the oracle expects.
T5.AC2: `uv run pytest tests/hooks/test_launch_level_guard.py -k "test_tamper_escape_bash_oracle and ESC" -q` passes, including the three glob rows (`orca skills get *`, `orca skills list *`, `orca skills get orchestratio[n]`).
T5.AC3: The deny message text is unchanged: no edit is made to any expected-message string in the test file.
Global constraints: Change only these files: src/superclaude/hooks/scripts/launch-level-guard.sh, plugins/superclaude/hooks/scripts/launch-level-guard.sh, tests/hooks/test_launch_level_guard.py and tests/hooks/test_launch_level_guard_worker.py. Leave the version stamp `# launch-level-guard-version: 6` as it is. Do not change the deny message text of any message id; tests compare it byte for byte. Never stage anything under `.claude/`.
Start sha: c89e5493b511e4aaf460f230f7865c9d6b61fc3f
Diff against the start snapshot: git diff c89e5493b511e4aaf460f230f7865c9d6b61fc3f -- tests/hooks/test_launch_level_guard.py

diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
@@ -3316,6 +3316,16 @@ ESCAPE_BASH = [
     "ccsession",
     "ccsession-orca 'x'",
     "/usr/local/bin/ccsession -h",
+    # Issue 1636: the other Orca skills verbs, a bare skills word, an option before the verb and globs stay refused.
+    "orca skills install x",
+    "orca skills update x",
+    "orca skills share x",
+    "orca skills installed foo",
+    "orca skills",
+    "orca --json skills get x",
+    "orca skills get *",
+    "orca skills list *",
+    "orca skills get orchestratio[n]",
 ]
 # T-TAM-4, MR row 26 and the orca allowlist pairs of T-ESC-2.
 NONE_BASH = [

New untracked evidence file of this task (read it; it is the saved `-vv` run, with a `pytest-rc=<n>` line at its end): /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/artifacts/t5-refused-rows.txt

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
