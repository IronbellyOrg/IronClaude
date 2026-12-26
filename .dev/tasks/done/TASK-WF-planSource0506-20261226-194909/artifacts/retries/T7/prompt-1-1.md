54989309a2e23854deb6fa78ef11c057240bd751
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=1119 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-1-1-20261226T204857Z-e6107b9f.log sha256=e6107b9f216e8ddfb1bce04cda4de647395185a67038cbc667218d6cd589f4b4 bytes=92034 lines=1119 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=0833fe0e81b199636e558d65aa0959d03ae6c4cb728f9e6826b23ba1481ff8a1 lines=40 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-1-1-20261226T204857Z-e6107b9f.log>>

Global constraints: <<slot elided: name=global_constraints sha256=e6dfd561626204d2f4e8796c437e7a26acc95a8f3200b03841d077cecc15e718 lines=35 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-1-1-20261226T204857Z-e6107b9f.log>>

Start sha: <<slot elided: name=start_sha sha256=42abd688f070d1368c968569360bb5d27d6ee5362ee5462949c4860accd2c396 lines=1 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-1-1-20261226T204857Z-e6107b9f.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=0d86df8306c231bfe9f9dfbeaf350daf071889b23744304d00fad04444f8b668 lines=1013 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-1-1-20261226T204857Z-e6107b9f.log>>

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
