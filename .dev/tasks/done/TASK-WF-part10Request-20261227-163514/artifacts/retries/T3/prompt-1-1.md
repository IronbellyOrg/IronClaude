0c820c46531dcb0ab9e033df006bc13086001af4
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=33 truncated=no
raw: .dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-1-1-20261227T171123Z-9b6b881c.log sha256=9b6b881cf1db645ad0ae040d5587a30e855118db67e48e3bc227d326d97dda96 bytes=4546 lines=33 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=1d341c6ee89c227a33b846ee3332525057d212471355b2a07f82d8d5a34c6770 lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-1-1-20261227T171123Z-9b6b881c.log>>
Global constraints: <<slot elided: name=global_constraints sha256=1251d85256d577f9737ce1628f57fdf0d738c35fb85528a722f268ecbf619341 lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-1-1-20261227T171123Z-9b6b881c.log>>
Start sha: <<slot elided: name=start_sha sha256=b65d35eb11a0e2dfbfb4dfe28b2d149df2db453ce38c2ba13527039ebc2b686e lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-1-1-20261227T171123Z-9b6b881c.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=e53637d1cd80f379d139e1d409c733de74f0dd3e0c92818bcf4a72af10a5a6ca lines=3 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-1-1-20261227T171123Z-9b6b881c.log>>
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
