39792f8ba6e92327ad2384c96d7cfe8a7253f58b
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=101 truncated=no
raw: .dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T053203Z-53d1cc74.log sha256=53d1cc7485d1f8f612c289d4eb14f6882eb7aae67e80a066a74b441940df155b bytes=10583 lines=101 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=dd30e8d8d917e7bc32fd26121bb9f70f4006a17e9e921fe1f9e14f0eca758d3a lines=18 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T053203Z-53d1cc74.log>>
Global constraints: <<slot elided: name=global_constraints sha256=22352d0db1f90715faf408c1305adf3febeac9731dbcc3f3021edb3349d2a019 lines=15 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T053203Z-53d1cc74.log>>
Start sha: <<slot elided: name=start_sha sha256=130cde888b3010b74cae03f7bde74c0090230ac1f7b8b0e97f39145c053b1a32 lines=1 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T053203Z-53d1cc74.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=12377cf969fcc1cb2587f6919158b831ef39b35d682d18970b3c5282fdd2d26f lines=40 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T053203Z-53d1cc74.log>>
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
