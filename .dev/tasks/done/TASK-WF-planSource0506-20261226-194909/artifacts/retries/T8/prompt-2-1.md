5c6fe73d15a84ecf615585b4bd8f0335053207f0
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=3371 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T211338Z-72473fd4.log sha256=72473fd42190397c1a2ae45ff25a33c15626e4db1e19dec53af65378e4ac74d1 bytes=264947 lines=3371 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=2bd68d479a607858a3fef2d3dc126c384b62aafe259f535b5928a30a2527a8d6 lines=57 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T211338Z-72473fd4.log>>

Global constraints: <<slot elided: name=global_constraints sha256=e6dfd561626204d2f4e8796c437e7a26acc95a8f3200b03841d077cecc15e718 lines=35 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T211338Z-72473fd4.log>>

Start sha: <<slot elided: name=start_sha sha256=74e676a620b944031a43c2f0cab54f2be3cfc92218753722db49c4037daac7b0 lines=1 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T211338Z-72473fd4.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=3a7e677f0b1773d7e2e6d46a383891b259326d6c649b8b2ab234d2ed07945eab lines=1925 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T211338Z-72473fd4.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=a13d21257349ca19849f4ae0c9b4ce36fe6e78e76278f1e518cd8ddad39f4834 lines=1317 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T211338Z-72473fd4.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=0460108bda1a63e38fbdbdc4bbed69aa1ccba1a6a48d4bb290fc7c07229d7be7 lines=1 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T211338Z-72473fd4.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=ae8f27586d04e1e352493e6d76d3ae091b4af378a1684600c16d7e4f8320b8e6 lines=5 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T211338Z-72473fd4.log>>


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
