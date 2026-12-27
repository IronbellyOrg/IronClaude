17a01e76dc34c32977e069ed23a59ed13867ec28
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=361 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261226T222927Z-97ccc663.log sha256=97ccc66386f28b8032003c3e27fe30dd2084e004454c368698e5eff2018bda34 bytes=49949 lines=361 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=94f2424911bef121304606c8a332d1a60e774d3b6b91d25567aa0c563399aff4 lines=26 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261226T222927Z-97ccc663.log>>

Global constraints: <<slot elided: name=global_constraints sha256=c72f1e8ce148f4cba619f7bb9e2b87e0d8de77bd5bc856ff74bf4ba47131bd4d lines=14 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261226T222927Z-97ccc663.log>>

Start sha: <<slot elided: name=start_sha sha256=b08b8dec95b81cb378d5886310aec7e5e9fd6a8a2a110ab528b39dbe5468fdfb lines=1 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261226T222927Z-97ccc663.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=3e4d14fe076aab1eeaef47481ef43c03192b2e39d7e48f89ac8e2ad143ee8065 lines=290 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261226T222927Z-97ccc663.log>>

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
