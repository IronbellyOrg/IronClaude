2c8265ca8b5705874a9bdf7a73daaf1758e6f530
Review one task for spec compliance.

Task brief: Task 11 of /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/TASK-WF-issueWatcherW11R-20261202-071759.md (section "## Task 11: Add the gate coupling test"; read the whole section: add `tests/issue_watch/test_auto_retry_gate.py`, modelled on the coupling test that guards `GOVERNED_LEVELS_ALLOWED`; it passes while `launch.AUTO_RETRY_ALLOWED` is False and fails when it is True unless `docs/designs/issue-watcher-live-test.md` exists and records a result for each of U1, U2 and U9; that file does not exist yet and this task does not create it). AC ids: T11.AC1 = "The test passes in the repository as it stands (gate False) and a second case that sets the constant True with `monkeypatch` and no live-test file fails as designed, shown by `pytest.raises` or an expected-failure marker the file explains in a comment."; T11.AC2 = "`uv run pytest tests/issue_watch/test_auto_retry_gate.py -q` passes." (`./artifacts/` is the package folder /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/.)
Global constraints: the plan's `## Constraints` section (plan lines 17-26 of the file named above; read it).
Start sha: 2c8265ca8b5705874a9bdf7a73daaf1758e6f530
Diff against the start snapshot: the patch file /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/review-input/T11-diff.patch (the one new file tests/issue_watch/test_auto_retry_gate.py in full; no other tracked file changed in this task). Read it. Codegraph context: index_state=fresh checked_at=2026-12-02T07:21:05Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-819 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-819; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (a new test file; the model it follows is `test_the_ship_gate_opens_only_when_its_observations_are_run__r33` in tests/hooks/test_launch_level_observations.py).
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
