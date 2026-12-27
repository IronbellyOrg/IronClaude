6d0083aa4077db8df280184a433920be51f738ed
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=32 of=1128 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T022242Z-44ae0183.log sha256=44ae018373762c8a5d99b44c6972175801b89c1f223249adf2246e57d4842424 bytes=57565 lines=1128 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=8eb17e12453e4846d7dae33788b73ada7feb53eddc74ae08c6a87a99a20a889f lines=37 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T022242Z-44ae0183.log>>

Global constraints: <<slot elided: name=global_constraints sha256=b6e534c313f5e71890341a63e8388e205418d3e10a9a85953bb914340a10ae00 lines=21 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T022242Z-44ae0183.log>>

Start sha: <<slot elided: name=start_sha sha256=8add4cfc54b2ee6271003017b3f12cd9f5fae967cc2ac91b8f49900478fb3f8a lines=1 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T022242Z-44ae0183.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=7fb8ff18050712957b2f0310d97cdbe8cbc3f164c4ad1295643cb3ee71d50938 lines=871 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T022242Z-44ae0183.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=67851646b3ee8bcee832da30cb2be3fe514f34808eb394e46c7e0a3dc1bf70c2 lines=147 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T022242Z-44ae0183.log>>
 
 

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=7c7b6241df8c23414336cbdbe6369e9dfc6f8b15fde72610310a358264ed8d4c lines=4 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T022242Z-44ae0183.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=06dbd07ea2f5b61f3d4d79cd7882981aba765916fcc9b5bc9663b2c602539f6d lines=15 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T022242Z-44ae0183.log>>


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
