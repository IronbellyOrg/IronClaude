71565a9fdefd79721bf004b521dfb692adc2ef4e
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=32 truncated=no
raw: .dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T134222Z-1a8b3b27.log sha256=1a8b3b2721ead5eeccebbda0ba08ee21fc8bfe51cd77c72150d573e4d6547fd2 bytes=6647 lines=32 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=f9a859abe775c9b1251597fddb559b679f33d82c809ef3ba3a5d9c445737cfc8 lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T134222Z-1a8b3b27.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4f9e8fbe3e703ab30f7de52400d523d7273961a1c76d359f071b68f2a78150f lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T134222Z-1a8b3b27.log>>
Start sha: <<slot elided: name=start_sha sha256=5741a2e356e60fe17c1360b908f2747782a7045ca4b5587547e99c12064f74c9 lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T134222Z-1a8b3b27.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=0a19a12616246358caa87c4dd9975103d226356e99cfed7f567a745229ad48c3 lines=2 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T134222Z-1a8b3b27.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=1e863b53e2db7fac2c4e6063866ea5c6018c91ecd365f7e0b9bca8daef32ee3f lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T134222Z-1a8b3b27.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=1383ed916d2e120287f63d2879a57194b43533be8735854009c4a89b871d027f lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T134222Z-1a8b3b27.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=52745fdf94d368d1569626b9d4c6e8e8683ddebbb032ef305ca24556be979c09 lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T134222Z-1a8b3b27.log>>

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
