ffffed6945049d98fcfe6892e36f32ad288738fc
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=25 of=164 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-2-1-20261226T133825Z-ec48ce55.log sha256=ec48ce55acddb8b0d5e7f6a582695c8efd00cf405ccf668947f2c10aeb00fc15 bytes=28911 lines=164 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=dc27a32ff97ebdb3121405e7551185c7f3bb3c557ee4dc9223004ca04faa94b1 lines=23 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-2-1-20261226T133825Z-ec48ce55.log>>
Global constraints: <<slot elided: name=global_constraints sha256=99f189d5874909e625fc2c5d4cab12f36338213137c3a5612f82e6b46571aa48 lines=12 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-2-1-20261226T133825Z-ec48ce55.log>>
Start sha: <<slot elided: name=start_sha sha256=f91db2acbd2ea019b74f0ef5c160fe6ed7b67d44ba0e32f7ed54066877aed144 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-2-1-20261226T133825Z-ec48ce55.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=e88e4ebfc26ea9ba037dbe19651c5a314a9e5bd882d57614cc3402e58d1db3bf lines=80 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-2-1-20261226T133825Z-ec48ce55.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=70fd338e599e6e5f40f7e21bf16a84609f44751430e17a2ce4620876b9a2d4b7 lines=19 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-2-1-20261226T133825Z-ec48ce55.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=65f31895b695687cd33d9e57ee93a45c65e2c292db8560a00b1cdeaa70806b57 lines=2 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-2-1-20261226T133825Z-ec48ce55.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=2994746422a68cb1b51830246f2561f2f59aeaa436798b41f18383ffc24d0aaa lines=2 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-2-1-20261226T133825Z-ec48ce55.log>>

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
