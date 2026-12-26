9dbc78f9208aef308d517d64bd1f95d8966c16e6
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=223 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T131707Z-5e581bf2.log sha256=5e581bf274d880b51d231f4f747f49d87a9a9c442872d776b422e907c4add71f bytes=21952 lines=223 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e16a84829684fad9c41640d2b49d930223c49d83b1a82ba46c406d8af129ef32 lines=25 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T131707Z-5e581bf2.log>>
Global constraints: <<slot elided: name=global_constraints sha256=219e15b9b3775fbfb02115c366bf087204fb5e513a0ea61d373da99d65bdc209 lines=17 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T131707Z-5e581bf2.log>>
Start sha: <<slot elided: name=start_sha sha256=667d121f09cbbba2534b6fd546b00fb24086d0ac0dac8a7a2602cb7364751786 lines=1 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T131707Z-5e581bf2.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=6220139fbc5a36b198fed366bfbf37635c63e2a14f971f0c44f16d2d33093a2f lines=117 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T131707Z-5e581bf2.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=f4f1e7b1986de23fddc78badd21b27880dd1c7d524df859aa29f424889014c1f lines=25 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T131707Z-5e581bf2.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=1da518eb1c9774a9312298ff19c907bb64186eacf298b0c05a07f45e995096d4 lines=2 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T131707Z-5e581bf2.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=58c3f6b91a0a9cb1fe25d9c9498ef6549249401d1ea950b3ed6c187870595fc0 lines=12 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T131707Z-5e581bf2.log>>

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
