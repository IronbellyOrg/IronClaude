2acad076d3798a0f4aafe6f7ecaaaf947ad97770
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=68 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173043Z-2ec05b0a.log sha256=2ec05b0a4f983ece7e8e25a70b50bc6def5439656b0082d1fbda0ca5a046b3ca bytes=6717 lines=68 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e4dc0d7e4b9a1d80fc1d0ef967613c608ce22baab89b8fd902ab3f2d11041429 lines=15 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173043Z-2ec05b0a.log>>
Global constraints: <<slot elided: name=global_constraints sha256=c0b32158dd626339cefe4b3495a3a84992e45df7ff73cd2a508698aba1070eb6 lines=8 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173043Z-2ec05b0a.log>>
Start sha: <<slot elided: name=start_sha sha256=2ea95bfa1ad0b669679889228994059b1b9d88708e0fb57a299ff4c1dda7cecf lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173043Z-2ec05b0a.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=4b2adabcbb0edbc769108d2cfc31af4c1cdc8e2bf8ce9512af793d1da81f5a10 lines=14 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173043Z-2ec05b0a.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=b4d494d4628aca059f9fe57d187061202591426103a1d12430d0fb3a4f654e86 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173043Z-2ec05b0a.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=928df557cbcab097b920438fbf6d5869ab459b1dd77bcb4ab0c95f87f55628d8 lines=3 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173043Z-2ec05b0a.log>>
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
