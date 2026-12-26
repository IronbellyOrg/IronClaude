6e21c8ae3c46c82d66d0d411dd9c09f22fdb0228
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=416 truncated=no
raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-2-1-20261226T230843Z-f0ea7cd6.log sha256=f0ea7cd63c6b8cfcf7bcbfea4481071a40c2ebe324a4846ba89951b0e730ff45 bytes=34519 lines=416 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=9d1aaea6bb2f31cf7038b3623452d9be665625ef4f699a3f798dfa3ca2a9b9b5 lines=21 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-2-1-20261226T230843Z-f0ea7cd6.log>>
Global constraints: <<slot elided: name=global_constraints sha256=c4dddcc90fa08d7b1622b1017edc5e8d17a74dae482a8d6dcb6ed61e8a31bfcf lines=11 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-2-1-20261226T230843Z-f0ea7cd6.log>>
Start sha: <<slot elided: name=start_sha sha256=7fa3e80d90fc6100b53e39776790294c510e234aa6c6166834ce1dc1f907db9d lines=1 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-2-1-20261226T230843Z-f0ea7cd6.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=d8887341b1226c2a2137c7fe5ab407c471d2c38c90b260def2dd9071a92b7e6f lines=273 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-2-1-20261226T230843Z-f0ea7cd6.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=2f2803f6e40eb0a1f1372352b0760820389599d2619c9b115635c1fda3964f44 lines=73 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-2-1-20261226T230843Z-f0ea7cd6.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=b16d44797e9b82e4f8af5500c38e6f0bc09edb278805507135d85d6ab712ecc1 lines=2 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-2-1-20261226T230843Z-f0ea7cd6.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=792e82a3bc6b1be39168849182cb971709c2dd8954ed7d0b106ee4dd8f7ea894 lines=9 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-2-1-20261226T230843Z-f0ea7cd6.log>>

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
