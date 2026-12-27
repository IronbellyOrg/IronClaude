49c4e2a9488a9191d37433b2452a7b35a30db912
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=47 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-025418/prompt-1-1-20261227T041627Z-fe4a4e87.log sha256=fe4a4e87be74f4a63e6182e9efff123f45cb7838694c2cffb7f93d48799f500a bytes=6278 lines=47 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=38d1680ff074ea917311015a934a2682f435179f7930b34316e3ae1f6a4af51c lines=5 raw=.dev/evidence/TASK-WF-issueSummary-20261227-025418/prompt-1-1-20261227T041627Z-fe4a4e87.log>>
Global constraints: <<slot elided: name=global_constraints sha256=1db90bc0301f06509c9c295568d5f2a9b7853649d48995a60cb81a943ee29aa2 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-025418/prompt-1-1-20261227T041627Z-fe4a4e87.log>>
Start sha: <<slot elided: name=start_sha sha256=dec507ca745755a3c373b7a17b44ac02f87adb4619053e91aaa6fcc5e7f3dcab lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-025418/prompt-1-1-20261227T041627Z-fe4a4e87.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=1e1d5a8484ee5d9ab71459536de668521dbe30ab607c35930747d2de4ed3a107 lines=13 raw=.dev/evidence/TASK-WF-issueSummary-20261227-025418/prompt-1-1-20261227T041627Z-fe4a4e87.log>>
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review):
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
