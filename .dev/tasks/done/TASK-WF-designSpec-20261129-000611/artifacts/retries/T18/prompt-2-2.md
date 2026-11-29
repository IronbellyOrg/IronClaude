e90d324aadf9551a06982ba4a0b916a366804c51
Review one task for spec compliance.

Task brief: Task 18 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/TASK-WF-designSpec-20261129-000611.md, lines 228-240 (Read those lines: the task text, then its "Acceptance criteria:" bullets, which are T18.AC1 T18.AC2 T18.AC3 T18.AC4 T18.AC5 T18.AC6  in source order). The task depends on earlier tasks of the same plan; the plan's design is /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/source.md.
Global constraints: the "## Constraints" section of the same plan, lines 17-26 (Read them).
Start sha: e90d324aadf9551a06982ba4a0b916a366804c51
Diff against the start snapshot: Repository root /home/coder/workspaces/worktrees/IronClaude/issue-877 (the checked-out branch clayphi/issue-877). The diff is saved at /tmp/impl877/T18-3.diff (515 lines); Read it in full. New files over 200 lines are given by path and hash: Read them at that path. Codegraph context: index_state: fresh, checked_at: 2026-11-29T03:05:17Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877. Call codegraph only when index_state: fresh, never to widen scope. This task changes documents and evidence files under .dev/ only, so Q2b found no code dependents (Grep/Read floor).
Delta diff from the previous reviewed tree (empty on the first review): saved at .dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/artifacts/review-input/T18-2-2-delta.txt (Read it)
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B2 ac=scope at=.dev/research/spec-panel-variants-877/findings.md:572 anchor=.dev/research/spec-panel-variants-877/findings.md:289-306 chk=n,y,n,n family=stale-count fix=change "ten-case proposed test matrix" to "fourteen-case" (the Stoprule matrix has 14 rows), then re-run the section 7 checks and re-save verification.txt first=A1 origin=late: the manifest text says the matrix is ten-case; the table has 14 cases (four rows were added by the independent-review fixes before A1)
F2.2 sev=blocking trigger=B2 ac=scope at=.dev/research/spec-panel-variants-877/findings.md:615 anchor=.dev/research/spec-panel-variants-877/findings.md:396-409 chk=n,y,n,n family=stale-count fix=change "The seven Diffgate cases of FR-17 below" (row E1, Tests to add) and "the seven rows of Diffgate proposed behaviour cases" (line 650) to ten, then re-run the checks and re-save verification.txt first=A1 origin=late: the Diffgate case table has 10 rows (three were added by the independent-review fixes before A1)
Saved-probe re-check hit locations (may be empty): Saved probe probe-1-1 (family index-line-cite) re-run: no VERIFIED row of the index lacks a line (check 2.8 passes).
Saved probe probe-2-1 (family stale-count) re-run: lines 572, 615 and 650 of .dev/research/spec-panel-variants-877/findings.md were edited to the real counts (14, 10, 10); the other hits of the pattern count bullets, issues or hunks and match their tables.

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
