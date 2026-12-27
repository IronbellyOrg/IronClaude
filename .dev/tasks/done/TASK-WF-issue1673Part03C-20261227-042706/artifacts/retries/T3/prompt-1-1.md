02fe7f5bf6c0fa0dd6302634e387e83f0a9b9576
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=166 truncated=no
raw: .dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T045409Z-8cd81dda.log sha256=8cd81dda21dbf9ba6866816a3b9d30d5a21030acd394017bd4f2e8a5a005a96e bytes=13275 lines=166 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=2487157a4c31c9aba5ac40f13e8c231c159a37f4bf3ce02138c2fc04fa07abd1 lines=13 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T045409Z-8cd81dda.log>>

Global constraints: <<slot elided: name=global_constraints sha256=22352d0db1f90715faf408c1305adf3febeac9731dbcc3f3021edb3349d2a019 lines=15 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T045409Z-8cd81dda.log>>
Start sha: <<slot elided: name=start_sha sha256=e9a9ca63b4033671c88c3b19bda75c07537343d9f0eeec404c9d62269e603986 lines=1 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T045409Z-8cd81dda.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=8e4831193882abaf4247fb76f848cecd9799afed51a6db322e8cba540d9a02b8 lines=109 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T045409Z-8cd81dda.log>>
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
