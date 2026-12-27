7ea8a1b6a3f706b68b752208d76b3ef9a7d6a6ff
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=43 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T073044Z-c5612bda.log sha256=c5612bda42d3c5f31b0bf646c90949143002356e2187e8c4e7fcb7c2751ce0c0 bytes=6790 lines=43 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=f8ecfda6e4c25b88828252fbb8963fd88de849e5dbf30c08c6f46597c67cb543 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T073044Z-c5612bda.log>>
Global constraints: <<slot elided: name=global_constraints sha256=205d23e2a03d2b9bf3f6f131399d0f035eaa97f30d2492359182aba6e9388818 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T073044Z-c5612bda.log>>
Start sha: <<slot elided: name=start_sha sha256=df085e547c9b0d91fef3f138d85418c519c6fef114dec943405899edd3cdf37d lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T073044Z-c5612bda.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=c6518612a81caf9782a44af8df47c08fb464d1d69287d6ae3033d551a27e87d3 lines=4 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T073044Z-c5612bda.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=b457241078486b27bd6c2489d4ebad5c57a0546aef87f74cf5116f6870f15718 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T073044Z-c5612bda.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=c7aac11cef7358a2ec70d306e27f136c1e5d1fcbbe433d9996638a4c5272a1f7 lines=4 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T073044Z-c5612bda.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=329ecc0a3e8381b1e492ddbc23fcae341048fd2c942bdfc69f255c7b8a24beea lines=7 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-2-20261227T073044Z-c5612bda.log>>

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
