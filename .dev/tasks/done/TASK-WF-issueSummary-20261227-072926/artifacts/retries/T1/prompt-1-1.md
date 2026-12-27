45bf1ea7c00f6d8e696765154eacb078f59cc130
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=29 of=96 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-1-20261227T073308Z-1b263c3a.log sha256=1b263c3a034ecb75827d0d8f8f941e79a3df298c108a46be917a5a2153d72a82 bytes=17336 lines=96 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=2bb626fa36a33b8ba6352056acbc4b3b297e396cd0497f0a45ea07d810b1db16 lines=18 raw=.dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-1-20261227T073308Z-1b263c3a.log>>
Global constraints: <<slot elided: name=global_constraints sha256=ddd9e4de38fd4d4c6f1e504f1ac2d03bfdbe4b5615ba49ef7f14666b450f9ea0 lines=7 raw=.dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-1-20261227T073308Z-1b263c3a.log>>
Start sha: <<slot elided: name=start_sha sha256=6bd8fdf12e764509b2e141a7aa57adfdb892124ce99ccbb8fbdee3f029962e63 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-1-20261227T073308Z-1b263c3a.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=90b455f7083acb1294bfa073bb455d10de29d6751c6d0f4af15138aaf1dc0bc7 lines=41 raw=.dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-1-20261227T073308Z-1b263c3a.log>>
 

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
