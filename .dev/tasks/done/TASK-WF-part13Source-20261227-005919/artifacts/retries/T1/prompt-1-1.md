746263e679c794a5993ca66b8fb7a6ad0cdacafc
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=624 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/prompt-1-1-20261227T011022Z-5828d947.log sha256=5828d9471854116ee9655e3467c7629edd58419e94904451be64c5b14555905d bytes=59926 lines=624 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=51020823fce1dbc01d4aaac8d644b4fba644e207ab9e2fc26ffbcbd47b16140f lines=33 raw=.dev/evidence/TASK-WF-part13Source-20261227-005919/prompt-1-1-20261227T011022Z-5828d947.log>>
Global constraints: <<slot elided: name=global_constraints sha256=fc7f63fb286253aa69bb62e11a57c1aefaadf30ece4214f6501a418aaaf6e115 lines=16 raw=.dev/evidence/TASK-WF-part13Source-20261227-005919/prompt-1-1-20261227T011022Z-5828d947.log>>
Start sha: <<slot elided: name=start_sha sha256=af51f6494599db153ece7ba59f1178464a3d5ca3475fa3ae8a1242ad15743dad lines=1 raw=.dev/evidence/TASK-WF-part13Source-20261227-005919/prompt-1-1-20261227T011022Z-5828d947.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=9f7d2e70fcd03f23dc1bbab09a44f07d282660edc23deb817ef23457ecb69d40 lines=547 raw=.dev/evidence/TASK-WF-part13Source-20261227-005919/prompt-1-1-20261227T011022Z-5828d947.log>>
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
