d422e98d26ea7e4561a395e854dd724ebcdd0a9c
Review one task for spec compliance.

Task brief: Task 6 of /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/TASK-WF-issueWatcherW11R-20261202-071759.md (section "## Task 6: Add the gate constant, the replay reply mapping and `Launcher.retry`"; read the whole section: its body paragraph names `AUTO_RETRY_ALLOWED = False`, `RetryOutcome`, `RETRY_DETAILS`, `RETRY_REPLY_PATHS`, `retry_outcome_of` with the seven ordered rows of the source's section 4.5 table (in source.md next to the plan), `Launcher.retry` and `OrcaLauncher.retry`, `FakeLauncher.retry`, the assumed-shape fixtures, and what must stay unchanged: `outcome_of`, `launch_argv`, `retry_argv`, `OPERATION_ID_PATHS`). AC ids: T6.AC1 = "`tests/issue_watch/test_launch.py` has one case per row of the source's section 4.5 table, including the zero-exit error envelope, the different id and a reply that carries recovery text (which must not change the result or be executed)."; T6.AC2 = "A test shows `OrcaLauncher.retry` runs exactly the argv `retry_argv(orca, worktree, prompt, operation_id)` returns, with `cwd` set to the stored directory, and that the gate constant is False."; T6.AC3 = "`FakeLauncher.retry` exists, and the dependency wiring case at `tests/issue_watch/test_cli.py:677` still passes."; T6.AC4 = "`uv run pytest tests/issue_watch/test_launch.py tests/issue_watch/test_cli.py -q` passes." (`./artifacts/` is the package folder /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/.)
Global constraints: the plan's `## Constraints` section (plan lines 17-26 of the file named above; read it).
Start sha: d422e98d26ea7e4561a395e854dd724ebcdd0a9c
Diff against the start snapshot: the patch file /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/review-input/T6-diff.patch (diff of src and tests against the start tree: launch.py, tests/issue_watch/conftest.py, test_launch.py, test_github.py, then the three new fixture files tests/issue_watch/fixtures/_assumed_shape/orca_retry_success.json, orca_retry_refused.json and orca_retry_error_envelope.json in full). Read it. Codegraph context: index_state=fresh checked_at=2026-12-02T07:21:05Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-819 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-819; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: `Launcher` is implemented by `OrcaLauncher` (launch.py) and `FakeLauncher` (tests/issue_watch/conftest.py), used by cycle.py (type only) and cli.py (builds `OrcaLauncher`); a pinned fixture count in test_github.py changed because three fixtures were added.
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
