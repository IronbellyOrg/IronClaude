ac4d2d7abe49b2513a061e9d17edf5f5d5c9040c
Review one task for spec compliance.

Task brief: ## Task 6: Write the exact-mode audit to `./artifacts/t6-mode-audit.md`. Re-run the audit over `tests/` with Grep for `S_IMODE`, `st_mode`, `0o755`, `0o700`, `0o777` and `os.access`, and write `./artifacts/t6-mode-audit.md` with two tables. Table one lists every test that compares a tracked file's exact mode, with its new state (expected: none left outside the helper after Tasks 3 to 5). Table two lists every other exact-mode or `os.access` hit with the reason it stays unchanged: it creates or installs its own file in a temporary folder, or `os.access(..., os.X_OK)` which already holds when the owner can execute. Any tracked-file exact comparison found beyond the three is changed the same way as Tasks 3 to 5 within this task, and named in table one. Then run, from the plan's checkout, the three edited test files, `tests/hooks/test_git_mode.py` and `make lint`, and record the commands and their pass counts at the end of the file. Acceptance criteria: T6.AC1 `./artifacts/t6-mode-audit.md` exists with the two tables and the recorded command results. T6.AC2 No test under `tests/` compares a tracked file's on-disk mode with an exact value; a Grep for `== 0o755` on tracked-file paths in `tests/hooks/test_ask_format_check.py`, `tests/hooks/test_ask_format_check_registration.py` and `tests/skills/test_release_testing_build_template.py` finds nothing. T6.AC3 The recorded runs of the three edited files and `tests/hooks/test_git_mode.py` show no failure, and `make lint` shows no new finding. T6.AC4 The file states that the full `make test` run in a fresh worktree without `chmod` is run by the owner after the pull request, because it takes too long for this task.
Global constraints: Test-only change: do not edit `src/superclaude/hooks/scripts/ask-format-check.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` or their file modes. Do not change tests that create or install their own files and compare exact modes (`tests/hooks/test_launch_level_pre_push.py`, `tests/skills/test_issue_l2_install.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/engine/*`, `tests/cli/test_coordinator_standing_store.py`, `tests/issue_watch/*`), nor the `os.access(..., os.X_OK)` checks on other tracked hooks; they already pass when the owner can execute. Never run `chmod` on a tracked script to make a test pass. Do not touch anything under `.claude/`.
Start sha: ac4d2d7abe49b2513a061e9d17edf5f5d5c9040c
Diff against the start snapshot: New untracked file `/home/coder/workspaces/worktrees/IronClaude/issue-1639/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-205726/artifacts/t6-mode-audit.md` (read it in full). Command logs written by the implementer, in the same folder: `t6-test.log` (246 passed, line 23) and `t6-lint.log` (make lint, rc=0, the architecture check reports 5 warnings about command file lengths at lines 71 to 75). No product file changed in this task. Codegraph context: index_state: stale, checked_at: 2026-12-22T21:03:22Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1639, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1639. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: no changed symbol, so no dependents.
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
