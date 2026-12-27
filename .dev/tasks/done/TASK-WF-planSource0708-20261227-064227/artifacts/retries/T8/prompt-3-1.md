8d311b3c8c8924da8e7790d991d41b0ff46a3ce2
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=349 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-3-1-20261227T080229Z-c8b66deb.log sha256=c8b66deb226f02a1712de851b5abc93068dce9002a6e2445724f9836dbb98b76 bytes=33787 lines=349 redactions=unknown
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=06d94e2aef0677321658fb77eb02251400846aeaef8b8bab15f58ee2fe780d49 lines=12 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-3-1-20261227T080229Z-c8b66deb.log>>

Global constraints: <<slot elided: name=global_constraints sha256=44b37209fc94a0b7e1d9ce9aabfeffb5554c103f7a4d2b31b4ce27b989f794a8 lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-3-1-20261227T080229Z-c8b66deb.log>>

Start sha: <<slot elided: name=start_sha sha256=8bbd0f9d1f0b4606e05aa43cb8ce07204a247ad7b6033b92675dfd91a2823763 lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-3-1-20261227T080229Z-c8b66deb.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=f903786b3a9a8ec03240d805a44a526051e5a31e2709d94c3a9434617f0ef9de lines=250 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-3-1-20261227T080229Z-c8b66deb.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=a6fa3db1ff386c25b4d121d2b2a7914c4873852ac5acd5c2b638981f25a89d15 lines=32 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-3-1-20261227T080229Z-c8b66deb.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=aead382806f663314a17b51840b4e62456573311e109d67ae293f2e2787ba45d lines=5 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-3-1-20261227T080229Z-c8b66deb.log>>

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
