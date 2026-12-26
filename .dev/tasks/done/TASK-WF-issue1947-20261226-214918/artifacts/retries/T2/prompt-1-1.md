6e21c8ae3c46c82d66d0d411dd9c09f22fdb0228
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=327 truncated=no
raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-1-1-20261226T230842Z-619daf42.log sha256=619daf42ff813d2c5d9239ad196daf3f4f657c98d5864b92edca2dc63d2a7944 bytes=26032 lines=327 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=9d1aaea6bb2f31cf7038b3623452d9be665625ef4f699a3f798dfa3ca2a9b9b5 lines=21 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-1-1-20261226T230842Z-619daf42.log>>
Global constraints: <<slot elided: name=global_constraints sha256=c4dddcc90fa08d7b1622b1017edc5e8d17a74dae482a8d6dcb6ed61e8a31bfcf lines=11 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-1-1-20261226T230842Z-619daf42.log>>
Start sha: <<slot elided: name=start_sha sha256=7fa3e80d90fc6100b53e39776790294c510e234aa6c6166834ce1dc1f907db9d lines=1 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-1-1-20261226T230842Z-619daf42.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=30d0850d72627ada64e76bda05a060707ad135de680a46232a19faf932dc0d5f lines=266 raw=.dev/evidence/TASK-WF-issue1947-20261226-214918/prompt-1-1-20261226T230842Z-619daf42.log>>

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
