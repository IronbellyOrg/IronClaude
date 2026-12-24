c16c9f58e1a2434e0b8efe342f0eaf028e43fd9f
Review one task for spec compliance.

Task brief: Task T5 of the plan at /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/TASK-WF-issueSummaryR2-20261224-193834.md, section "## Task 5: Document the seat rules" (read that section: its text is the brief). Its AC ids are the bullets under its "Acceptance criteria:" in order: T5.AC1 to T5.AC4.
Global constraints: the "## Constraints" section of the same plan file.
Start sha: c16c9f58e1a2434e0b8efe342f0eaf028e43fd9f
Diff against the start snapshot: read the whole file /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t5-review.diff
Codegraph context: index_state: fresh; checked_at: 2026-12-24T20:05:25Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1717; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1717. call codegraph only when index_state: fresh, never to widen scope. No symbol changed (documents and two comments). The saved test run is artifacts/t5-tests.log in the same plan folder; after the document fixes only tests/skills/test_model_alias_policy.py was run again.
Delta diff from the previous reviewed tree (empty on the first review): read the file /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t5-delta.diff
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B2 ac=T5.AC1 at=docs/reference/review-panel-live7.md:65 anchor=src/superclaude/cli/review/data/review-tiers.default.json:33 chk=n,y,n,n family=stale-tier3-draw fix=Say that tier2b adds only Terra beyond what the two Tier 3 seats can draw, and point at the no-repeat rule covers="Both documents match the code after Task 1" first=start origin=inherited: The page says tier2b adds Terra and Muse Wonder 1.0 beyond what t3 can draw; Muse Wonder 1.0 is now a Tier 3 stand-in.
F2.1 sev=blocking trigger=B2 ac=T5.AC1 at=docs/reference/model-aliases.md:27 anchor=src/superclaude/cli/review/data/review-tiers.default.json:15 chk=n,y,n,n family=names-count fix=Drop the number covers="Both documents match the code after Task 1" first=start origin=inherited: The page says the tier file's names map has 14 entries; it has 15.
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
