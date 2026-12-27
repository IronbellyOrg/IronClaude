e8302522763e9bcba5bada7b45f9ca2c61e8a14c
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=35 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132659Z-38cc3952.log sha256=38cc395222f050dc5b323c9c87be5b512011b1d30694de44d520b6aed25872fa bytes=4666 lines=35 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e031c081fb97304571b61aeec1031146b49ca84576ea6a84afcd1d446de8a84b lines=1 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132659Z-38cc3952.log>>
Global constraints: <<slot elided: name=global_constraints sha256=6d6c3fa9763e239fa2867795ae863952bfa15747d1f6c4ccd8533ae3acd07311 lines=1 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132659Z-38cc3952.log>>
Start sha: <<slot elided: name=start_sha sha256=c85440291e98d5c3eb4d4baaec3d9afcf4c7f2f04ab312dab2ad22a1cfde70a3 lines=1 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132659Z-38cc3952.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=dbfe7488e61b5299f954d32647262914b8684072fef8597a3c9c1b44965f1310 lines=3 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132659Z-38cc3952.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=723cc5c4688612b6bc20e6603c711e7f970ce0c33f9fda0990282ffe38c2ed9e lines=1 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132659Z-38cc3952.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=4f19e1ef4398b50b4cf8163fa50dbb7b6052e27234949f3a53625346f61d19ef lines=2 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132659Z-38cc3952.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=684cc0070cdc7121c48057a9a010a1da1050b17cdf112dc2f03908d7b5da6ab4 lines=2 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132659Z-38cc3952.log>>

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
