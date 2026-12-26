2fa8aa67236a0635dd083783e86090f3ba049223
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=484 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-2-20261226T031311Z-b144dee6.log sha256=b144dee6a5dda06d3421da91548eda6ef7925af0519caaa18305490da95b0859 bytes=39086 lines=484 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=34e74a14001f1b0964fad38e93687f28e6c0d59e8fb439d8e301b3b413fd87d9 lines=21 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-2-20261226T031311Z-b144dee6.log>>
Global constraints: <<slot elided: name=global_constraints sha256=d08b04fd99b153d9e7fc6af837faa7907dbb22b70a920e73e90095a52bbe879e lines=14 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-2-20261226T031311Z-b144dee6.log>>
Start sha: <<slot elided: name=start_sha sha256=ce05ca19b28e7ed1c28695682373adf5dafa3a762cc20f1956649f5df1b7cbfd lines=1 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-2-20261226T031311Z-b144dee6.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=7ff5f4425c54828ac70bdbe5e603862f1263c48b0c4878c3250fc7cc7d507a22 lines=391 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-2-20261226T031311Z-b144dee6.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=3b45dd691516cafbaed1db611d3ac6ed63f50f77fa47df2bf0e6b2381dcaee7e lines=26 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-2-20261226T031311Z-b144dee6.log>>
 

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=8fad157621f1196c23098876ca093b47bba05826767a86a99a77205139b83c3f lines=2 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-2-20261226T031311Z-b144dee6.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=010f955b738b0c70ab79eb129825b15ac8017edbeef45757fc84c27a368230e8 lines=2 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-2-20261226T031311Z-b144dee6.log>>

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
