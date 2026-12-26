5c6fe73d15a84ecf615585b4bd8f0335053207f0
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=2081 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-3-1-20261226T214112Z-a2943b6f.log sha256=a2943b6ffba7ff17001db33723f763a0beb25c1c4fa3dfb4517b6ac4ff68c533 bytes=175927 lines=2081 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=2bd68d479a607858a3fef2d3dc126c384b62aafe259f535b5928a30a2527a8d6 lines=57 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-3-1-20261226T214112Z-a2943b6f.log>>

Global constraints: <<slot elided: name=global_constraints sha256=e6dfd561626204d2f4e8796c437e7a26acc95a8f3200b03841d077cecc15e718 lines=35 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-3-1-20261226T214112Z-a2943b6f.log>>

Start sha: <<slot elided: name=start_sha sha256=74e676a620b944031a43c2f0cab54f2be3cfc92218753722db49c4037daac7b0 lines=1 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-3-1-20261226T214112Z-a2943b6f.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=e87ad8cbe82d3172fda747a1cdd076c68f53a06c645ca2cafdfbf3df6e66faca lines=1952 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-3-1-20261226T214112Z-a2943b6f.log>>

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=6166a58d29d910daa4f335e724e36eeb3bd7e997799a5544a057d500e50ab69e lines=1 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-3-1-20261226T214112Z-a2943b6f.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=ae8f27586d04e1e352493e6d76d3ae091b4af378a1684600c16d7e4f8320b8e6 lines=5 raw=.dev/evidence/TASK-WF-planSource0506-20261226-194909/prompt-3-1-20261226T214112Z-a2943b6f.log>>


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
