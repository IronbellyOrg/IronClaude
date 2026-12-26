9d6d481210ccddb7a0fbe47eb527cfc9d767d2e4
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=414 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T115626Z-24c61aca.log sha256=24c61aca63e83454d9693fb8a853495657fd7a64e9950dd2e28a934407c5ff3d bytes=33870 lines=414 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=1735e00031a89ebb3b80019737be7c85ec7ca5d6971396edac5f7b80d5e9e115 lines=29 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T115626Z-24c61aca.log>>

Global constraints: <<slot elided: name=global_constraints sha256=fcf16ecc7c1c9cb48c9b76b3925ece1e82e9c81810e8b09d3488591ce175a26b lines=17 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T115626Z-24c61aca.log>>

Start sha: <<slot elided: name=start_sha sha256=bc8c757c376020a73158110b34dd989088a5b1d4d804b69ccf71c309dc088b4b lines=1 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T115626Z-24c61aca.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=a87f62e020b696ccad809e5b1f839726fb436546a5ff1251fd30ea722278916c lines=337 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T115626Z-24c61aca.log>>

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
