00cb8ae77a6cb5f3deeb77135e33ae4a42746868
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=38 truncated=no
raw: .dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T023751Z-572df6ab.log sha256=572df6ab8c37216414668b5a9b54839109d7409668123842eb3ffb531bb8ebf2 bytes=7514 lines=38 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=3fc7601c9c6b4408b06a04b5ef2c68d06eec93ea4cce588bc3fbcde879bcf8c5 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T023751Z-572df6ab.log>>
Global constraints: <<slot elided: name=global_constraints sha256=cd536d8689179ab79cc94f6abcfeb3318e73ac5fe03e015e4d01caf480c65825 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T023751Z-572df6ab.log>>
Start sha: <<slot elided: name=start_sha sha256=bb981c8e22867d9d6d8e1a3d8decee5b813ce27054058987cf04a3b59853cd12 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T023751Z-572df6ab.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=3a0b43569a4bcc94f30feab2ce637713992bd701629d3c0051fcf8171cf43c56 lines=3 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T023751Z-572df6ab.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=a7994d3bb084ccb454f57aef4b10417fbfefb07e758ab35f35f360a2f60ed408 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T023751Z-572df6ab.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=71976a6b8fdf61ecf8a397c3df291ea8391adea9405572c6d5b02c08f07087a7 lines=5 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T023751Z-572df6ab.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=8fbf4863dc697f6172daa6597bdfd4326c893da65d39b921f89da96bff4fbf03 lines=2 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T023751Z-572df6ab.log>>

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
