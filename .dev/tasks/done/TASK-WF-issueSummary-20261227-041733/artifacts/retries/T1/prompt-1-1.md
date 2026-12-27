b5ab466b7968e89604411f9be6246b414d7d498c
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=60 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-041733/prompt-1-1-20261227T042407Z-6f283cf7.log sha256=6f283cf7d75b96bad75dba7d0364de77120ef53ce8b9589e5340d5726441e38b bytes=9226 lines=60 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=043f971902e05a0990872700d60109e3fd5b8b3970aec6656949c3885bf03713 lines=20 raw=.dev/evidence/TASK-WF-issueSummary-20261227-041733/prompt-1-1-20261227T042407Z-6f283cf7.log>>
Global constraints: <<slot elided: name=global_constraints sha256=ec550afe4d1ca3eb19ab4c50f2e55c1b2917007cfe9578cc1ad8f4b3a6169f79 lines=8 raw=.dev/evidence/TASK-WF-issueSummary-20261227-041733/prompt-1-1-20261227T042407Z-6f283cf7.log>>
Start sha: <<slot elided: name=start_sha sha256=3ee2b3fc09587c9ce28cb9c478a277fbe22ba2a11d0591ce4989e9f91c90b6ab lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-041733/prompt-1-1-20261227T042407Z-6f283cf7.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=aa53387a6a1c6f375af97e97907e4645a3959dfd9da866f08ec7477faf72817a lines=4 raw=.dev/evidence/TASK-WF-issueSummary-20261227-041733/prompt-1-1-20261227T042407Z-6f283cf7.log>>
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
