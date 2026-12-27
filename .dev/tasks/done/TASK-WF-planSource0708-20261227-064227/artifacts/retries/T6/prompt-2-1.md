e8e09d4c22d432dd4ca5ebe8459f0189f1de04e5
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=510 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T070610Z-8513c75d.log sha256=8513c75d5309b0ebff5c2b38d1bd1e35aa9432eb72c8ecdbb26321da4a696a70 bytes=62217 lines=510 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=85be82b577fe7d06ef8a73701d0b45433bbb64d680916f0dbee7bb266b15eb47 lines=25 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T070610Z-8513c75d.log>>

Global constraints: <<slot elided: name=global_constraints sha256=44b37209fc94a0b7e1d9ce9aabfeffb5554c103f7a4d2b31b4ce27b989f794a8 lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T070610Z-8513c75d.log>>

Start sha: <<slot elided: name=start_sha sha256=e8c6dd6e866551600d57c65cd3e8d9bde2aefadc3c387bb2d7b45411fd99ce9b lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T070610Z-8513c75d.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=ff7191d30e8199742bdb49683ab60a61fd375a2e74ef04513ce5a297fdc7cb2c lines=266 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T070610Z-8513c75d.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=6ba37d721ebc76c018d4051a6a79d3442c999000d526836fe69f874ed038d56c lines=148 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T070610Z-8513c75d.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=686b5c6ee47fb77a98e4bd87ef06911b4924a64e06b31b19452b063ebb707a8a lines=10 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T070610Z-8513c75d.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=0584fec82e0df20a7e04cd77b43a1edfcb2a55e7470a6d67994deb1fe8b0d0a2 lines=11 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T070610Z-8513c75d.log>>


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
