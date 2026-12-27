00cb8ae77a6cb5f3deeb77135e33ae4a42746868
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=37 truncated=no
raw: .dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T022549Z-f41c4894.log sha256=f41c48941177d4aa0a96a473c5ed2c82ab1e99d74b30a874e3d2cde346af9aae bytes=6678 lines=37 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=3fc7601c9c6b4408b06a04b5ef2c68d06eec93ea4cce588bc3fbcde879bcf8c5 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T022549Z-f41c4894.log>>
Global constraints: <<slot elided: name=global_constraints sha256=cd536d8689179ab79cc94f6abcfeb3318e73ac5fe03e015e4d01caf480c65825 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T022549Z-f41c4894.log>>
Start sha: <<slot elided: name=start_sha sha256=bb981c8e22867d9d6d8e1a3d8decee5b813ce27054058987cf04a3b59853cd12 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T022549Z-f41c4894.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=b6ba31f7fffdd4b0e25b5445d2a563c99b23d5ff5314ac00ef12b44fd435ed95 lines=3 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T022549Z-f41c4894.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=64c4707af2351544b620a6886526e0488eb33a7667fbb3278aac3e8986a36f73 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T022549Z-f41c4894.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=7706464d2b881439d43b47952f7cc702ed48e468a2c90faf25926e267076033c lines=4 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T022549Z-f41c4894.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=8fbf4863dc697f6172daa6597bdfd4326c893da65d39b921f89da96bff4fbf03 lines=2 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T022549Z-f41c4894.log>>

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
