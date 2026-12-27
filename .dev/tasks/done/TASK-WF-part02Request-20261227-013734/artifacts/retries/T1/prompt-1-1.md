29afdda9d045a129e99e59906c9613593b4f47ed
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=34 truncated=no
raw: .dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T015313Z-a053be0a.log sha256=a053be0ad5467f38c59e9eb531b9eae7108d7ccc7fd1b51c80c1830d45bf5b45 bytes=4213 lines=34 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=63e4519e21fecb5b1567e854307e2fdb137c44e50d8d609b1c61bb9478303e3b lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T015313Z-a053be0a.log>>
Global constraints: <<slot elided: name=global_constraints sha256=cd536d8689179ab79cc94f6abcfeb3318e73ac5fe03e015e4d01caf480c65825 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T015313Z-a053be0a.log>>
Start sha: <<slot elided: name=start_sha sha256=fdec3b699401dfaf26d55aa82be2a84eeba51c3e55bfd8dc7f528a6de4b64dcf lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T015313Z-a053be0a.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=0d5e86ba57605097bd16f541c8268f1984b3565abf720bd21d7bb31711003dfd lines=4 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T015313Z-a053be0a.log>>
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
