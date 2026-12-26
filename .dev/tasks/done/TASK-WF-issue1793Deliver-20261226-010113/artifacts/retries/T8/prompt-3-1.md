eface8b61fbe844d01ca51a0ae15c45e47027e09
Review one task for spec compliance.

Task brief: Task 8 (ledger id T8) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/TASK-WF-issue1793Deliver-20261226-010113.md: read its section '## Task 8' in full (body and 'Acceptance criteria'). The AC ids are T8.AC1 to T8.AC4, the 4 acceptance bullets in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1793. Paths written as ./artifacts/ in the plan are inside the plan's folder.
Global constraints: The section '## Constraints' of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/TASK-WF-issue1793Deliver-20261226-010113.md (read it in full; every bullet is a global constraint).
Start sha: eface8b61fbe844d01ca51a0ae15c45e47027e09
Diff against the start snapshot: saved at /tmp/sc-impl-1793-d3/T8-r3-1.diff (read it in full; it holds what this task created or changed: pr-body.md and coordinator-decisions.md in the artifacts folder of the plan). You may read the current files in the repository, and any file the diff names by path, to check line numbers and quoted lines.
This is a re-review of a task that was reopened after the final review of the package found T8.AC4 unmet for one false sentence (the review text is /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/final-review-1.md, defect 2). Since the earlier reviews of this task, pr-body.md changed at lines 17, 138, 140, 142, 194 and 198, and coordinator-decisions.md got its sections 6, 7 and 8. Task 4 was reopened in the same round: two more full runs were made on the Task 4 state and are recorded in artifacts/t4-full-run.md. The records of Tasks 1 to 7 are in the artifacts folder of the plan; the full-run logs and the live review outputs they name are under /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/issues/1793/, .dev/reviews/ and .dev/evidence/, ignored by the repository; read them in place. Messages of the coordinator arrived as agent mail and are quoted in coordinator-decisions.md; the mail itself is not a file.
Codegraph context
index_state: stale (graph:stale, changes since index unknown)
checked_at: 2026-12-26T01:07:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1793
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1793
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep and Read floor; dependents not in the diff: none (this task changed no code symbol).
Delta diff from the previous reviewed tree (empty on the first review): since the last review of this task: pr-body.md lines 17, 138, 140, 142, 194 and 198 changed (and one sentence at the end of line 196 was added), and coordinator-decisions.md got its sections 6, 7 and 8; read them in the current files.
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
