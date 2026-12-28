09e50d65707f5c369e420f886ea8bb37c91ee397
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=48 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/prompt-2-2-20261227T223544Z-f8eff1af.log sha256=f8eff1afcd18dc14d871422561ee5992c5b2b10f0335d4bb85e63816dff871de bytes=8130 lines=48 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e979712d7aac53fe04c5e5021113f599720e62676a8de2b74918e8fa832b7582 lines=1 raw=.dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/prompt-2-2-20261227T223544Z-f8eff1af.log>>
Global constraints: <<slot elided: name=global_constraints sha256=e7e1e6fe12f6af312d73e5776ad152c51707a28656aafea4f821950b291d9b6b lines=1 raw=.dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/prompt-2-2-20261227T223544Z-f8eff1af.log>>
Start sha: <<slot elided: name=start_sha sha256=b406f59da9a6d2da0f7faaf193e390c97396c724a5dc4cd9b865e17fbc744d54 lines=1 raw=.dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/prompt-2-2-20261227T223544Z-f8eff1af.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=8107a1facde5ee7646b64c3229bb3e60994bd67a17be9ad22ce399922c56b899 lines=5 raw=.dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/prompt-2-2-20261227T223544Z-f8eff1af.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=0b328c76c1d0eff1caf2c597a6d05ac56c54494590994db9068091bbf4410652 lines=1 raw=.dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/prompt-2-2-20261227T223544Z-f8eff1af.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=38ffcef9c689982e4daf973fef8902dc91fa107a7b7bf5d38ac6560d336c0807 lines=4 raw=.dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/prompt-2-2-20261227T223544Z-f8eff1af.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=1c82cb8b6506d124df0c56614881af19b3ebb8a4aff331cde7332990aa592160 lines=11 raw=.dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/prompt-2-2-20261227T223544Z-f8eff1af.log>>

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
