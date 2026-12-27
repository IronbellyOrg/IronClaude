19b1b9105f3eb8169253aaa36b90e47f468b30ff
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=256 truncated=no
raw: .dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-1-1-20261227T202037Z-69391f46.log sha256=69391f468325c4ccf55350b88030f27740f115b06f126fdd4c2a4588f2873565 bytes=15315 lines=256 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=8689a3dde7c4dbefde0fbdaa5cfb6c9737bab9bb7a319d8c8c6e08dd9ede8106 lines=16 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-1-1-20261227T202037Z-69391f46.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a0e8f3748e87f96b197d90dad8b215688368e3aa6eb4dc46f78158a1e3121708 lines=24 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-1-1-20261227T202037Z-69391f46.log>>
Start sha: <<slot elided: name=start_sha sha256=2954ff0d125f579f23291960a42f3c1651f41698ad91f868a019e66ae9fad427 lines=1 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-1-1-20261227T202037Z-69391f46.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=cb9df5f0a91d0c89448e524076ad4fdda0b36175954eec29397849e06eba74e2 lines=188 raw=.dev/evidence/TASK-WF-part2Source-20261227-194514/prompt-1-1-20261227T202037Z-69391f46.log>>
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
