107d221baaf14ce879acda1a083d061951ba7fc3
Review one task for spec compliance.

Task brief: Task T6 of the plan at /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/TASK-WF-issueSummaryR2-20261224-193834.md, section "## Task 6: Make GLM the last resort of ordinary tier requests" (read that section: its text is the brief). Its AC ids are the bullets under its "Acceptance criteria:" in order: T6.AC1 to T6.AC5.
Global constraints: the "## Constraints" section of the same plan file.
Start sha: 107d221baaf14ce879acda1a083d061951ba7fc3
Diff against the start snapshot: read the whole file /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t6-review.diff
Codegraph context: index_state: fresh; checked_at: 2026-12-24T20:05:25Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1717; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1717. call codegraph only when index_state: fresh, never to widen scope. Dependents of named_fallback, _forward_tier and stand_in_tier not in the diff: _post and _forward_stand_in in src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py. The saved test run is artifacts/t6-tests.log and the sync check is artifacts/t6-verify-sync.log in the same plan folder; after the document fixes the sync check and tests/skills/test_model_alias_policy.py were run again. Do not rerun the two shim test files (they take about ten minutes); you may run single tests with -k.
Delta diff from the previous reviewed tree (empty on the first review): read the file /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t6-delta.diff
Earlier blocking findings of this start (empty on the first review):
F1.2 sev=blocking trigger=B2 ac=scope at=docs/reference/model-aliases.md:185 anchor=src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:963 chk=n,y,n,n family=audit-line-wording fix=Say the TIER line with "-> <GLM model>; answered" shows when GLM answered first=A1 origin=new: The new sentence says the log line ends in "answered"; it continues with status and count.
Saved-probe re-check hit locations (may be empty): docs/reference/model-aliases.md:208, src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:116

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
