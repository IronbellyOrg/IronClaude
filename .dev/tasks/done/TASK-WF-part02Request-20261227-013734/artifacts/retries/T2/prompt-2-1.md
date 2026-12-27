18324323f378a9f01b40fbf05d944ca6952d3068
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=40 truncated=no
raw: .dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T020623Z-4212dfc5.log sha256=4212dfc59d9e4f7cdbacdeca1536fa971944df4b02e6c00637439ce76a191943 bytes=5622 lines=40 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=102cfb571eb214af7ea03400162e51d96b6b34969d0917aff99eb400bc363ab6 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T020623Z-4212dfc5.log>>
Global constraints: <<slot elided: name=global_constraints sha256=cd536d8689179ab79cc94f6abcfeb3318e73ac5fe03e015e4d01caf480c65825 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T020623Z-4212dfc5.log>>
Start sha: <<slot elided: name=start_sha sha256=ac735fbade989914fcb8dc48656bbfc20968d4170f6d77044803443b88799eed lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T020623Z-4212dfc5.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=b17f3ed94250a3950aa8aae392acc43f0eadb82811432fbcdb5262f7c1705a8c lines=4 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T020623Z-4212dfc5.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=5cd8c384411e1024609c217d7dbb2328465cff42cc1678dbe2b82b4afb48efde lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T020623Z-4212dfc5.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=b4beeec3abf0d4b8fef5a027676bde1614d539c2c2e3aeb4eadbe17247241f24 lines=2 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T020623Z-4212dfc5.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=f8a5cbb11d0027fd7f840acd69f5b7dfc55b5c7355d4f94d7bdf54631984e7f7 lines=6 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-2-1-20261227T020623Z-4212dfc5.log>>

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
