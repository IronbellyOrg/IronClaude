8d311b3c8c8924da8e7790d991d41b0ff46a3ce2
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=31 of=722 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T075450Z-c550aeca.log sha256=c550aeca4e44c5fb5f7a3989d1eb519caf416d58be44fbc00512f4332b37da24 bytes=63005 lines=722 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=06d94e2aef0677321658fb77eb02251400846aeaef8b8bab15f58ee2fe780d49 lines=12 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T075450Z-c550aeca.log>>

Global constraints: <<slot elided: name=global_constraints sha256=44b37209fc94a0b7e1d9ce9aabfeffb5554c103f7a4d2b31b4ce27b989f794a8 lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T075450Z-c550aeca.log>>

Start sha: <<slot elided: name=start_sha sha256=8bbd0f9d1f0b4606e05aa43cb8ce07204a247ad7b6033b92675dfd91a2823763 lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T075450Z-c550aeca.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=f7959eba5df58d5d231fd00bebf7dc019ff23de7e10f3149b984994f41aacc80 lines=453 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T075450Z-c550aeca.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=80fe180208933e8b9f00cf225f5200b17ae763f7e92fa2c987ac62cbae8f02c5 lines=193 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T075450Z-c550aeca.log>>
 

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=aead382806f663314a17b51840b4e62456573311e109d67ae293f2e2787ba45d lines=5 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T075450Z-c550aeca.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=4ade5915f4a4cfd76841f9373ebb599a9c18d6025120463a15b7f898addba6c2 lines=8 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-1-20261227T075450Z-c550aeca.log>>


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
