965cb0f3dca0ddda8eac106cac3bd647adab6241
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=737 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T042015Z-c99f92c0.log sha256=c99f92c0d6d84bc3a99b6d6968653a3e798c4326bc0f3e4df87d129c069f6af6 bytes=58350 lines=737 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=a16c100bfe43e84639d59b0366dc149aaf8bb226a1fb4e619ce1970a088c247d lines=23 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T042015Z-c99f92c0.log>>

Global constraints: <<slot elided: name=global_constraints sha256=3d3cf48792490fa2ce8079b050f4bc6b0f810269cd0c8a7731dde07fcc9ca2cd lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T042015Z-c99f92c0.log>>

Start sha: <<slot elided: name=start_sha sha256=7d54595308d5d4da3ccf9a124cb5afa8960471a6d8cf3d0bc415798f1bb6313e lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T042015Z-c99f92c0.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=55d62c06aa935b706e1af7d8ea8d45ec7e5721ed31ca457d2dcacbfd8030298d lines=589 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T042015Z-c99f92c0.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=e13963019466112f6a11b989650a5a296a30c8cea24031d84c007921efd78068 lines=72 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T042015Z-c99f92c0.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=31b2a448907c95df439fdd14cca3785949a7a88bfe18788f2361eb13efba31a9 lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T042015Z-c99f92c0.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=eaf2c1248c9738e53b89058816c0a8fd5523f2b200a6241bba0f0749f18fcd4c lines=2 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T042015Z-c99f92c0.log>>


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
