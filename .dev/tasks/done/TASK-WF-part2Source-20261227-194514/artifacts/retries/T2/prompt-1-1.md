341d3782aae90925ece59b259534113ebf32a48a
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=282 truncated=no
raw: .dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-1-1-20261227T202038Z-ce43b23e.log sha256=ce43b23e2dba9a469318bbaed4b5dcb56f04735dc5b0233bdb7c954d162c7c35 bytes=16868 lines=282 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=4b29f7a941a60c57d745688cc45587936c68f4528fe988e9a3bded7109153f33 lines=11 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-1-1-20261227T202038Z-ce43b23e.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a0e8f3748e87f96b197d90dad8b215688368e3aa6eb4dc46f78158a1e3121708 lines=24 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-1-1-20261227T202038Z-ce43b23e.log>>
Start sha: <<slot elided: name=start_sha sha256=36907a532f3eeabd9aa3395e0099aec4ff31c155dc4cfbd8ced269c27b63c2d4 lines=1 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-1-1-20261227T202038Z-ce43b23e.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=9c31da08a3accb27d7946f31f49a9cb673a4d224105957a48af14a128f460ccf lines=219 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-1-1-20261227T202038Z-ce43b23e.log>>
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
