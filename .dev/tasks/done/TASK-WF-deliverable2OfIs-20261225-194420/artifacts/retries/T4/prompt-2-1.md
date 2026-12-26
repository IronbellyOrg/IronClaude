3575d8d70118fb05deb22e3b606fc1c7dfc3c5ef
Review one task for spec compliance.

Task brief: Task 4 (ledger id T4) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/TASK-WF-deliverable2OfIs-20261225-194420.md: read its section '## Task 4' in full (body and 'Acceptance criteria'). The AC ids are T4.AC1 to T4.AC8, the 8 acceptance bullets in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1793. Paths written as ./artifacts/ in the plan are inside the plan's folder.
Global constraints: the '## Constraints' section of the same plan file; read it in full.
Start sha: 3575d8d70118fb05deb22e3b606fc1c7dfc3c5ef
Diff against the start snapshot: saved at /tmp/sc-impl-1793-d2/T4-r2-1.diff (read it in full; it holds what this task created or changed: .dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/codegraph-evaluation.md). You may read the current files in the repository, and any file the diff names by path, to check line numbers and quoted lines.
The record is also at .dev/issues/1793/codegraph-evaluation.md (not in the diff because that folder is not tracked); compare the two with cmp. Its sources are artifacts/t1-frozen-cases.md, artifacts/t2-callers-comparison.md and artifacts/t3-outline-comparison.md in the plan folder.
Codegraph context
index_state: fresh
checked_at: 2026-12-25T19:49:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1793
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1793
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none (this task changed no symbol).
Delta diff from the previous reviewed tree (empty on the first review): saved at /tmp/sc-impl-1793-d2/T4-delta-2-1.diff (read it in full; it is the change since the tree the first review read, 2d1ba2ef9a6e2fa47c750ffbf8498944c937b84a)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC3 at=.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/codegraph-evaluation.md:29 anchor="The record shows the frozen hash, its time, and a later time for the first result" chk=y,n,n,n family=unsourced-claim fix=Name the file that holds the first hash of 19:52:03Z and the check that found the 245/244 line, or cut the paragraph down to what the hash file shows first=A1 origin=new: The record says the frozen file was first hashed at 19:52:03Z, corrected in one line and hashed again. No file I may read holds that time or that check: a search of the plan folder outside the retries folder finds "19:52:03" only in the record itself, and `t1-frozen-cases.sha256` holds only the 19:58:20Z hash. The statement decides nothing, because the 19:58:20Z hash is older than the first copy (20:00:06Z) either way, but it is an evidence claim with no evidence row.
F1.2 sev=blocking trigger=B1 ac=T4.AC7 at=.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/codegraph-evaluation.md:108 anchor="Every number in the record equals the number in the Task 2 or Task 3 file it came from" chk=y,n,n,n family=unsourced-claim fix=Replace the sentence with one that gives no counts, for example "What a skip would save was not measured.", in both copies of the record first=A1 origin=new: The record says the impact call "made one status read, one outline read, three symbol lookups, one callers query, one impact query and a few searches". None of these counts is in `t2-callers-comparison.md`, `t3-outline-comparison.md`, or the saved impact output (`/tmp/cg-eval-t2-impact-out.I0XNTaFl/impact.md` and `return-contract.yaml`). It supports the third of four reasons for `keep`; the two reasons the plan requires stand without it.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/codegraph-evaluation.md:29 (the sentence about the earlier hash; it now names two files as its evidence, and for this one claim you may read those two files: .dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/retries/T1/review-1.md and .dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/retries/T1/probe-1-1.md); .dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/codegraph-evaluation.md:108 (the sentence about what a skip would save); .dev/issues/1793/codegraph-evaluation.md (the second copy, must be byte-identical)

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
