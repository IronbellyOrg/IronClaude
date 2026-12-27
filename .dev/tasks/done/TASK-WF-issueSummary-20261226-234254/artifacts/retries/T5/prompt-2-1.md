513a9177575291e09284c8c5eb336702598fb737
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=29 of=252 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T011012Z-e4abfb91.log sha256=e4abfb918cbc4b78134ca073248e8e5b2871c4b87f605c764175e3093d7a97eb bytes=60245 lines=252 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=36c2b466067086568b9c1db12e0baa0ddebc746047ed17eeaff8f1610d2c9c5a lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T011012Z-e4abfb91.log>>
Global constraints: <<slot elided: name=global_constraints sha256=94026bcf6a4b9c94c8cd6aeb9a983b5fa157e13060f851e865a953a25bc6dfd7 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T011012Z-e4abfb91.log>>
Start sha: <<slot elided: name=start_sha sha256=9ffd8b67f7e123cfdc132a1e3fbe38acd640f293ff966fbb3613fe9fcdbc263a lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T011012Z-e4abfb91.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=3c1695049f33491b27318169a862ecc9bebb8533dde12db50b58af893aedf27b lines=161 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T011012Z-e4abfb91.log>>
 

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=6b924a23df1650df609f2c2251158bd40ac104ef2cddacefac3a37f71b5e7847 lines=44 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T011012Z-e4abfb91.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=1d21484409e67a930d313c109a5d03393454a520733c85fb88937648bfdd29e7 lines=6 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T011012Z-e4abfb91.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=faa9ba4861eb1fe85f4400acfa927e8fede8f6f6830923e0db08ef75129baed1 lines=9 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T011012Z-e4abfb91.log>>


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
