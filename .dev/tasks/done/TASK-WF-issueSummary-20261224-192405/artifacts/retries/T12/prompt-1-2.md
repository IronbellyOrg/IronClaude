20816d27dc7b7e8f89a35c889ac78bc21a94b973
Review one task for spec compliance.

Task brief: Task 12, the text of `## Task 12: Say that a missing review is named and does not hold the pull request` in /home/coder/workspaces/worktrees/IronClaude/issue-1689/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/TASK-WF-issueSummary-20261224-192405.md lines 175-187. Its AC ids are T12.AC1 to T12.AC6: the bullets under 'Acceptance criteria:' in order.
Global constraints: the `## Constraints` section of /home/coder/workspaces/worktrees/IronClaude/issue-1689/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/TASK-WF-issueSummary-20261224-192405.md lines 17-28.
Start sha: 20816d27dc7b7e8f89a35c889ac78bc21a94b973
Diff against the start snapshot: the file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/diffs/t12.diff (read it in full); the repository root is /home/coder/workspaces/worktrees/IronClaude/issue-1689.
Delta diff from the previous reviewed tree (empty on the first review): the file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/diffs/t12-delta.diff (read it in full).
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T12.AC4 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/t12-full-test-summary.log:19 anchor="the full test suite passes once" chk=y,n,n,n family=full-suite-not-green fix=Run the full suite once on the finished tree with the session's CCSESSION, ANTHROPIC and CLAUDE settings removed and save the summary and exit code (the last run took 75 minutes), or get the owner's own waiver of this wording. covers="and the full test suite passes once; the outputs are under `./artifacts/`" first=A1 origin=new: The saved full run ended with 9 failed, 51919 passed and exit code 2. A later rerun of only the affected files does not make that run a pass. `t12-full-run.md` counts it as passed on a relayed coordinator message, which I could not verify and which the task file does not contain. The failures themselves come from the session's settings, not from this change: with those settings removed I got 319 passed, including all 9.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/t12-full-test-summary.log:19, .dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/t12-full-test-summary.log:21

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
