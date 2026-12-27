73756aec39428a5009945e482febdd8adc3d22ca
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=32 of=303 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T011201Z-dda571ec.log sha256=dda571ec7e74d1c197b650c09f25f49b8692ac5a4f8b21357bedc8611cb69081 bytes=22254 lines=303 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=9ecf32849995eb44d374f13d4d28b5f8276b9b8379880ac1f163a7ba4944f100 lines=24 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T011201Z-dda571ec.log>>

Global constraints: <<slot elided: name=global_constraints sha256=b6e534c313f5e71890341a63e8388e205418d3e10a9a85953bb914340a10ae00 lines=21 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T011201Z-dda571ec.log>>

Start sha: <<slot elided: name=start_sha sha256=26a2929e6ee3e82db42ec534f6c539ebd6300a5dc49e68ea8a44640c9c9d5768 lines=1 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T011201Z-dda571ec.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=95e54c978bacc64c641aeef8d85b5fe3e8c8f03d835f169ce687d3d326fdf0d4 lines=184 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T011201Z-dda571ec.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=044a981adf8acd5e12c3213f93fdcae7ab95b823d126e3ec07f2d8c3667e9f72 lines=19 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T011201Z-dda571ec.log>>
 
 

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=d0e70af1baf765c0572b108d15d06a08b395717a2323d7d4ab5a5fa5a1a86579 lines=2 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T011201Z-dda571ec.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=50d5d8d53bef6ea2b45eac4df221d130ffe695d897fcea9fb33cc48db06f3729 lines=20 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T011201Z-dda571ec.log>>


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
