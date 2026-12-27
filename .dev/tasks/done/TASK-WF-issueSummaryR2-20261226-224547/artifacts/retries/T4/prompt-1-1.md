112dc614200f04e846b3272e064fc6589de3c438
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=31 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryR2-20261226-224547/prompt-1-1-20261226T232548Z-4ac96724.log sha256=4ac96724a9a5bea7323d47af0ff71d0220710372a2ae4c691f2513048d636bcd bytes=5698 lines=31 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7f71dcf6bf1e6002155429f7d701d9a8909a14d53312f6f745c8bfb5f7ed65b6 lines=1 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-224547/prompt-1-1-20261226T232548Z-4ac96724.log>>
Global constraints: <<slot elided: name=global_constraints sha256=3a27a7633091087f5db994a6854c52fb47edc4fd49a8f44ba83d69544b44f07e lines=1 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-224547/prompt-1-1-20261226T232548Z-4ac96724.log>>
Start sha: <<slot elided: name=start_sha sha256=ac5f0d52089b337fd5af697871758ff96ee5cc2aae3e66c994949083e1946f0b lines=1 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-224547/prompt-1-1-20261226T232548Z-4ac96724.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=7a8b92ff8a62b9eea884335aa4c6049c363368afccac9a71eb899e7d2f8b0d23 lines=1 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-224547/prompt-1-1-20261226T232548Z-4ac96724.log>>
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
