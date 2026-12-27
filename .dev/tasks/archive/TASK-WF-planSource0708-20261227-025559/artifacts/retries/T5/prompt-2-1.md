1d399481ff44f4da7aabfb817c1a7d2be800b71f
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=1015 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T063734Z-1e217183.log sha256=1e2171830319c81e13404a59dbd8943d4c4bf4162962ae39a4daba843b7af6c1 bytes=75584 lines=1015 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=d4dbb9fa30964a36b11978dc88be8277173e1320b5b7c7a1a85bccc8b5e7c3e1 lines=31 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T063734Z-1e217183.log>>

Global constraints: <<slot elided: name=global_constraints sha256=3d3cf48792490fa2ce8079b050f4bc6b0f810269cd0c8a7731dde07fcc9ca2cd lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T063734Z-1e217183.log>>

Start sha: <<slot elided: name=start_sha sha256=a8c0bf18a619f8bcfd458a2ca1aa807d367e681a5c704209670f651cedd1b3f8 lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T063734Z-1e217183.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=d26004f9b37d8ab8a3a1375bbf1aab1399e87b41761d5d34716553542964a745 lines=838 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T063734Z-1e217183.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=a888f51944990e09f0711248596aad8524f529c5f5bd2b388c00f14574cb03d2 lines=64 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T063734Z-1e217183.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=58e440da09c8b3d8caf062ecbc63f00491a95ab909cef33321b947a7e4500ccb lines=2 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T063734Z-1e217183.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=22ccddb10f03b459378474a01ccc0cf526b5f7eed25c0d05a53305c609690759 lines=30 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T063734Z-1e217183.log>>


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
