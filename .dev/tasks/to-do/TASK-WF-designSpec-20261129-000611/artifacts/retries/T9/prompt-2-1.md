d23eb66d87a124f5a21b91f86b521366b1e288d5
Review one task for spec compliance.

Task brief: Task 9 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/TASK-WF-designSpec-20261129-000611.md, lines 122-132 (Read those lines: the task text, then its "Acceptance criteria:" bullets, which are T9.AC1 T9.AC2 T9.AC3 T9.AC4  in source order). The task depends on earlier tasks of the same plan; the plan's design is /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/source.md.
Global constraints: the "## Constraints" section of the same plan, lines 17-26 (Read them).
Start sha: d23eb66d87a124f5a21b91f86b521366b1e288d5
Diff against the start snapshot: Repository root /home/coder/workspaces/worktrees/IronClaude/issue-877 (the checked-out branch clayphi/issue-877). The diff is saved at /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/artifacts/review-input/T9-2-1-diff.txt (60 lines); Read it in full. New files over 200 lines are given by path and hash: Read them at that path. Codegraph context: index_state: fresh, checked_at: 2026-11-29T03:05:17Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877. Call codegraph only when index_state: fresh, never to widen scope. This task changes documents and evidence files under .dev/ only, so Q2b found no code dependents (Grep/Read floor).
Delta diff from the previous reviewed tree (empty on the first review): saved at /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/artifacts/review-input/T9-2-1-delta.txt (Read it)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T9.AC1 at=.dev/research/spec-panel-variants-877/findings.md:152 anchor="a reason of at most three sentences citing field 7" chk=y,n,n,n family=ledger-field8-reason fix=add a citation of field 7 to the reason in field 8, keep it to three sentences first=A1 origin=new: Field 8 has one outcome (retire) and three sentences but never cites field 7, which the template (merged-requirements.md:227) and T9.AC1 require.
F1.2 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/research/spec-panel-variants-877/findings.md:152 anchor=.dev/research/spec-panel-variants-877/findings.md:53 chk=n,y,n,n family=ledger-field8-reason fix=name the contracts retire drops (held-count disclosure, fix map per hunk, computed re-review surface) and where each lives afterwards or say it is dropped; do not rely on "compared in the table" first=A1 origin=new: Sentence 3 of field 8 says the rest of the ledger's contracts are already in the shared skeleton or compared in the table; nothing read supports it, and Stoprule field 5 (findings.md:53) says stoprule does not carry held-count disclosure or the fix map per hunk.
F1.3 sev=blocking trigger=B4 ac=scope at=.dev/research/spec-panel-variants-877/findings.md:131 anchor="the comparison with today's spec-panel by contract (prose, executable enforcement or both)" chk=n,n,n,y family=ledger-field4-contracts fix=put a short per-contract list in field 4, each with its [today] line and whether prose, executable or both first=A1 origin=new: The task text asks for this comparison inside the record; field 4 only points to the cross-variant table, which is empty in this diff.
Saved-probe re-check hit locations (may be empty): Saved probe probe-1-1 re-run. Family ledger-field8-reason (field 8 of each record): 59 152 of .dev/research/spec-panel-variants-877/findings.md. Family ledger-field4-contracts (the pointer sentence): 25 of .dev/research/spec-panel-variants-877/findings.md (the Ledger record's per-contract comparison replaced its pointer; the Stoprule record keeps its pointer).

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
