723a1c197dd18c9afbfdb372bd5c5184a5b788ce
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=156 truncated=no
raw: .dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T031115Z-7a2a76c6.log sha256=7a2a76c6cda1edcf3db58ffc110cf55cc2eaa2400367ef56106ba9cf8cc6174c bytes=13358 lines=156 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=023504b7c9d1d4448b63a470d32574c87fbee5b9c9b19b943696b1af8e6ce058 lines=15 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T031115Z-7a2a76c6.log>>
Global constraints: <<slot elided: name=global_constraints sha256=bf90c095d66ab5b815a3a756cb9eb9824bac28bd7ce553a5e3bd2fd579e99400 lines=16 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T031115Z-7a2a76c6.log>>
Start sha: <<slot elided: name=start_sha sha256=5d9c1f0944079674a052b582d5469578444c88f8df6e3ba521a1d67d4ca5d53e lines=1 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T031115Z-7a2a76c6.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=b4241a12e1be91efeff6cf47141799c365fe0f2de4c63ef06df9692bf251166c lines=88 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T031115Z-7a2a76c6.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=e94589dedb2b780dc51f1cbb064c4afb03c1b038473e61e59277ce7e35f106c6 lines=10 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T031115Z-7a2a76c6.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=5d4b67d9edd3316c4b3e15d400edcb3f666fc03f9a1fb02985e9cad12c881261 lines=1 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T031115Z-7a2a76c6.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=1169404cd2b9bcbee44eada35ae188408c6d68d4176bcaf618c75fb038f0be3d lines=1 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T031115Z-7a2a76c6.log>>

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
