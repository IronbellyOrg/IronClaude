f216907bdeecc0267aceec16366780259044d4c6
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=303 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/prompt-1-1-20261227T011627Z-242cbaf7.log sha256=242cbaf78f1347f7e36dcefff635bf636c5c5edb56e254a012328a89823d4ceb bytes=27785 lines=303 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=26f95894a215aebe421fa5ffa6cccf368270cb89ac91100d44e7936d9f4c9bd0 lines=32 raw=.dev/evidence/TASK-WF-part13Source-20261227-005919/prompt-1-1-20261227T011627Z-242cbaf7.log>>
Global constraints: <<slot elided: name=global_constraints sha256=fc7f63fb286253aa69bb62e11a57c1aefaadf30ece4214f6501a418aaaf6e115 lines=16 raw=.dev/evidence/TASK-WF-part13Source-20261227-005919/prompt-1-1-20261227T011627Z-242cbaf7.log>>
Start sha: <<slot elided: name=start_sha sha256=7073fe44fb67a375a592566eaf14a4baa329943bc0c3709d0c3769a1ea55d5e8 lines=1 raw=.dev/evidence/TASK-WF-part13Source-20261227-005919/prompt-1-1-20261227T011627Z-242cbaf7.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=7f7b15e2d2f78a164073f14818db81755066fbe788658c29edf5ea96b1453216 lines=227 raw=.dev/evidence/TASK-WF-part13Source-20261227-005919/prompt-1-1-20261227T011627Z-242cbaf7.log>>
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
