d56ec46f6191ae07b1eeb76860470252e42415c1
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=529 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T030904Z-2733e2da.log sha256=2733e2da89abb3d5a62c005a6b1d3a83044a051c817c8246cc697cea6cf6b6ae bytes=32703 lines=529 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=aa9db2c318074f3e9324bbbb839ea84c7820f38023692ece37fa9b9d5173c881 lines=27 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T030904Z-2733e2da.log>>
Global constraints: <<slot elided: name=global_constraints sha256=bbf5dec5f01b01eb19d4bdb3ca1b4231e7b648ce85ba88a74bc5546f3f4be1a6 lines=20 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T030904Z-2733e2da.log>>
Start sha: <<slot elided: name=start_sha sha256=e25e81446e56a4c6f242ebbba21e29e32fc5a36606a67b2c1fceb2b3d41f529d lines=1 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T030904Z-2733e2da.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=4feb3ff97fe528df2fcf265b12f606f98f7066c4782db43759331b6a088549e4 lines=432 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T030904Z-2733e2da.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=75750411f3ae70446cf34a9dc3a0d62649ee54c76ad81bb3617b8c86b336ed3e lines=16 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T030904Z-2733e2da.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=fc1859a4c73fe82b3de963e35371982f98fec626b2fda4796778df478e56d56c lines=2 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T030904Z-2733e2da.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=2ddc11d4203d94bff22f9584531db2ab931c6e60a96c9a10c032271485cfba09 lines=5 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T030904Z-2733e2da.log>>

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
