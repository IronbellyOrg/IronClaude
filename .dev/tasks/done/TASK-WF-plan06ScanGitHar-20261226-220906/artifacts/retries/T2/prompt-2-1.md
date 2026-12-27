ad6b65af77fa9d47132ebdd06e2c2541a7f9b3c4
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=1413 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-2-1-20261226T230130Z-119cbdcd.log sha256=119cbdcdcc498098451f5a2e52588c6db317b651a52acb0d08fa2ff3db409778 bytes=85167 lines=1413 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=d3e97e26981447147c3e05b197969f59df79c88f03fa1a50eef423f5b1bc3687 lines=61 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-2-1-20261226T230130Z-119cbdcd.log>>

Global constraints: <<slot elided: name=global_constraints sha256=c72f1e8ce148f4cba619f7bb9e2b87e0d8de77bd5bc856ff74bf4ba47131bd4d lines=14 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-2-1-20261226T230130Z-119cbdcd.log>>

Start sha: <<slot elided: name=start_sha sha256=8dfa66cb9237ca9d5f23d4adb1b3b0007a98c51e02deb2f9423196575e3b30c8 lines=1 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-2-1-20261226T230130Z-119cbdcd.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=9357114d8b6b9a5058d832a5e281434d9b8d89420bcea9c9e85d0200cb99132d lines=1167 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-2-1-20261226T230130Z-119cbdcd.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=d9a5eadad34c41eb760c11ba1198014691754cd8a203c5978de2e9ea6b182caa lines=128 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-2-1-20261226T230130Z-119cbdcd.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=3e9c6c44f3f88e5e9ef6126c4b365981f74dd1932a48226436e06e2e0d743ca8 lines=4 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-2-1-20261226T230130Z-119cbdcd.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=68fb9566dcdfbb3db8a5d62de0d34c1e3c3333183cecabb05ffd66a63ac3e599 lines=8 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-2-1-20261226T230130Z-119cbdcd.log>>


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
