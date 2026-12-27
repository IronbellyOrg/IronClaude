f8797dbfa94c1298e3fdd759ee4ef6e427b02691
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=39 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T080253Z-3a6538fe.log sha256=3a6538fe7bf439317b57d8af1550b62961d733709888da5a119b1765b9be4c1b bytes=6321 lines=39 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=dff890ab620084d83585ea44c950eb2f55f401c6c42d1216145c72a845eb542f lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T080253Z-3a6538fe.log>>
Global constraints: <<slot elided: name=global_constraints sha256=205d23e2a03d2b9bf3f6f131399d0f035eaa97f30d2492359182aba6e9388818 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T080253Z-3a6538fe.log>>
Start sha: <<slot elided: name=start_sha sha256=0e409232bb5a73534616b19ac5ead93fdbc3c9a200a36903ddd92fade59c03ac lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T080253Z-3a6538fe.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=fdce574f4818b08aa7465da7c7154aa63da902dcb8e9cb6745ef6832de432253 lines=4 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T080253Z-3a6538fe.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=139717c79895aa41394fad31d07506e78117324ca13ecd7deb7dacdb950d103f lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T080253Z-3a6538fe.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=3396ef4cc8fe2d1a4544b616869449471e54734f2b721366038890075b2805d5 lines=3 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T080253Z-3a6538fe.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=38e3b2a18f57365b3cff85f1ded69efdbb709c6bfeda7a90e43b23c8565d6c54 lines=4 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T080253Z-3a6538fe.log>>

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
