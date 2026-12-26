82f4ddf74488c8cbb98ccd4b4454b925f0ff2176
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=472 truncated=no
raw: .dev/evidence/TASK-WF-plan05FailureRea-20261226-030233/prompt-1-1-20261226T032059Z-6c1ca2ab.log sha256=6c1ca2abbac29bec11d8de64a1a3bd8d86f9f83b70fdb13c49c112c7903e7ff4 bytes=33166 lines=472 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=d605dda5bffc2735f6612abb01ac13d59d26b01d5e12f539fb2db4eddc69270a lines=27 raw=.dev/evidence/TASK-WF-plan05FailureRea-20261226-030233/prompt-1-1-20261226T032059Z-6c1ca2ab.log>>
Global constraints: <<slot elided: name=global_constraints sha256=f7ce991dd09a8d7c016f492066bad350b0a81c7c91a367d1edb1b12a4519179c lines=15 raw=.dev/evidence/TASK-WF-plan05FailureRea-20261226-030233/prompt-1-1-20261226T032059Z-6c1ca2ab.log>>
Start sha: <<slot elided: name=start_sha sha256=90cbbb39140723f574f1811b5fcd98ac538cd8fc973468c5754c92e6a77222fe lines=1 raw=.dev/evidence/TASK-WF-plan05FailureRea-20261226-030233/prompt-1-1-20261226T032059Z-6c1ca2ab.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=bedf2b0dc9c4f401f50add7048f4ce17a85e5a02da73e2efa94ad05674348d99 lines=402 raw=.dev/evidence/TASK-WF-plan05FailureRea-20261226-030233/prompt-1-1-20261226T032059Z-6c1ca2ab.log>>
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
