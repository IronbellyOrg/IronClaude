4ad3b9c3fdad135a2a8a11ea61b8c93dd1bf1039
Review one task for spec compliance.

Task brief: Task 3 (T3) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/TASK-WF-issueBodyRev1-20261211-190711.md: read lines 62 to 71 (heading, body, and the `Acceptance criteria:` bullets at lines 69 to 71). AC ids in bullet order: T3.AC1 (line 69), T3.AC2 (line 70), T3.AC3 (line 71).
Global constraints: the `## Constraints` section of the same plan file, lines 17 to 29.
Start sha: 4ad3b9c3fdad135a2a8a11ea61b8c93dd1bf1039
Diff against the start snapshot: the output of `git diff --no-index -- /dev/null tests/hooks/test_worker_stop_guard_block.py` (the file is new and untracked), saved at /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/T3-diff-1.patch. The working tree under /home/coder/workspaces/worktrees/IronClaude/issue-950-wp holds the real current files; read them. The test log of this task is /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/t3-test.log.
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
