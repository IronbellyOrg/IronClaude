0ae6c387d6f31a7083b789bd45d879b1c1ad2371
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=31 of=1721 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-2-20261227T003408Z-4e452f6c.log sha256=4e452f6c7bd96ad5be9465190fd50366b276c90c30d37e355d1402ef52d86057 bytes=87692 lines=1721 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=780b7fcb2df3acde118460cfd29fdb1233eb251b00c385beb15f204c739991d6 lines=53 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-2-20261227T003408Z-4e452f6c.log>>

Global constraints: <<slot elided: name=global_constraints sha256=b6e534c313f5e71890341a63e8388e205418d3e10a9a85953bb914340a10ae00 lines=21 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-2-20261227T003408Z-4e452f6c.log>>

Start sha: <<slot elided: name=start_sha sha256=a86c59c994647f89444e1df3876d28e1330776b75ac3b2c4ab2dcf06736cd2f2 lines=1 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-2-20261227T003408Z-4e452f6c.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=28d863fa566f33478d6a9e133ba0dfbdc023f7da238cc32e0ee5d5a777ef33f9 lines=1421 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-2-20261227T003408Z-4e452f6c.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=9846417a787300339fdde787efc0e5503117973d6827a592c6e31b6acede16e8 lines=150 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-2-20261227T003408Z-4e452f6c.log>>
 

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=877c6b16b08f8f9c3f9d71458787c4806792689501eb5df444405d274b6c422a lines=9 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-2-20261227T003408Z-4e452f6c.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=16b50e5f1e7825e1cbcaa0638b3aed40136f0f036ec5bf669c407079a570c2ce lines=35 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-2-20261227T003408Z-4e452f6c.log>>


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
