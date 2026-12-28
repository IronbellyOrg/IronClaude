ed747c340cf1c4a85cda3b1e8be0f652bccf5d9d
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=31 truncated=no
raw: .dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-1-20261227T221028Z-72ca68b0.log sha256=72ca68b0e8bf6c0f13a54fd43d6522aaa7419bc3e1b88a0b843a077eab4a5fa2 bytes=3566 lines=31 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=1da740f07043970063ab325eb12fe3f9af825f47ffb57de6c0ca5b35902c88af lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-1-20261227T221028Z-72ca68b0.log>>
Global constraints: <<slot elided: name=global_constraints sha256=f7d1340f1dfa220cd4295ad276e4204cc78996b27b78d0cdb7e37047ab524beb lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-1-20261227T221028Z-72ca68b0.log>>
Start sha: <<slot elided: name=start_sha sha256=fc3322ba989095ab6693c2278993a02ce8bcaa39188c70d82c83536abb3278a4 lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-1-20261227T221028Z-72ca68b0.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=ff874d75271377e4f673ba8d04636a400b372f1e1989e215fdc4e95691fb6156 lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-1-20261227T221028Z-72ca68b0.log>>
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
