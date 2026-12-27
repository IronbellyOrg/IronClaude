2d9ba964b4ccc3761577d1430d6363504ccb16f4
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=512 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T025504Z-372d8b33.log sha256=372d8b33301644bce9529eb6492c06b9f709ccf12668fe46a72990448d02bad1 bytes=33139 lines=512 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=86fc8eaaac13c242195345a3054f8e4f95aaeb62bb2d49dc6c6c5c20c3157122 lines=28 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T025504Z-372d8b33.log>>
Global constraints: <<slot elided: name=global_constraints sha256=bbf5dec5f01b01eb19d4bdb3ca1b4231e7b648ce85ba88a74bc5546f3f4be1a6 lines=20 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T025504Z-372d8b33.log>>
Start sha: <<slot elided: name=start_sha sha256=c7a9bd7a4df4986a556e1304e4ce2e02dcd50938541aa2dc3b915a0623a76d3a lines=1 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T025504Z-372d8b33.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=b3346ff67609edeee558087d9d87524a2acf6bf90e2f0c984dbd07c752e012f6 lines=435 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T025504Z-372d8b33.log>>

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
