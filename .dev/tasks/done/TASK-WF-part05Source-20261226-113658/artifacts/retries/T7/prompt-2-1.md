e55d1d639756ddef3500aaf60c351ea099cf2c57
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=122 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133622Z-3120452b.log sha256=3120452b0135e74b1c2fcfb65f9e73252a5b46c0245e241a271c3f7845f106ed bytes=17007 lines=122 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=2f48c78cd0a68b8340dbf4ef3dcff2f8dd883a3e394d5c4072334f73843bc758 lines=16 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133622Z-3120452b.log>>
Global constraints: <<slot elided: name=global_constraints sha256=219e15b9b3775fbfb02115c366bf087204fb5e513a0ea61d373da99d65bdc209 lines=17 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133622Z-3120452b.log>>
Start sha: <<slot elided: name=start_sha sha256=38942c64cbba9742eb48259afe71f5265a53c72ca49089a6bcea6de63306b6f3 lines=1 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133622Z-3120452b.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=dab3f17bf387d854345a19776801fb9554e8836b502814fb51b93a0bc0476aca lines=43 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133622Z-3120452b.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=f596b545d51d3388f32fbd1b9ec5457b1da48d9bedd6cd37291d4253f720c569 lines=14 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133622Z-3120452b.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=db5bc76fc011a8c20d7289fa350bbde674219432abce21537ed598e2e14e60ac lines=2 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133622Z-3120452b.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=53ebdc2983e28dbd4c21900afda5185a1f008cfe599fbc7bb7c66a4444acce75 lines=5 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133622Z-3120452b.log>>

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
