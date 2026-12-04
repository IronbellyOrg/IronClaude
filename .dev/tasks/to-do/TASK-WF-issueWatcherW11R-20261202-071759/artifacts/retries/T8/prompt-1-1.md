1309d1272cedd257cda60be1eb598382dba365a1
Review one task for spec compliance.

Task brief: Task 8 of /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/TASK-WF-issueWatcherW11R-20261202-071759.md (section "## Task 8: Extract the shared launch guards and make the candidate issue optional"; read the whole section: two behaviour-preserving moves out of `_launch` in src/superclaude/cli/issue_watch/cycle.py, `_find_orca_or_skip(self) -> str` (the deadline timeout, `probe_allowance`, `launch.find_orca`, the `_Skip("budget_exhausted")` and `_Stop("orca_not_found", stamp=True)` outcomes) and `_origin_gate(self) -> None` (`store.disabled()`, `launch_allowed()`, the origin timeout and `_origin_ok`, and the second `launch_allowed()`), `_launch` calling both in the same order as today and keeping its day-cap checks and `_revalidate` call, and `_Cand.issue` changed to `DiscoveredIssue | None` with its two readers `_approve` and `_examine` guarded without changing behaviour). AC ids: T8.AC1 = "Every existing test in `tests/issue_watch/test_cycle.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_shadow_acceptance.py` and `test_first_run.py` passes without edits."; T8.AC2 = "`_launch` contains no copy of the moved lines; both helpers are called from `_launch`."; T8.AC3 = "`uv run pytest tests/issue_watch -q` passes." (`./artifacts/` is the package folder /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/.)
Global constraints: the plan's `## Constraints` section (plan lines 17-26 of the file named above; read it).
Start sha: 1309d1272cedd257cda60be1eb598382dba365a1
Diff against the start snapshot: the patch file /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/review-input/T8-diff.patch (diff of src/superclaude/cli/issue_watch/cycle.py against the start tree; no test file was edited in this task). Read it. Codegraph context: index_state=fresh checked_at=2026-12-02T07:21:05Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-819 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-819; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: `_launch` is called from `_candidates`/`_examine` flow in cycle.py only; the new helpers have no other caller yet (Task 9 adds one: `_replay`); `_Cand` is built only in cycle.py.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
