6fe94c5a6fa902f1cd697c58f12273e95f7c46c4
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=207 truncated=no
raw: .dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-1-1-20261227T224934Z-7600d5a5.log sha256=7600d5a5424d065806a0d78470bb1bd941647eee827d9df93ead956e9ea80ca2 bytes=16501 lines=207 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=8fee6547657eb85bbecc18eb03b5cfb1248bc140cc4ee4424b3459af6ad9d093 lines=9 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-1-1-20261227T224934Z-7600d5a5.log>>
Global constraints: <<slot elided: name=global_constraints sha256=60f49ba1b33dd5d7a9b1e422a45355a5716e72ef42d03ddf2ceae3a5e3b9b124 lines=11 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-1-1-20261227T224934Z-7600d5a5.log>>
Start sha: <<slot elided: name=start_sha sha256=0afa8038dad92005f63c8cabebd102fa25bbaf25bedf985a0248eb44ecc1574b lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-1-1-20261227T224934Z-7600d5a5.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=d38a1ef0285bb655499a20d99ba3980cdfb869ae1c1500bd3ed361469e7c7e4c lines=159 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-1-1-20261227T224934Z-7600d5a5.log>>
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
