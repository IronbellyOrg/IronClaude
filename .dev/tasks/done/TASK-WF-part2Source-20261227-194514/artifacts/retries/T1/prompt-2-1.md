19b1b9105f3eb8169253aaa36b90e47f468b30ff
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=308 truncated=no
raw: .dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202038Z-87488c4c.log sha256=87488c4cf9cc6622ac4c3f3bc9f79262a62d5356f03f900dec4fc5be97d1485d bytes=18123 lines=308 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=8689a3dde7c4dbefde0fbdaa5cfb6c9737bab9bb7a319d8c8c6e08dd9ede8106 lines=16 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202038Z-87488c4c.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a0e8f3748e87f96b197d90dad8b215688368e3aa6eb4dc46f78158a1e3121708 lines=24 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202038Z-87488c4c.log>>
Start sha: <<slot elided: name=start_sha sha256=2954ff0d125f579f23291960a42f3c1651f41698ad91f868a019e66ae9fad427 lines=1 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202038Z-87488c4c.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=1ba2a9b5cf4aa9e795629919b9bc88846af91a6f8d1f5b5f55d652e1bbc9ce9f lines=238 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202038Z-87488c4c.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=2e6b7f36eec51db93e64f7786bd830b1630c8af8f0f6e47f66b35e9d0c71ac4f lines=1 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202038Z-87488c4c.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=3c2ebd0b88aff867614286f08144de33b83b9e9df7e7afc789c55c5299e346e1 lines=2 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-2-1-20261227T202038Z-87488c4c.log>>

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
