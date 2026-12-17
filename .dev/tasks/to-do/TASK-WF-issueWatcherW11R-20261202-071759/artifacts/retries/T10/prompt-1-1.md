988ae324b64ddd0fb52faf5575d370cd303d40d2
Review one task for spec compliance.

Task brief: Task 10 of /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/TASK-WF-issueWatcherW11R-20261202-071759.md (section "## Task 10: Report the retry state in `status` and print it in the CLI"; read the whole section: `status_report` keeps the `retry` list (unknown entries with an id and a `launch_cwd`) and adds per item `retry_state` (`pending` when `record.retry_due` is None and the gate is on; `closed` when `retry_at` is set; otherwise `not_possible`), `retry_at` and `retry_reason`; `argv` rules; the prompt source order; `status` stays read-only; the text form in cli.py prints the new fields with the closed-retry wording; the exact-fields test is updated). AC ids are the four bullets under "Acceptance criteria:" in order: T10.AC1 = "`status --json` items carry `retry_state`, `retry_at` and `retry_reason`; a test per state (`pending`, `closed`, `not_possible` with `gate_closed`, `not_possible` with a `retry_due` reason) passes."; T10.AC2 = "With the gate on, no item has an `argv`; with the gate closed an open item keeps today's argv (the existing cases at `tests/issue_watch/test_cli.py:1006`, `:1034`, `:1202`, `:1213`, `:1222` still pass)."; T10.AC3 = "`status` writes nothing: the existing no-write assertions pass and no store or audit file changes."; T10.AC4 = "`uv run pytest tests/issue_watch/test_cli.py tests/issue_watch/test_cycle.py -q` passes." (`./artifacts/` is the package folder /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/.)
Global constraints: the plan's `## Constraints` section (plan lines 17-26 of the file named above; read it).
Start sha: 988ae324b64ddd0fb52faf5575d370cd303d40d2
Diff against the start snapshot: the patch file /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/review-input/T10-diff.patch (diff of src/superclaude/cli/issue_watch/cycle.py, src/superclaude/cli/issue_watch/cli.py and tests/issue_watch/test_cli.py against the start tree). Read it. Codegraph context: index_state=fresh checked_at=2026-12-02T07:21:05Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-819 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-819; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: `status_report` is called by `status_command` in cli.py and pinned by tests in tests/issue_watch/test_cli.py and test_cycle.py; the `status` JSON field list is also described in docs/designs/issue-watcher-setup.md (Task 13, not this task).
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
