96ee162c1982ca927d7d0796fe8a6eb18bbbe747
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=29 of=511 truncated=no
raw: .dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-1-20261228T004620Z-c4c9c1db.log sha256=c4c9c1dbaede23f2b2054bc0b72a5e49d2511f9fb94db4b49d68e2a98f5d277d bytes=47062 lines=511 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7d8ceedf9e38a885b62311e223e39fdd20ccb780845e706c7c5c57b85cafe1c9 lines=13 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-1-20261228T004620Z-c4c9c1db.log>>
Global constraints: <<slot elided: name=global_constraints sha256=f34168fa36f82cb915580649fa88735421997438b2d271e96368a6806de1c741 lines=10 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-1-20261228T004620Z-c4c9c1db.log>>


Start sha: <<slot elided: name=start_sha sha256=de7cbc662960789806b6ccae5a54b52724e6df4938bb821f12eab90a84df3fd5 lines=1 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-1-20261228T004620Z-c4c9c1db.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=4bfcc25633e8acb4f643d5aca9310315816a1e3889c94733cadbcf966d03febd lines=403 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-1-20261228T004620Z-c4c9c1db.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=158531669f4e7856b73dd937e37819ac6e781b0e5dea3179f8a94e398c127194 lines=52 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-1-20261228T004620Z-c4c9c1db.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=eec1aa5a2d7cc6cacf188f06163fc2129f1a091b5ee7b92776480f5e276863d8 lines=3 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-1-20261228T004620Z-c4c9c1db.log>>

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
