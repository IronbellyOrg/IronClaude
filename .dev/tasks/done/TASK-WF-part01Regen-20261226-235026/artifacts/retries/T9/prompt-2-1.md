5a72a87726c8ff2f2fd5affdfaa9088a8fa7c11b
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=314 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T062752Z-05a8ab1d.log sha256=05a8ab1da6430bf0d962c77d175902363155296908f061c682966cdcf036f230 bytes=28829 lines=314 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=a2743f7a6d51a62b268e08bb7e549a823883dede2d6cb5625ab2f131610c8aaa lines=23 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T062752Z-05a8ab1d.log>>

Global constraints: <<slot elided: name=global_constraints sha256=b6e534c313f5e71890341a63e8388e205418d3e10a9a85953bb914340a10ae00 lines=21 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T062752Z-05a8ab1d.log>>

Start sha: <<slot elided: name=start_sha sha256=d2478429bb52fead94ef9f800404e8314d53490effbbfa01f1b353b94b8df4c2 lines=1 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T062752Z-05a8ab1d.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=48d9a7265c5a0950d5b043777465e646e1e700fbba10ea4a17dcfd0fe0846d42 lines=219 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T062752Z-05a8ab1d.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=61475874f1d6a8bb6bfee57108da6fd730a2f00691f446d4cdf9fb9e711351ac lines=14 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T062752Z-05a8ab1d.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=e8a4921ea553eb22b8cbc9ba023fa06e70e32aa247fee0c733ab848576e48ee6 lines=2 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T062752Z-05a8ab1d.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=009fc5470cfb1b1fe655dc6a1fddda4380e4684258ce69e5accacd3d54f39c1c lines=4 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T062752Z-05a8ab1d.log>>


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
