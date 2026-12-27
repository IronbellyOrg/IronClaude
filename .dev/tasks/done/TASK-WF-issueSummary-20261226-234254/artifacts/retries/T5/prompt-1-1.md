513a9177575291e09284c8c5eb336702598fb737
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=193 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-1-1-20261227T010041Z-9f50e2d6.log sha256=9f50e2d6e2288075583b1079cd3c2621da0cbd3722a3d2ea3c00e1e96e2abaaa bytes=38403 lines=193 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=08464e40ffe8042a18906f889bf24ea5d46bcdf9218e19e9f9ddf8c2d4a4250c lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-1-1-20261227T010041Z-9f50e2d6.log>>
Global constraints: <<slot elided: name=global_constraints sha256=94026bcf6a4b9c94c8cd6aeb9a983b5fa157e13060f851e865a953a25bc6dfd7 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-1-1-20261227T010041Z-9f50e2d6.log>>
Start sha: <<slot elided: name=start_sha sha256=9ffd8b67f7e123cfdc132a1e3fbe38acd640f293ff966fbb3613fe9fcdbc263a lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-1-1-20261227T010041Z-9f50e2d6.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=a5498c6500f04dc0e4402d299213ff7ea30e7a6990ef7ee33de5ae9fd8447734 lines=161 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-1-1-20261227T010041Z-9f50e2d6.log>>
 

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=c884429fe063a89ad8e1ce0a73013de3623153e95a99b317840dc866703005bb lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-1-1-20261227T010041Z-9f50e2d6.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-1-1-20261227T010041Z-9f50e2d6.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-1-1-20261227T010041Z-9f50e2d6.log>>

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
