14961bcfe416a76a94ad5f5015053015bd2306fb
Review one task for spec compliance.

Task brief: Task 6 (ledger id T6) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/TASK-WF-issue1793Deliver-20261226-010113.md: read its section '## Task 6' in full (body and 'Acceptance criteria'). The AC ids are T6.AC1 to T6.AC8, the 8 acceptance bullets in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1793. Paths written as ./artifacts/ in the plan are inside the plan's folder.
Global constraints: The section '## Constraints' of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/TASK-WF-issue1793Deliver-20261226-010113.md (read it in full; every bullet is a global constraint).
Start sha: 14961bcfe416a76a94ad5f5015053015bd2306fb
Diff against the start snapshot: saved at /tmp/sc-impl-1793-d3/T6-r2-1.diff (read it in full; it holds what this task created or changed: .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md). You may read the current files in the repository, and any file the diff names by path, to check line numbers and quoted lines.
This task changed no source file; its one product is the record ./artifacts/t6-after-run.md. The record describes files that git ignores, so they are not in the diff; read them in place to check the record: the second run's output folder /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/reviews/pr-1723-20261226073708/ (REVIEW.md, audit.log, four findings files, inputs/), its evidence folder /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/evidence/pr-1723-20261226073708/ (numbered copies, manifest.tsv), the first run's output folder /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/reviews/pr-1723-20261226023526/, the record of Task 2 ./artifacts/t2-before-run.md, the two project copies .claude/commands/sc/auggie-review.md and .claude/skills/sc-auggie-review-protocol/SKILL.md, and the two saved agent conversations the record names.
Codegraph context
index_state: stale (graph:stale, changes since index unknown)
checked_at: 2026-12-26T01:07:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1793
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1793
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep and Read floor; dependents not in the diff: none (this task changed no code symbol).
Delta diff from the previous reviewed tree (empty on the first review): saved at /tmp/sc-impl-1793-d3/T6-delta-2-1.diff (read it in full; the changed lines of t6-after-run.md since the first review).
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T6.AC4 at=/home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:72 anchor=/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1793/9a776302-cd50-41dc-af05-05d8082d5db2.jsonl:44678 chk=n,y,n,n family=cited-line-recheck fix=Say that after all four findings files existed only the 13 findings on the two source files (copies 0006.txt and 0007.txt) were read again, not the 8 on the test file (copy 0010.txt), and list this under the departures as a skipped part of the skill's line-checking step (skill line 280) first=A1 origin=new: The record says each of the 21 findings was read again after all four findings files existed. The last read of 0010.txt in the lead's session log is at 07:48:12, before the second findings file of the lead (07:49:01) and both second-reviewer files (07:54) were written. No later call opened the file, yet the run's audit.log records "excerpt matches 0010.txt" for all 8. The 8 excerpts do match.
Saved-probe re-check hit locations (may be empty): family cited-line-recheck: file .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md lines [31,72,106,153,164].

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
