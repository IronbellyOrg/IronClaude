5b5092bf611ce5e2c8da658219afb77658f26b1a
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=153 truncated=no
raw: .dev/evidence/TASK-WF-part2Summary-20261227-183152/prompt-1-1-20261227T184316Z-3c87215b.log sha256=3c87215b5c8d9669a78ac6e87ec9322121c7d351a42351b2ac5867dde4e75aa3 bytes=9706 lines=153 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=070443fdb06cd551a21e342d5d132559642cb04cb33aa431717bbe681bf5bddc lines=20 raw=.dev/evidence/TASK-WF-part2Summary-20261227-183152/prompt-1-1-20261227T184316Z-3c87215b.log>>
Global constraints: <<slot elided: name=global_constraints sha256=779d247700d46aecea5d1b2c88ef09b8ec1a144b4def84dc134d4003e6952cc5 lines=7 raw=.dev/evidence/TASK-WF-part2Summary-20261227-183152/prompt-1-1-20261227T184316Z-3c87215b.log>>


Start sha: <<slot elided: name=start_sha sha256=260f3423d4f893b5b3a3f194534fcf8a372df95061d289a47217885499d452a6 lines=1 raw=.dev/evidence/TASK-WF-part2Summary-20261227-183152/prompt-1-1-20261227T184316Z-3c87215b.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=4a1ba76dddf214ca6fc4b3a9abf6149b63bb06c6f3639845c6923be98a5ce92c lines=95 raw=.dev/evidence/TASK-WF-part2Summary-20261227-183152/prompt-1-1-20261227T184316Z-3c87215b.log>>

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
