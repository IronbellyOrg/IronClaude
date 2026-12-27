f9c53ec66b14d88c00dec91d41271dbced8f6966
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=37 truncated=no
raw: .dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T182854Z-87e7014e.log sha256=87e7014ebb124cf7cdb2ff1155c2cfe325597571a46ddba211866ca51eea939e bytes=5424 lines=37 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=553192fc60da076892ee9ec833085ed5cfdc0a955e2e9d65d388146145affe6c lines=1 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T182854Z-87e7014e.log>>
Global constraints: <<slot elided: name=global_constraints sha256=34a1879eb74738c7d5eef80ffd5443fda01f6fe3a63228a2d63d14dfbd472cd6 lines=1 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T182854Z-87e7014e.log>>
Start sha: <<slot elided: name=start_sha sha256=1d15ba94c471eee06ebe6e815c8f7375b0ace50fc9bfc930b343a59724abfc5c lines=1 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T182854Z-87e7014e.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=82cf13b6f3b3b7477a9fb0fa20a56f25091842a7916b85790bd2263cd63e090f lines=4 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T182854Z-87e7014e.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=f7260dab0c945d8f9cfe9c79a80a7e67dd441e3cd58e34973284e0e3268510b9 lines=1 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T182854Z-87e7014e.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=7a027cb0c3b9bb441b353b4b6b991e406ff046539ce024c6ef28b099280ce86f lines=3 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T182854Z-87e7014e.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=51f5fc65a864a14db72be9d32aa378c50b29fa67fc6e07a1382a5d2e79e1acb7 lines=2 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T182854Z-87e7014e.log>>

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
