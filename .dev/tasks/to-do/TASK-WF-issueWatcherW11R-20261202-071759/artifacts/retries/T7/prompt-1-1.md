ab1d3994c137313d9793b8a30e3ff5aa06cf4d07
Review one task for spec compliance.

Task brief: Task 7 of /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/TASK-WF-issueWatcherW11R-20261202-071759.md (section "## Task 7: Add the retry audit reasons"; read the whole section: nine rows in all, the source's section 5 table (in source.md next to the plan): entry reasons `retry_started` (exit 0), `retry_launched` (0), `retry_unknown` (7), `retry_refused` (7), `retry_protocol_fault` (7), `retry_spawn_error` (7) and `retry_not_attempted` (0); skip reasons `retry_due` (0) and `retry_stage_changed` (0); `retry_no_prompt` and `retry_id_unusable` are status-only and get no row). AC ids: T7.AC1 = "Every reason named in the source's section 5 table as written to the audit log is a key of `REASON_TABLE` with the stated kind and exit code."; T7.AC2 = "A test shows `exit_for` returns 7 for each of `retry_unknown`, `retry_refused`, `retry_protocol_fault` and `retry_spawn_error`, and 0 for `retry_started`, `retry_launched` and `retry_not_attempted`."; T7.AC3 = "`uv run pytest tests/issue_watch/test_audit.py -q` passes." (`./artifacts/` is the package folder /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/.) The task body also requires updating the pinned reason lists and any exit-code table in tests/issue_watch/test_audit.py.
Global constraints: the plan's `## Constraints` section (plan lines 17-26 of the file named above; read it).
Start sha: ab1d3994c137313d9793b8a30e3ff5aa06cf4d07
Diff against the start snapshot: the patch file /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/review-input/T7-diff.patch (diff of src/superclaude/cli/issue_watch/audit.py and tests/issue_watch/test_audit.py against the start tree). Read it. Codegraph context: index_state=fresh checked_at=2026-12-02T07:21:05Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-819 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-819; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: REASON_TABLE is read by `exit_for` in cycle.py and by `REASONS` consumers (record.py validates `last_reason` against it); no other test pins its size or content.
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
