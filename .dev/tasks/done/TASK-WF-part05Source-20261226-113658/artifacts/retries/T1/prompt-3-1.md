b08226fb8750ebcb7cd5ad15f20531e9d8264920
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=598 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-3-1-20261226T122054Z-68b28db3.log sha256=68b28db3ba526231f5c9788c4b75e82f2bffaf193dd6359876f98a605015e74c bytes=47235 lines=598 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=26e0d459f3ebd30e231ee30df1b88277bc0646ce9466aa573505a9f79b936635 lines=23 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-3-1-20261226T122054Z-68b28db3.log>>
Global constraints: <<slot elided: name=global_constraints sha256=219e15b9b3775fbfb02115c366bf087204fb5e513a0ea61d373da99d65bdc209 lines=17 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-3-1-20261226T122054Z-68b28db3.log>>
Start sha: <<slot elided: name=start_sha sha256=882f483837f35be34a330c1fe6cd19eb2b2502af3e4278de75372391e485c334 lines=1 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-3-1-20261226T122054Z-68b28db3.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=a4708cbc6b53f343bf242fcaaec676b07321595adf0ac2d88a571f16184a5e9c lines=482 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-3-1-20261226T122054Z-68b28db3.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=521aad3ab593352ca6f074011dc8894e3f6949d24987c21a76ac3c6401a7c610 lines=39 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-3-1-20261226T122054Z-68b28db3.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=fec38ab9ba9e64a956896b1d614358d30c126ac5120e9616fcf5b2c48b00ebad lines=4 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-3-1-20261226T122054Z-68b28db3.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=d91c0185228b6092294b5aca9c87b97a973525cf48b3d96369dc4a32430cd51d lines=8 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-3-1-20261226T122054Z-68b28db3.log>>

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
