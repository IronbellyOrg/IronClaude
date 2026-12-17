90c84055e0aa2e0155cf3300fd238b05d49b2e82
Review one task for spec compliance.

Task brief: Task 15 of the plan /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/.dev/tasks/to-do/TASK-WF-buildI2CRequest-20261215-062230/TASK-WF-buildI2CRequest-20261215-062230.md, lines 185 to 195 (Read them; the task text and its Acceptance criteria bullets). The AC ids are T15.AC1, T15.AC2 and so on, one per bullet under "Acceptance criteria:" in order. The files and symbols the task names are under /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Global constraints: the "## Constraints" section of the same plan file (Read it).
Start sha: 90c84055e0aa2e0155cf3300fd238b05d49b2e82
Diff against the start snapshot: Read /tmp/i2c/diff-T15-2-1.txt (line 1 is the start sha; the rest is a tree-to-tree git diff of this task's changes, with .dev/tasks and .claude excluded). Read the live files under /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 to verify claims.
Delta diff from the previous reviewed tree (empty on the first review): Since the previous reviewed tree: map.md three sentences narrowed, ledger Summary count for select corrected. See the diff file.
Earlier blocking findings of this start (empty on the first review): F1.1 ledger Summary said select 9 but the rows that name select.md and record a change are 7. F1.2 map.md said plan/map.json holds the stories by size per owner, but by_size is a total over all stories (workmap.py:557-568). F1.3 map.md said a task of a person holding fewer stories than min_stories, but the count is per task (workmap.py:330-335). F1.4 map.md said a failed check prints a result line with the problem count and first problem, but the missing-map and stale-map failures print neither (iterplan.py:1660-1677).
Saved-probe re-check hit locations (may be empty): empty

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F2.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy .dev/implement/<slug>/retries/, managed <pkg>/artifacts/retries/) or .dev/troubleshoot/. A citation into either makes the verdict cannot-verify.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from review-*.md and repair-*.md; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
