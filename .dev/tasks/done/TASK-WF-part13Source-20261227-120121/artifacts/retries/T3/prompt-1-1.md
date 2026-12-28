c01e799b6ab6661ac8c6790985b6bfe53691f2db
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=32 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-120121/prompt-1-1-20261227T134105Z-f19b7ee9.log sha256=f19b7ee9e150d33fbfd447a9c6419d56b60fc66dcdb1e41ae41c01a158a1e335 bytes=4996 lines=32 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=3b5197fd675b2296d0cb6c102443583656534ead559b7334c417d653a9cf7fb4 lines=1 raw=.dev/evidence/TASK-WF-part13Source-20261227-120121/prompt-1-1-20261227T134105Z-f19b7ee9.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4f9e8fbe3e703ab30f7de52400d523d7273961a1c76d359f071b68f2a78150f lines=1 raw=.dev/evidence/TASK-WF-part13Source-20261227-120121/prompt-1-1-20261227T134105Z-f19b7ee9.log>>
Start sha: <<slot elided: name=start_sha sha256=646a80adaaef87b11fa51d84cbe4c05e18c5f30b794a1b909766e020327614a9 lines=1 raw=.dev/evidence/TASK-WF-part13Source-20261227-120121/prompt-1-1-20261227T134105Z-f19b7ee9.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=30dd53551ab985d24129789a88f3b904128bf69c706dd7ce6ccd06db6422c784 lines=2 raw=.dev/evidence/TASK-WF-part13Source-20261227-120121/prompt-1-1-20261227T134105Z-f19b7ee9.log>>
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
