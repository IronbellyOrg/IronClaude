d31093f9e8450ec3d86cb4b9f431cf7694ce99d5
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=303 truncated=no
raw: .dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-1-1-20261227T224623Z-1e688f6d.log sha256=1e688f6dc7896d523ecf3048b7c1fb5db4f990cb1b60c066390f6089dc9e3dcb bytes=21580 lines=303 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=6a698deb0cf110102127eb0beda6f821a22058e356185f5afd189edbbb340e07 lines=11 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-1-1-20261227T224623Z-1e688f6d.log>>
Global constraints: <<slot elided: name=global_constraints sha256=60f49ba1b33dd5d7a9b1e422a45355a5716e72ef42d03ddf2ceae3a5e3b9b124 lines=11 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-1-1-20261227T224623Z-1e688f6d.log>>
Start sha: <<slot elided: name=start_sha sha256=f77a51264d84ebf4b9acbe6df20c1d0592157bb215bed064a9b54878a6613507 lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-1-1-20261227T224623Z-1e688f6d.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=84fdd9b37982da2cf572c2281691b1901dd99fac8c8df1683c04714b2ca90fb0 lines=253 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-1-1-20261227T224623Z-1e688f6d.log>>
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
