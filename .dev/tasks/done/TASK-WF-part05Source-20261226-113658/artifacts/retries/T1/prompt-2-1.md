b08226fb8750ebcb7cd5ad15f20531e9d8264920
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=962 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T120632Z-623200d6.log sha256=623200d6b345e1275dfe4f891eeb5114c7241fa9fda1f672b876e5997d3c9c8d bytes=57323 lines=962 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=26e0d459f3ebd30e231ee30df1b88277bc0646ce9466aa573505a9f79b936635 lines=23 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T120632Z-623200d6.log>>
Global constraints: <<slot elided: name=global_constraints sha256=219e15b9b3775fbfb02115c366bf087204fb5e513a0ea61d373da99d65bdc209 lines=17 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T120632Z-623200d6.log>>
Start sha: <<slot elided: name=start_sha sha256=882f483837f35be34a330c1fe6cd19eb2b2502af3e4278de75372391e485c334 lines=1 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T120632Z-623200d6.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=02bf29a72e0bcbca204c31cef63235c09ec3f74f608b7c0bca23bd93778ecc20 lines=465 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T120632Z-623200d6.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=d23f99a01bac5474e59aecef86cae125da8fc7f24cf7a18dd59469b5ee834112 lines=424 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T120632Z-623200d6.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=2c81e1ea38ab31b8d3f4ab66a4600d56645c6b5296d644bfac0aa51f8b5b8f19 lines=3 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T120632Z-623200d6.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=11c301b3e103137a628df9716e9080709b3e0f3f4d4e92305bafd561c7d13800 lines=5 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T120632Z-623200d6.log>>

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
