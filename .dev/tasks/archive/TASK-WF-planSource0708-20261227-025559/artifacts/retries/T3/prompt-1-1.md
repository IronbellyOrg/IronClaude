f6497471b510f1912f9581fb7c938a89de98dcb7
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=215 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-1-1-20261227T042417Z-4f6dd494.log sha256=4f6dd494166fb7194376c5b097e9361e6cd94d34de811ab5f895ded48309f9f4 bytes=24411 lines=215 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=f5ab0d46e011c57947499848f5a42c8e64768758e5e207fee36bafb37f2881d3 lines=15 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-1-1-20261227T042417Z-4f6dd494.log>>

Global constraints: <<slot elided: name=global_constraints sha256=3d3cf48792490fa2ce8079b050f4bc6b0f810269cd0c8a7731dde07fcc9ca2cd lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-1-1-20261227T042417Z-4f6dd494.log>>

Start sha: <<slot elided: name=start_sha sha256=6d1546dc34a1d229928150d90a66d465cb926bc6d510eacf4abab6afacd3af0d lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-1-1-20261227T042417Z-4f6dd494.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=958b688a162f9176fad0f202986f55209848d1bc80d38fa6873446e412ec7dca lines=150 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-1-1-20261227T042417Z-4f6dd494.log>>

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
