d7f9e64032063cb042d821dc7467c14b9e3df1fe
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=169 truncated=no
raw: .dev/evidence/TASK-WF-part2Summary-20261227-183152/prompt-1-1-20261227T183915Z-27daa095.log sha256=27daa0954b871c35b32ef3f94d10241515c5fd88edd996f15564665fb26e726a bytes=11163 lines=169 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=54a7b94ef616be1b2a587079bf01fbb67b677350832d184a21d179b35c328f01 lines=20 raw=.dev/evidence/TASK-WF-part2Summary-20261227-183152/prompt-1-1-20261227T183915Z-27daa095.log>>
Global constraints: <<slot elided: name=global_constraints sha256=779d247700d46aecea5d1b2c88ef09b8ec1a144b4def84dc134d4003e6952cc5 lines=7 raw=.dev/evidence/TASK-WF-part2Summary-20261227-183152/prompt-1-1-20261227T183915Z-27daa095.log>>


Start sha: <<slot elided: name=start_sha sha256=19a64faa03336712b7cb251f4c5f9d97ba76a8866d851b48f5adb76baeb3b229 lines=1 raw=.dev/evidence/TASK-WF-part2Summary-20261227-183152/prompt-1-1-20261227T183915Z-27daa095.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=24cf2492730421531aeb0ce6f819fc97008d3043f1a740abb7252db01d142c7f lines=111 raw=.dev/evidence/TASK-WF-part2Summary-20261227-183152/prompt-1-1-20261227T183915Z-27daa095.log>>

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
