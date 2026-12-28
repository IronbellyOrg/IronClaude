1644d22c26b8abe04b57b76f112c634ec3904638
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T151800Z-5e6eaf50.log sha256=5e6eaf5017e3d3a07e79fbc363a8ef41dccdda2f112e9c84705f9d43d397cacc bytes=5345 lines=36 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=2a77fd3754c010e3b36bea781df616db268893728d4f3df594f7c8792a56462f lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T151800Z-5e6eaf50.log>>
Global constraints: <<slot elided: name=global_constraints sha256=03ddec6a58bbe90cb720663fc73e1b09df34a5211b193f349cc6353ad03bff25 lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T151800Z-5e6eaf50.log>>
Start sha: <<slot elided: name=start_sha sha256=dc37f31b008083c58da28740fba50d11dcc2905c55719100c6c8d193709f2df8 lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T151800Z-5e6eaf50.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=25c8f6667c5541060aa074b4008ced5aaaf5c6c860ab0334e391c49b7c372323 lines=3 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T151800Z-5e6eaf50.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=5e0e522b85a9a32a105f92c1c767f628b1a5ba791e547dc507f54398ce37a4b7 lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T151800Z-5e6eaf50.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=2f719686ff3985ab922b26ceb1011cc676076ab555204a8f0eb2f9c16bda4b44 lines=3 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T151800Z-5e6eaf50.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=0407ca63537e7218acc85eb1b8d076fec2cd8b13b66ceaa24e853f2e3c5961f9 lines=2 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T151800Z-5e6eaf50.log>>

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
