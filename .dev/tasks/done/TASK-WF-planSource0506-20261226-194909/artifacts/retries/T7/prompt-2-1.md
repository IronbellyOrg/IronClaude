54989309a2e23854deb6fa78ef11c057240bd751
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=1771 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T205322Z-3cc5aef7.log sha256=3cc5aef7d982a4b59ef843a165b4c4c9e8f65578a3c34c78fd7ed0f8500bbc1b bytes=134441 lines=1771 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=0833fe0e81b199636e558d65aa0959d03ae6c4cb728f9e6826b23ba1481ff8a1 lines=40 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T205322Z-3cc5aef7.log>>

Global constraints: <<slot elided: name=global_constraints sha256=e6dfd561626204d2f4e8796c437e7a26acc95a8f3200b03841d077cecc15e718 lines=35 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T205322Z-3cc5aef7.log>>

Start sha: <<slot elided: name=start_sha sha256=42abd688f070d1368c968569360bb5d27d6ee5362ee5462949c4860accd2c396 lines=1 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T205322Z-3cc5aef7.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=41fd79a24d4a1c530d296213595ebc8739842f560f1e342342165a22ff785d43 lines=1049 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T205322Z-3cc5aef7.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=4d0b7aced329d052c8652d69e9ba1019e7b349c43b48efdfc1124ffa622437d7 lines=612 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T205322Z-3cc5aef7.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=06c7ab84aecdfc695ff40febccf8291db9b69df3d65d576b67fea578c979c606 lines=1 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T205322Z-3cc5aef7.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=3af459fc326e017ade0bcb00ec3de8a07fbceea288758746e605f150a8d18790 lines=3 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T205322Z-3cc5aef7.log>>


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
