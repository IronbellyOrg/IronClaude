8239170d82d1de0c7e095f238a2f979096a9f366
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=50 truncated=no
raw: .dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/prompt-2-1-20261226T080541Z-51969aee.log sha256=51969aee17b9f725bc116bafb677288d7e07a40777209b5c147bda7db97bb89f bytes=7463 lines=50 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=deb1c7233a1b5031d0cb0f95789525e930682c6be9e6184b91e40eb845b904b0 lines=1 raw=.dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/prompt-2-1-20261226T080541Z-51969aee.log>>
Global constraints: <<slot elided: name=global_constraints sha256=b2e7cd2280627121f2dde6a3213d026211688eed9f97fbb885abdffe79506592 lines=1 raw=.dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/prompt-2-1-20261226T080541Z-51969aee.log>>
Start sha: <<slot elided: name=start_sha sha256=703bef4a67a5459b08ee0b093540e35f97c1e1449071862e3aec3dffaca00337 lines=1 raw=.dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/prompt-2-1-20261226T080541Z-51969aee.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=2af16f611d8cfc9a1cb84247bf68fe08fc0f4ea051afd47e6e4841c348c445fc lines=5 raw=.dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/prompt-2-1-20261226T080541Z-51969aee.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=92804944e8f6652beae059950e51e54b20cd9a035978a9abacd695415d16d6e7 lines=1 raw=.dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/prompt-2-1-20261226T080541Z-51969aee.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=e405ac219d1f62d98f910050ac0a9f7c1d1ed39961ff5b0e6d8c3c7693d6aa89 lines=4 raw=.dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/prompt-2-1-20261226T080541Z-51969aee.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=21eb55d8807f25d4564c55be69d75f8c6cabee76ca38f6ad9e24d1ea389b029c lines=13 raw=.dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/prompt-2-1-20261226T080541Z-51969aee.log>>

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
