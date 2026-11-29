b8a9da5a079ac1b7b69d0610d98e8a433dece927
Review one task for spec compliance.

Task brief: Task 5 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/TASK-WF-designSpec-20261129-000611.md, lines 75-84 (Read those lines: the task text, then its "Acceptance criteria:" bullets, which are T5.AC1 T5.AC2 T5.AC3  in source order). The task depends on earlier tasks of the same plan; the plan's design is /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/source.md.
Global constraints: the "## Constraints" section of the same plan, lines 17-26 (Read them).
Start sha: b8a9da5a079ac1b7b69d0610d98e8a433dece927
Diff against the start snapshot: Repository root /home/coder/workspaces/worktrees/IronClaude/issue-877 (the checked-out branch clayphi/issue-877). The diff is saved at /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/artifacts/review-input/T5-2-2-diff.txt (36 lines); Read it in full. New files over 200 lines are given by path and hash: Read them at that path. Codegraph context: index_state: fresh, checked_at: 2026-11-29T03:05:17Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877. Call codegraph only when index_state: fresh, never to widen scope. This task changes documents and evidence files under .dev/ only, so Q2b found no code dependents (Grep/Read floor).
Delta diff from the previous reviewed tree (empty on the first review): saved at /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/artifacts/review-input/T5-2-2-delta.txt (Read it)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/commands/spec-panel.md:463 anchor=src/superclaude/commands/spec-panel.md:465 ("## Boundaries") chk=n,y,n,n family=citation-range fix=change "[today]:453-466" to "[today]:453-463" in table row 9 first=A1 origin=new: The `## Unattended mode` section runs from line 453 to 463 and `## Boundaries` starts at line 465, so the cited range runs past the end of the section. (Reviewer's own prose label: Note; the label is not read, the false-claim answer is y with a passing anchor.)
F2.1 sev=blocking trigger=B2 ac=T5.AC1 at=.dev/research/spec-panel-variants-877/findings.md:25 anchor=src/superclaude/commands/spec-panel.md:268 chk=n,y,n,n family=citation-path fix=in field 4 replace "sends the reviewer to `src/superclaude/rules/prompts/document_review_loop_prompts.md`" with "sends the reviewer to `~/.claude/rules/prompts/document_review_loop_prompts.md` (source `src/superclaude/rules/prompts/document_review_loop_prompts.md`, line 62 holds the quoted sentence)" first=A1 origin=late: Today's hard-gate text at spec-panel.md:268 names the installed path ~/.claude/rules/prompts/..., not the src/superclaude/... path the record states; the quoted sentence is real at src/superclaude/rules/prompts/document_review_loop_prompts.md:62. (Reviewer's prose said Note if graded by form; the false-claim answer is y with a passing anchor.)
Saved-probe re-check hit locations (may be empty): Saved probes re-run. probe-1-1 (family citation-range): every [today]:a-b range in .dev/research/spec-panel-variants-877/findings.md at lines 21 25 32 37 . probe-2-1 (family citation-path): hits of 'document_review_loop_prompts' at .dev/research/spec-panel-variants-877/findings.md:25 .dev/research/spec-panel-variants-877/work/diff-stoprule.diff:66 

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
