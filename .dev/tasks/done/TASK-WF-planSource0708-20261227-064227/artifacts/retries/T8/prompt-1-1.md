8d311b3c8c8924da8e7790d991d41b0ff46a3ce2
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=397 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T073812Z-c45e8cb2.log sha256=c45e8cb25d617819752fec231b7e914787734d7f0c4b42592d06c00602b2437d bytes=33200 lines=397 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=06d94e2aef0677321658fb77eb02251400846aeaef8b8bab15f58ee2fe780d49 lines=12 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T073812Z-c45e8cb2.log>>

Global constraints: <<slot elided: name=global_constraints sha256=44b37209fc94a0b7e1d9ce9aabfeffb5554c103f7a4d2b31b4ce27b989f794a8 lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T073812Z-c45e8cb2.log>>

Start sha: <<slot elided: name=start_sha sha256=8bbd0f9d1f0b4606e05aa43cb8ce07204a247ad7b6033b92675dfd91a2823763 lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T073812Z-c45e8cb2.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=13be083dfb1d310931ad7b441291d16465b38c8c803a26eb5cc69791099bb032 lines=335 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T073812Z-c45e8cb2.log>>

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
