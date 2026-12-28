3f15de4b593071778e6903a57a35ce3744d8b8ad
Review one task for spec compliance.

Task brief: Task 1 of the plan file /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-part10Source-20261227-231601/TASK-WF-part10Source-20261227-231601.md: the whole section from the heading '## Task 1:' to the end of the file. Read it in full. Its AC ids are T1.AC1 to T1.AC7, the seven bullets under 'Acceptance criteria:' in order. Paths starting with ./artifacts/ are relative to the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-part10Source-20261227-231601 (the retries folder inside it stays forbidden). The checkout root is /home/coder/workspaces/worktrees/IronClaude/issue-1775.
Global constraints: The section '## Constraints' of the same plan file. Read it in full.
Start sha: 3f15de4b593071778e6903a57a35ce3744d8b8ad
Diff against the start snapshot: The diff is the raw file named on the 'raw:' line of the artifacts file t1-diff.md of that package. The source also asks for the same registration after an install, and the new test asserts it. The search in t1-search.md exits 1 because it matches nothing. The file mode is shown in t1-mode.md.
Codegraph context: index_state=fresh checked_at=2026-12-27T23:19:49Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1775 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1775. call codegraph only when index_state: fresh, never to widen scope.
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
