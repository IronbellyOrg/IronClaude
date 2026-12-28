973094fdf55cf4bd490f97f17663dc3eafb1b571
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=774 truncated=no
raw: .dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202040Z-c95d8ded.log sha256=c95d8ded2c635ae4875c6d61d0136dce58d6671e307890220f001f4baaf5868e bytes=43394 lines=774 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=63a8cc2bb75f99a41dfada2c73ffdb32d86b544c0d4963359985cd953d1ad9cc lines=9 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202040Z-c95d8ded.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a0e8f3748e87f96b197d90dad8b215688368e3aa6eb4dc46f78158a1e3121708 lines=24 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202040Z-c95d8ded.log>>
Start sha: <<slot elided: name=start_sha sha256=78182bf4fb16d32217ba07d6d417e4267483adbf0bde070c53b3c3438dc510cd lines=1 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202040Z-c95d8ded.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=fa84ebe41983261c9b12dc6c175e2521726424cbb90723fd67c7236e4fd76dcd lines=711 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202040Z-c95d8ded.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=74a14ed0742f9bdcfbb5f4347daa3f5041011a5594f0378941ebb143998f44f5 lines=1 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202040Z-c95d8ded.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=77ebb2d67b93f9bb9da1cb7d12b24588baddb7f2b16e4ce6140266ff9ac461b5 lines=2 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202040Z-c95d8ded.log>>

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
