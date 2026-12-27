973094fdf55cf4bd490f97f17663dc3eafb1b571
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=1087 truncated=no
raw: .dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-3-1-20261227T202040Z-4baf42cd.log sha256=4baf42cd8264d4a580f2b5f55717c6bc468ea065bfaa5dd0216783fb91d80bee bytes=59732 lines=1087 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=63a8cc2bb75f99a41dfada2c73ffdb32d86b544c0d4963359985cd953d1ad9cc lines=9 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-3-1-20261227T202040Z-4baf42cd.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a0e8f3748e87f96b197d90dad8b215688368e3aa6eb4dc46f78158a1e3121708 lines=24 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-3-1-20261227T202040Z-4baf42cd.log>>
Start sha: <<slot elided: name=start_sha sha256=78182bf4fb16d32217ba07d6d417e4267483adbf0bde070c53b3c3438dc510cd lines=1 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-3-1-20261227T202040Z-4baf42cd.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=0b18daaf8a0610f09fb20345542054915f43aa98f903d007ec46b30dc72d885b lines=1023 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-3-1-20261227T202040Z-4baf42cd.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=17ea189c9b6ad7c05a324c9751c3239038e37766da5157ed98ecc18432f8ad43 lines=1 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-3-1-20261227T202040Z-4baf42cd.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=3a6f47146036d60e2d9891f875fa60518368619b0e41839ad481a4eb0d870a3a lines=3 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-3-1-20261227T202040Z-4baf42cd.log>>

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
