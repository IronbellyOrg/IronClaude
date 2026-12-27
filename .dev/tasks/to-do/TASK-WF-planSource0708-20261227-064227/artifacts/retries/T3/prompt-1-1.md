63ff5c4afa3a28f7743fede9aae18290cf080198
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=65 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T064734Z-da6a5652.log sha256=da6a56520b003ac0cb3e9b8636b0b037fa11ad15d6de58862a6fed0075cc27db bytes=12988 lines=65 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=f5ab0d46e011c57947499848f5a42c8e64768758e5e207fee36bafb37f2881d3 lines=15 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T064734Z-da6a5652.log>>

Global constraints: <<slot elided: name=global_constraints sha256=44b37209fc94a0b7e1d9ce9aabfeffb5554c103f7a4d2b31b4ce27b989f794a8 lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T064734Z-da6a5652.log>>

Start sha: <<slot elided: name=start_sha sha256=850ac69750fcb0c95987b50be81ed62a8c2fe3e65c7c35a7e67bc70198b5dba5 lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T064734Z-da6a5652.log>>
Diff against the start snapshot: 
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
