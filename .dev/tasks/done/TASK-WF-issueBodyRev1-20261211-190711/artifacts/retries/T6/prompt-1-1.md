41c0843e89fb023d2f878b0327d96770b222b6b4
Review one task for spec compliance.

Task brief: Task 6 (T6) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/TASK-WF-issueBodyRev1-20261211-190711.md: read lines 99 to 110 (heading, body, and the `Acceptance criteria:` bullets at lines 108 to 110). AC ids in bullet order: T6.AC1 (line 108), T6.AC2 (line 109), T6.AC3 (line 110).
Global constraints: the `## Constraints` section of the same plan file, lines 17 to 29.
Start sha: 41c0843e89fb023d2f878b0327d96770b222b6b4
Diff against the start snapshot: the output of `git diff --no-index -- /dev/null` for the three new files .dev/issues/1305/rollout.md and .dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/trial-fixture.jsonl and trial-fixture-output.json, saved at /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/T6-diff-1.patch. The working tree under /home/coder/workspaces/worktrees/IronClaude/issue-950-wp holds the real current files; read them. The logs of this task are /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/t6-make.log (make sync-dev, verify-sync and lint), /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/t6-test.log (tests/hooks and tests/cli, final run), /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/t6-staged-status.txt (git status --short after staging), and the earlier test runs /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/t6-test-run1-ruff-missing.log and /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/t6-test-ruff-rerun.log; the coordinator decision about the first verify-sync failure is /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/coordinator-decision-verify-sync.md.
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
