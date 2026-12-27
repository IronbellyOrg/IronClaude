a4953a948db31cd28b5d04982f83eb11e5483f94
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=55 truncated=no
raw: .dev/evidence/TASK-WF-proofBase-20261227-045543/prompt-1-1-20261227T080637Z-ff303dc7.log sha256=ff303dc77442b27a1c650525800d7b2b50d072fb3ecfde0a462e7bf6157909d7 bytes=7139 lines=55 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=a6de6f15f2362426281fab7308aa2feaf0bf20a7b0987cd6e125903d19ef6933 lines=20 raw=.dev/evidence/TASK-WF-proofBase-20261227-045543/prompt-1-1-20261227T080637Z-ff303dc7.log>>
Global constraints: <<slot elided: name=global_constraints sha256=ec05e2d33e33464a558929e5595144128a9cc829df2539b11519d49f4393e420 lines=6 raw=.dev/evidence/TASK-WF-proofBase-20261227-045543/prompt-1-1-20261227T080637Z-ff303dc7.log>>
Start sha: <<slot elided: name=start_sha sha256=fbc583c7e3416ed37151983d06ea828aaac5d55bbb835ac59f5852ce6b1cb207 lines=1 raw=.dev/evidence/TASK-WF-proofBase-20261227-045543/prompt-1-1-20261227T080637Z-ff303dc7.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=8aae120b9e0a867b9cf7fa15ab9d70b960442e4ae3971db1fbebfb6f8e581953 lines=1 raw=.dev/evidence/TASK-WF-proofBase-20261227-045543/prompt-1-1-20261227T080637Z-ff303dc7.log>>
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
