26524d89b302d979df18fb2a6139e4837abbe761
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=169 truncated=no
raw: .dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-1-1-20261226T230141Z-c8825af3.log sha256=c8825af3539ca28b224b903c13537aaea9e4e8955e6ac8bcab46d912f0e06cbd bytes=17463 lines=169 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=518701c3cfd4d95f5b19b503ff8705ab07265c39aeb9f18fb74daaeb21c60ad0 lines=1 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-1-1-20261226T230141Z-c8825af3.log>>
Global constraints: <<slot elided: name=global_constraints sha256=faefea41d5bb6a09e085e901b640cb118aa71097c58bd1f8c57fc22541083e5c lines=1 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-1-1-20261226T230141Z-c8825af3.log>>
Start sha: <<slot elided: name=start_sha sha256=1e01afdb577909edcfb1e8f6d40cc45ca57f5cd080868509072731c03f9f1fd3 lines=1 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-1-1-20261226T230141Z-c8825af3.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=0f9671265aa92bdcf5d728ee2e963731ee1b38fa7e6cc9bca197f03e79d6d95d lines=139 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-1-1-20261226T230141Z-c8825af3.log>>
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
