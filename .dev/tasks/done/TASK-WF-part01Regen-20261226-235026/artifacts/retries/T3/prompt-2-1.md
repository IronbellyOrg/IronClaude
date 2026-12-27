08952a593787640f06f2ea6a614578f806b96193
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=977 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T010121Z-1ca91876.log sha256=1ca9187624b07df186913aa723f766f6a279f2573371f2fec99be7610bfb2fa0 bytes=64725 lines=977 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=37da525b760bd27093ce4fe0cae5cc0c3c0c8604c31b3eeee94f92ed9865e861 lines=31 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T010121Z-1ca91876.log>>

Global constraints: <<slot elided: name=global_constraints sha256=b6e534c313f5e71890341a63e8388e205418d3e10a9a85953bb914340a10ae00 lines=21 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T010121Z-1ca91876.log>>

Start sha: <<slot elided: name=start_sha sha256=adf15498ff86d496258931a177310f473a2606b0df222ebff1db89aa52ff2e86 lines=1 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T010121Z-1ca91876.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=c85189ab062e669634f0bfdefda7606798d2a1bc93b370eb2a563fc027b4d78f lines=825 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T010121Z-1ca91876.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=57465cad4bcc51ef0a4342c008048101e5c8b752dc06477aceb9d09ff369f0db lines=62 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T010121Z-1ca91876.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=d0052148923d7adcb0a15c81bbdd5def398d004904d57cab374b8e4cf756444a lines=3 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T010121Z-1ca91876.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=c76e9a88adbf0ffa04dee3d194edf654f32eb68766187e0be432acd81ddfd801 lines=4 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T010121Z-1ca91876.log>>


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
