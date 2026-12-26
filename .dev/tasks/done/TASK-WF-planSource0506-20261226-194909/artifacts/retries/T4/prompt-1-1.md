cd06332b19896d7b0aa52a390a21a2478d215358
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=864 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-1-1-20261226T202808Z-eedabe13.log sha256=eedabe1311373b2a471b0989f14e039762d22a580d27e348ebba0b65c5e89459 bytes=71983 lines=864 redactions=unknown
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=8bf6a93223cae4c3388e3a985bf43c62ee86bc23b19eb72535b27eda19a6d54c lines=32 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-1-1-20261226T202808Z-eedabe13.log>>

Global constraints: <<slot elided: name=global_constraints sha256=e6dfd561626204d2f4e8796c437e7a26acc95a8f3200b03841d077cecc15e718 lines=35 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-1-1-20261226T202808Z-eedabe13.log>>

Start sha: <<slot elided: name=start_sha sha256=a86117bd52e40f4b9a5d4e9da7c29f0170999a8eaee6dcf6d619919f2d34ebdd lines=1 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-1-1-20261226T202808Z-eedabe13.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=5d0175c86007ebb864477712d65142ec05a383e0f3a51e8df377853b1b9e96ab lines=766 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-1-1-20261226T202808Z-eedabe13.log>>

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
