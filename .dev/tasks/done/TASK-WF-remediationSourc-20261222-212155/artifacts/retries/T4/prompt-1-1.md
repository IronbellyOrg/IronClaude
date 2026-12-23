8cdb649f123aaa24bb076496921d356ea7dbcbdf
Review one task for spec compliance.

Task brief: Task T4 of /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/TASK-WF-remediationSourc-20261222-212155.md (section "## Task 4: Re-run the allowed `skills` rows against the edited hook"). Its text: The seven rows added to `NONE_BASH` in `tests/hooks/test_launch_level_guard.py` by Task 1 must now be allowed at every level. Re-run them and compare with `before-edit-refusals.txt` (F1). This is a verification-only task: it changes no product file, and its evidence is the saved run.
AC ids:
T4.AC1: `NONE_BASH` in `tests/hooks/test_launch_level_guard.py` holds the seven new rows, and each runs at the four levels W, WA, F and FS.
T4.AC2: `uv run pytest tests/hooks/test_launch_level_guard.py -k "test_tamper_escape_bash_oracle and NONE" -q` passes, with every new case allowed at every level.
T4.AC3: The 28 cases that `before-edit-refusals.txt` lists as failing now pass (F1).
T4.AC4: The rows go through the real hook script (the `_run` helper), not a stand-in.
Global constraints: Change only these files: src/superclaude/hooks/scripts/launch-level-guard.sh, plugins/superclaude/hooks/scripts/launch-level-guard.sh, tests/hooks/test_launch_level_guard.py and tests/hooks/test_launch_level_guard_worker.py. Leave the version stamp `# launch-level-guard-version: 6` as it is. Do not change the deny message text of any message id. Never stage anything under `.claude/`.
Start sha: 8cdb649f123aaa24bb076496921d356ea7dbcbdf
Diff against the start snapshot: git diff 8cdb649f123aaa24bb076496921d356ea7dbcbdf -- (no product file changed by this task; the diff of the touched set is empty).

New untracked evidence file of this task (read it; it is the saved `-vv` run, with a `pytest-rc=<n>` line at its end): /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/artifacts/t4-allowed-rows.txt. The earlier evidence file it compares with is /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/artifacts/before-edit-refusals.txt (its failing ids NONE28 to NONE34 at W, WA, F and FS are the 28 cases). The live sources for AC1 and AC4 are tests/hooks/test_launch_level_guard.py (NONE_BASH, test_tamper_escape_bash_oracle, _oracle_params, _git_case) and `_run` at tests/hooks/test_launch_level_guard.py:134; the hook under test is src/superclaude/hooks/scripts/launch-level-guard.sh.

Codegraph context: index_state: fresh; checked_at: 2026-12-22T21:34:21Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1636; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1636. Standing line: call codegraph only when index_state: fresh, never to widen scope. Q2b: no symbol is changed by this task, so there are no dependents to list.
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
