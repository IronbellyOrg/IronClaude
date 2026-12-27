7d373f410dd73ab74e26fdb8180117f744183cca
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-2-1-20261227T171754Z-a28e1ec4.log sha256=a28e1ec400f732bf6db4206f25cbfe2443023f7ea2362f78a9ff541ae3ddf1ef bytes=5125 lines=36 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=4b4cc22d917d47b0ca9abe39d0ab007fec5653744e6245e92a49dea3d38ffe9d lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-2-1-20261227T171754Z-a28e1ec4.log>>
Global constraints: <<slot elided: name=global_constraints sha256=1251d85256d577f9737ce1628f57fdf0d738c35fb85528a722f268ecbf619341 lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-2-1-20261227T171754Z-a28e1ec4.log>>
Start sha: <<slot elided: name=start_sha sha256=805be73f392be72bbbec143ab72ceeb848474f1e88696af86535569e5267a32d lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-2-1-20261227T171754Z-a28e1ec4.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=377d18d0ea429dae5895420c8016cfbd513efad29c7d3bd6ca9ed1adf0a06cac lines=4 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-2-1-20261227T171754Z-a28e1ec4.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=88832fa825824105a8e14c395b6a1f7f5529dbcb07e023adcf9a6e94a3c51a27 lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-2-1-20261227T171754Z-a28e1ec4.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=77c5458c03f53edf17fe0990df2b4b446f4fb0212535b17d9113c76daea450ff lines=2 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-2-1-20261227T171754Z-a28e1ec4.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=5b4a72ad06073d3381107ebbd45193759c430ff6aec6801a49bc0addf5c986a6 lines=2 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-2-1-20261227T171754Z-a28e1ec4.log>>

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
