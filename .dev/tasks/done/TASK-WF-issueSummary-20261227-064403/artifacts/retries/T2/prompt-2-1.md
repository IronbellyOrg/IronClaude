5bfef8560d0b0fddcb47e18e0f04b3bf7d62cd83
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=356 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-2-1-20261227T070537Z-169bb9a8.log sha256=169bb9a8ab552522d1d522e30b53bd13d0d55ad85ed48770a545c13aa372917b bytes=35198 lines=356 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=2a8bf6c54584238db167bda24cc88ec72355ed55f3b44fe9db2d341abaa51363 lines=40 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-2-1-20261227T070537Z-169bb9a8.log>>
Global constraints: <<slot elided: name=global_constraints sha256=4dd3cebcfbdae292ff8dbb0b62fc657b339d6f305378ba1ab9b3b0d38ff3539d lines=15 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-2-1-20261227T070537Z-169bb9a8.log>>
Start sha: <<slot elided: name=start_sha sha256=d94d43b36574d240893472d82d6d174ba6dcf79bc120da6e6634946bd461e08d lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-2-1-20261227T070537Z-169bb9a8.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=e56d51f6567e7e0c0d5f321a384d965e94943244de349dde31cce9b79842e1ee lines=241 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-2-1-20261227T070537Z-169bb9a8.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=baee92a28ec5bd1c9de8948d9172f8f4f34a52afea393f50dbbaaf3ec4c021df lines=31 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-2-1-20261227T070537Z-169bb9a8.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=e41b25ba69c275820178e6088dddc1b13eb49e228385c3fb320221539d244bee lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-2-1-20261227T070537Z-169bb9a8.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=6e3deb1e8973d06e6d360216e7243eb6f882aecf67c1529ea2307fda83036a90 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-2-1-20261227T070537Z-169bb9a8.log>>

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
