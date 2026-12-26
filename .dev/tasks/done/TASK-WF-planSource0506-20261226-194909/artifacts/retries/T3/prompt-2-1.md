4a09042ff00733b1c0b0bcec7973939263385fbe
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=763 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T202059Z-250b82e4.log sha256=250b82e4bfb4842c4d2a5d79db962d78ebff73827fda0e7638baba83e133a5dc bytes=71127 lines=763 redactions=unknown
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=4d14239e147b8ce0d7f36781ac71d69a094b6b370b08b2743683f3786ca05dcf lines=46 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T202059Z-250b82e4.log>>

Global constraints: <<slot elided: name=global_constraints sha256=e6dfd561626204d2f4e8796c437e7a26acc95a8f3200b03841d077cecc15e718 lines=35 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T202059Z-250b82e4.log>>

Start sha: <<slot elided: name=start_sha sha256=3b81b639bb1ef54652ad37aca504e63f9066686c17c5030db4834a7dddfba3ae lines=1 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T202059Z-250b82e4.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=43d3ab33ad8bb5d418637a559fa0334851241058f73d0c550ab65ded7573b2c3 lines=377 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T202059Z-250b82e4.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=f2e3822dd744d8ff4c39c5bd5bdc273c55e276173f1365b7fa9449e3968cf76c lines=270 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T202059Z-250b82e4.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=e1cfcffa3f97cc4357af33c1ee270c9e2f39f29503343ee62950d77036c2f277 lines=1 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T202059Z-250b82e4.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=ad72e487fde89313916f913093ab758908ef2852908a511cbdf3cb74adaca9cc lines=3 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-2-1-20261226T202059Z-250b82e4.log>>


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
