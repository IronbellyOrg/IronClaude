6950dc7f43bd81e8ba0cb88bb4df30d583f33ac5
Review one task for spec compliance.

Task brief: Task 2 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-224834/TASK-WF-remediationSourc-20261201-224834.md, lines 50 to 62 (Read that range for the task text). AC ids: T2.AC1 = the first bullet under 'Acceptance criteria:' (line 59, the new refusal cases of Task 1 for issue and audit, OPEN, CLOSED and draft, pass with only one pr view among the gh calls), T2.AC2 = line 60 (the three named audit tests pass and every existing issue and audit test with a merged target pull request passes unchanged), T2.AC3 = line 61 (settle.sh check accepts a line with why=not_merged), T2.AC4 = line 62 (both reason-table row-count assertions read 18 and pass). The evidence and entry and task refusal cases are reserved for Tasks 3, 4 and 5 and are expected to still fail at this point; Task 1 tests already exist in tests/skills/test_closeout_protocol.py (from line 4139 on). Tasks 3 to 7 are reserved for other work.
Global constraints: Plan lines 17 to 23 of the same file (the '## Constraints' section: edit only the listed paths; one merge predicate; placements keep existing pinned tests; no em dash or en dash; run Python tools with UV; no commit and no push).
Start sha: 6950dc7f43bd81e8ba0cb88bb4df30d583f33ac5
Diff against the start snapshot: The full diff is the file /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-224834/artifacts/review/T2-diff.patch (git diff of the touched tracked files against the start snapshot: src/superclaude/skills/sc-closeout-protocol/{SKILL.md,refs/result.md,refs/settle.md,scripts/settle.sh,templates/result.md} and tests/skills/test_closeout_protocol.py). Read it with the Read tool. Codegraph context: index_state: stale, checked_at: 2026-12-01T22:53:08Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1030, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1030. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the only changed symbol is the shell function load_pr in settle.sh, called by cmd_issue and cmd_audit in the same file (both after their --match differs check); no other caller exists.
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
