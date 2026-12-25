a36685396ac79e1a1cbb6568f1c3d5d96b5e2136
Review one task for spec compliance.

Task brief: Task 9 (ledger id T9) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-071622/TASK-WF-designSpecR2-20261225-071622.md: read its section '## Task 9' in full (body and 'Acceptance criteria'). The AC ids are T9.AC1 to T9.AC3, the 3 acceptance bullets in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1793. The test log of the implementer's run is /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-071622/artifacts/t9-test.log.
Global constraints: the '## Constraints' section of the same plan file; read it in full.
Start sha: a36685396ac79e1a1cbb6568f1c3d5d96b5e2136
Diff against the start snapshot: saved at /tmp/sc-impl-1793/T9-r2-1.diff (read it in full; it holds this task's changes to: src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md, src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md, tests/pr_submit/test_static_grep.py, tests/commands/test_auggie_review_engine.py). You may read the current files in the repository to check line numbers.
Delta diff from the previous reviewed tree (empty on the first review): saved at /tmp/sc-impl-1793/T9-delta-2-1.diff (read it in full)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1793/src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md:30 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1793/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:281 chk=n,y,n,n family=verify-pointer fix=change "(the first bullet of that step)" to "(the first two bullets of that step)" first=A1 origin=new: VERIFY says the first bullet of step 3 covers both "the line exists" and "the cited snippet actually appears on that line". In SKILL the first bullet (line 280) only says to read the cited line; the snippet match is the second bullet, the "Match rule" (line 281). The pointer is half wrong, though a reader lands one line away.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md:30:   (where possible) confirm the cited snippet actually appears on that line (the first two bullets of that step).;src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md:31:2. For PR/diff mode, additionally confirm the line is within the diff hunks (the PR/diff bullet of that step).;src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md:33:   promote on success, **drop and log** on failure (the `needs-grounding` bullet of that step).;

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
