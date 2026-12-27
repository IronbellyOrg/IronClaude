0ae6c387d6f31a7083b789bd45d879b1c1ad2371
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=1767 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T002510Z-2fb87e0e.log sha256=2fb87e0ee53313ad19551e937a5d58bfdbefcd94717972419fb7bb19427038f5 bytes=87004 lines=1767 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=780b7fcb2df3acde118460cfd29fdb1233eb251b00c385beb15f204c739991d6 lines=53 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T002510Z-2fb87e0e.log>>

Global constraints: <<slot elided: name=global_constraints sha256=b6e534c313f5e71890341a63e8388e205418d3e10a9a85953bb914340a10ae00 lines=21 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T002510Z-2fb87e0e.log>>

Start sha: <<slot elided: name=start_sha sha256=a86c59c994647f89444e1df3876d28e1330776b75ac3b2c4ab2dcf06736cd2f2 lines=1 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T002510Z-2fb87e0e.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=154978435c7bf0c2c2864b733becab624a477ffcdd75004543c40e7202d26d0b lines=1378 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T002510Z-2fb87e0e.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=73d1aa2ddf0635b88fb3b60512011c3b996078eb17da7486d25a60ad9cf7306d lines=251 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T002510Z-2fb87e0e.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=8312d638890258ea0929e06a32cd8294273f2fe825ab9ce7879cadcce3986f95 lines=7 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T002510Z-2fb87e0e.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=8f0cba615c6de44a026b4f037420d774f6377691c0499b71f988adc14ff97f05 lines=26 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T002510Z-2fb87e0e.log>>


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
