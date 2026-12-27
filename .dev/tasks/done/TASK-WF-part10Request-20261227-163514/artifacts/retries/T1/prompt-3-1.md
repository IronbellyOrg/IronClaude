cac3654997245eaa8a43ad24d7d2bc59a9d7ac34
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=37 truncated=no
raw: .dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-3-1-20261227T170309Z-bbaa1036.log sha256=bbaa1036e8df18e87ba3e9989ff79f93f36ea19ac67c63fc18ad46a9656d9e5b bytes=6210 lines=37 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=227dfb4e8193bf1d5ab4b61deb9eda19f1679d1afdb3160021f1dda01528090d lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-3-1-20261227T170309Z-bbaa1036.log>>
Global constraints: <<slot elided: name=global_constraints sha256=1251d85256d577f9737ce1628f57fdf0d738c35fb85528a722f268ecbf619341 lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-3-1-20261227T170309Z-bbaa1036.log>>
Start sha: <<slot elided: name=start_sha sha256=f4fe5bb85a5c3187326fdfe82d7bcb5d75d1baeaf44bdcdbed69ee2f29f55464 lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-3-1-20261227T170309Z-bbaa1036.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=0d0bf2c03fd47b94c77649fda6332d10e3b0d0e51e9d9c6bb95bf0af19102e81 lines=3 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-3-1-20261227T170309Z-bbaa1036.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=ef77759bd58bc2b3acb99200bd0c1bdc3240e8a96a5d6747295289096bcd57a0 lines=1 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-3-1-20261227T170309Z-bbaa1036.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=0494083e4e758b433652d3a72034e2f05b49cf392650db8b6e8839b067397cd1 lines=4 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-3-1-20261227T170309Z-bbaa1036.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=696db29b8db88b4f745d138b3518d3d30883f7345f9c1003db6a7e164f6937cf lines=2 raw=.dev/evidence/TASK-WF-part10Request-20261227-163514/prompt-3-1-20261227T170309Z-bbaa1036.log>>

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
