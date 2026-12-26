fee0b4f3f155ab2823ac8fcf32e3583dae5374aa
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=991 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T183227Z-f1187771.log sha256=f118777107b50cae43da092ed78d2beecc942a8c09fe8bfa78b6bae7bc818379 bytes=65424 lines=991 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=d696de43f79cde33b89c5fee9695e31f292525a3392113d6066ddb9106edcae7 lines=27 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T183227Z-f1187771.log>>
Global constraints: <<slot elided: name=global_constraints sha256=0df3c6d796e70569676dc9f7a7c6a8a961ef7cacce333f9a7f16ae856594377c lines=10 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T183227Z-f1187771.log>>
Start sha: <<slot elided: name=start_sha sha256=73b13d12a46e8c6403a51f3f6325804bf1ad892c8a2380edb4d477dc15301dd0 lines=1 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T183227Z-f1187771.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=7fc7652500277d766c1a0270146c34b13860abf931808f425f8e216cd78e8c04 lines=513 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T183227Z-f1187771.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=6638e8a557ff67ff0e5ee4c51884a0c5222fb30b269f3d042e2936e74b4e2b0b lines=408 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T183227Z-f1187771.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=6aa99e2c87550813e2e57c487d57edf39fba34a7fee9ddc9a328ad286bb4b99e lines=4 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T183227Z-f1187771.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=c51dae3891d4c8be181638a3189eec4b8c8484e4e373a21633b299f8a0427a1e lines=4 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T183227Z-f1187771.log>>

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
