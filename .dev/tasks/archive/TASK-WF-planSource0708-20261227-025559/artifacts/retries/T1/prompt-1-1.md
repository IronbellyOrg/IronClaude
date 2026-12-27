99ee85fb92ebc5238f6bdfb9eebc70eef60ee99b
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=290 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-1-1-20261227T040832Z-c8b60572.log sha256=c8b60572a2a6600f58b6a6eadffab56f9343675e57f6a407ddfb56f2556526b6 bytes=24842 lines=290 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=fa8f9e14229a4d077c3a4d4c03e448d155bcec2a13a8fd2872c0b8d0e5d31369 lines=9 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-1-1-20261227T040832Z-c8b60572.log>>

Global constraints: <<slot elided: name=global_constraints sha256=3d3cf48792490fa2ce8079b050f4bc6b0f810269cd0c8a7731dde07fcc9ca2cd lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-1-1-20261227T040832Z-c8b60572.log>>

Start sha: <<slot elided: name=start_sha sha256=82ee73f6a6515f8465ea9f09ef8aba578b474494a6d943ed0eaa68e83d9bc3f0 lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-1-1-20261227T040832Z-c8b60572.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=857e86d211caec16bc221bb1885ae96e8e65d3ea0800f6d6444260a4fda3785c lines=231 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-1-1-20261227T040832Z-c8b60572.log>>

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
