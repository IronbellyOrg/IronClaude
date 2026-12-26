2582955d98373de92a6a7a8ccbae2aeb175d451b
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=410 truncated=no
raw: .dev/evidence/TASK-WF-part10Source-20261226-214448/prompt-1-1-20261226T220954Z-61454303.log sha256=614543035ab2b5c096fb2dcf7c96fbbf5d01e687c83d479541f3979f781b75df bytes=28451 lines=410 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=0476a9ad712ef3aa9abdb739f9ac4aa2598943dec90cd506ff08fbdc9ffe7fb2 lines=20 raw=.dev/evidence/TASK-WF-part10Source-20261226-214448/prompt-1-1-20261226T220954Z-61454303.log>>
Global constraints: <<slot elided: name=global_constraints sha256=3be19ac58743d8669b73bb5b7ba6b02c18d92748dcab48a4e169a947bc6a4d50 lines=12 raw=.dev/evidence/TASK-WF-part10Source-20261226-214448/prompt-1-1-20261226T220954Z-61454303.log>>
Start sha: <<slot elided: name=start_sha sha256=3991ac69e7555f8b5dcff0fb9adb1dab0ae0c21ba786e21510fe25e8529ef920 lines=1 raw=.dev/evidence/TASK-WF-part10Source-20261226-214448/prompt-1-1-20261226T220954Z-61454303.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=63b1a9cc7a18d1053443cd328f8593f2c8a39393bce81c8c9ce61e2a11cea04d lines=350 raw=.dev/evidence/TASK-WF-part10Source-20261226-214448/prompt-1-1-20261226T220954Z-61454303.log>>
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
