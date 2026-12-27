794c35fd89f9c175ecec6b820bc616bc2c777c3b
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=210 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T031431Z-b407152a.log sha256=b407152aeaef4dda6b391226ba702b32bcc8071738fdb243351e7e75fc0e8cf7 bytes=24447 lines=210 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=d6fe9304d39b1d220e5db36454f1715070a7bd4fa252400f2a5bdd1636607154 lines=27 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T031431Z-b407152a.log>>
Global constraints: <<slot elided: name=global_constraints sha256=bbf5dec5f01b01eb19d4bdb3ca1b4231e7b648ce85ba88a74bc5546f3f4be1a6 lines=20 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T031431Z-b407152a.log>>
Start sha: <<slot elided: name=start_sha sha256=2ad6d3740bf7872c9150729c6c66a68ff4fd1cfd6a2c8e9464e48eb072913d55 lines=1 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T031431Z-b407152a.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=5414be61c47270355ac0ad63ddfb71f61522496019501306e8ad7160741a5f20 lines=134 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T031431Z-b407152a.log>>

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
