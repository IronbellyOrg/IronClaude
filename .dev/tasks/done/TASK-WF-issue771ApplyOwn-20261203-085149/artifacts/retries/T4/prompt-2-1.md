c809fdfd30633d999b3dd272b379a3e2b7761068
Review one task for spec compliance.

Task brief: the text of T4 in the plan /home/coder/workspaces/worktrees/IronClaude/issue-771-a5/.dev/tasks/to-do/TASK-WF-issue771ApplyOwn-20261203-085149/TASK-WF-issue771ApplyOwn-20261203-085149.md, lines 62-76 (read those lines; the AC ids are T4.AC1, T4.AC2 ... in the order of its Acceptance criteria bullets)
Global constraints: the '## Constraints' section of the same plan file
Start sha: c809fdfd30633d999b3dd272b379a3e2b7761068
Diff against the start snapshot: read the file /tmp/impl-771/T4b.diff (a git diff against the start snapshot; new untracked files are shown in full; it ends with a Codegraph context block)
Delta diff from the previous reviewed tree (empty on the first review): read the file /tmp/impl-771/T4-delta2.diff (git diff from the previous reviewed tree)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=T4.AC3 at=src/superclaude/core/WORKER-CONTRACT.md:421 anchor="Cite that record wherever a text says A5 is approved." chk=amiss:n,false:n,harm:n,constraint:y family=a5-approval-citation fix=change the opening of the last sentence of line 421 to "Since the owner approved amendment A5 on 2026-12-03 (issue 771), a launched agent..." covers="the first and the third say the owner approved A5 on 2026-12-03 (issue 771)" first=start origin=new: Line 421 says A5 was approved with a date but no issue 771 citation and no record link. Line 300 does carry "(issue 771)".
Saved-probe re-check hit locations (may be empty): probe a5-approval-citation: 300:approved amendment A5 421:approved amendment A5 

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
