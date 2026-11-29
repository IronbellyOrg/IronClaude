42b71b82743e5ae9e32c59722e5b7b24840e6018
Review one task for spec compliance.

Task brief: Task 11 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/TASK-WF-designSpec-20261129-000611.md, lines 147-156 (Read those lines: the task text, then its "Acceptance criteria:" bullets, which are T11.AC1 T11.AC2 T11.AC3  in source order). The task depends on earlier tasks of the same plan; the plan's design is /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/source.md.
Global constraints: the "## Constraints" section of the same plan, lines 17-26 (Read them).
Start sha: 42b71b82743e5ae9e32c59722e5b7b24840e6018
Diff against the start snapshot: Repository root /home/coder/workspaces/worktrees/IronClaude/issue-877 (the checked-out branch clayphi/issue-877). The diff is saved at /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/artifacts/review-input/T11-2-1-diff.txt (51 lines); Read it in full. New files over 200 lines are given by path and hash: Read them at that path. Codegraph context: index_state: fresh, checked_at: 2026-11-29T03:05:17Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877. Call codegraph only when index_state: fresh, never to widen scope. This task changes documents and evidence files under .dev/ only, so Q2b found no code dependents (Grep/Read floor).
Delta diff from the previous reviewed tree (empty on the first review): saved at /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/artifacts/review-input/T11-2-1-delta.txt (Read it)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T11.AC1 at=.dev/research/spec-panel-variants-877/findings.md:256 anchor=.dev/experiments/346-validation/phase5/final-bundle/builds/ponytail/repo-files/src/superclaude/skills/sc-fix-audit/scripts/fix_audit.py:471-473 chk=n,y,n,n family=rule-statement-wrong fix=in field 10 change "requires exactly one table and one JSON block" to "requires exactly one table and at most one JSON block" and cite fix_audit.py:456-457 and :471-473 first=A1 origin=new: The sentence "K2 ... requires exactly one table and one JSON block, [pscript]:454-472" is false against the code: line 457 requires exactly one table, line 471 fails only when there is more than one fence, so zero JSON blocks pass. (Reviewer's own label: Medium; the false-claim answer is y with a passing anchor.)
Saved-probe re-check hit locations (may be empty): Saved probe probe-1-1 (family rule-statement-wrong) re-run: sentences naming K2 or K1 to K10 at lines 227 246 256 of .dev/research/spec-panel-variants-877/findings.md (line 256 edited; lines 227 and 246 read as accurate apart from the K1-K10 line label recorded as a minor)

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
