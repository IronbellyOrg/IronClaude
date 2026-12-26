3bbf5e5ed20fc95456960c824925ae361336002f
Review one task for spec compliance.

Task brief: Task 1 (ledger id T1) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/TASK-WF-deliverable2OfIs-20261225-194420.md: read its section '## Task 1' in full (body and 'Acceptance criteria'). The AC ids are T1.AC1 to T1.AC7, the 7 acceptance bullets in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1793. Paths written as ./artifacts/ in the plan are inside the plan's folder.
Global constraints: the '## Constraints' section of the same plan file; read it in full.
Start sha: 3bbf5e5ed20fc95456960c824925ae361336002f
Diff against the start snapshot: saved at /tmp/sc-impl-1793-d2/T1-r2-1.diff (read it in full; it holds the two files this task created: .dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/t1-frozen-cases.md and .dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/t1-frozen-cases.sha256). You may read the current files in the repository to check line numbers and quoted source lines.
Codegraph context
index_state: fresh
checked_at: 2026-12-25T19:49:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1793
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1793
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none (this task changed no symbol; it created two files under the plan's artifacts folder).
Delta diff from the previous reviewed tree (empty on the first review): saved at /tmp/sc-impl-1793-d2/T1-delta-2-1.diff (read it in full; it is the change since the tree the first review read, 44e5ed5dc8aab5c9e3cd3f157f4928fe397103c4)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T1.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/t1-frozen-cases.md:226 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1793/src/superclaude/pr_submit/fsm.py:244 chk=n,y,n,n family=outline-line-text fix=Before any comparison starts, make the number and the quoted text agree (either L = 244 with the `authorized = bool(...)` text, or L = 245 with `return PushDecision(`), then retake the hash and its time first=A1 origin=new: The frozen file says line 245 holds `authorized = bool(p1 and p2 and p3 and p4 and p5 > 0)`, but in the live file that text is on line 244 and line 245 is `return PushDecision(`. Both lines are inside `evaluate_push_decision` (221 to 252), and all three ways pick by the number L alone, so the picked ranges and the outline result do not change whichever is used.
Saved-probe re-check hit locations (may be empty): /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/t1-frozen-cases.md:226 (the only line of the frozen file that names 244 or 245); /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/t1-frozen-cases.sha256:1-3 (hash retaken after the fix)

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
