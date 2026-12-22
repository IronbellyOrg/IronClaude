f3a63e9a7835a8c5c566012c926abddaebc8b211
Review one task for spec compliance.

Task brief: Task 6 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-040643/TASK-WF-remediationSourc-20261222-040643.md, from the heading "## Task 6" (line 115) to the end of the file (read them in full). Its five acceptance criteria are T6.AC1 to T6.AC5, in order, the bullets under "Acceptance criteria:". The plan source is /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-040643/source.md.
Global constraints: the plan's "## Constraints" section, lines 17-25 of the same plan file (read them in full).
Start sha: f3a63e9a7835a8c5c566012c926abddaebc8b211
Diff against the start snapshot: Task 6 changes no product file; its only output is the log /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-040643/artifacts/t6-final-checks.log (read it in full). The note file /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-040643/artifacts/review-diffs/T6-r6-1.patch says so. The baseline for the mypy count is /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-040643/artifacts/t1-mypy-baseline.log (first line = commit, last line = count). For the scope AC, compare the logged `git diff --name-only` list with the file list in the Constraints section (line 25); the live tree is /home/coder/workspaces/worktrees/IronClaude/issue-1558 (you may read, not run, anything). Codegraph context: index_state=fresh checked_at=2026-12-22T15:25:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1558 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1558; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none (verification task).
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
