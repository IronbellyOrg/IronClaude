bf4546c1d5e48ff2226991f32bb3c41b45f9f078
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=43 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-2-20261227T202105Z-0aee3d2c.log sha256=0aee3d2c7b83d0191824624329a2cd6bf3e8519e7ac91eef1fb36059269183f2 bytes=7299 lines=43 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7a8401193b48b371b6eede59b3cb5588723cdbcda6c3e745f54292e711591986 lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-2-20261227T202105Z-0aee3d2c.log>>
Global constraints: <<slot elided: name=global_constraints sha256=03ddec6a58bbe90cb720663fc73e1b09df34a5211b193f349cc6353ad03bff25 lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-2-20261227T202105Z-0aee3d2c.log>>
Start sha: <<slot elided: name=start_sha sha256=27fd394cc926b41f285e23d2598ce342574eeb38ccf9e0351355105758a1731c lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-2-20261227T202105Z-0aee3d2c.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=a0b85d81e5e5324555d9dcee0711a201b5fa57fe3e28db940df9216c737d0f1c lines=4 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-2-20261227T202105Z-0aee3d2c.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=5783b8bc6bc0bb3c9d02e30a0b3d96ddf48777e0f389c398dd23fa4cfd56e0a9 lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-2-20261227T202105Z-0aee3d2c.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=7236b0971c9dd5d11e95832881ed3abd5dda2eb8d6dff0aa6553da4d03a11392 lines=3 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-2-20261227T202105Z-0aee3d2c.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=c3f66e6b936a6ea1f6b8c9ade28e1a28561f7b87ee4bc97aec53afdebbe22fd4 lines=8 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-2-20261227T202105Z-0aee3d2c.log>>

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
