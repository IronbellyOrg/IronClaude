96ee162c1982ca927d7d0796fe8a6eb18bbbe747
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=29 of=524 truncated=no
raw: .dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-2-20261228T004620Z-21a2187f.log sha256=21a2187f8d95fcdb22b43640d5688c612509c4732652d13db2050938a27841e6 bytes=48154 lines=524 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7d8ceedf9e38a885b62311e223e39fdd20ccb780845e706c7c5c57b85cafe1c9 lines=13 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-2-20261228T004620Z-21a2187f.log>>
Global constraints: <<slot elided: name=global_constraints sha256=f34168fa36f82cb915580649fa88735421997438b2d271e96368a6806de1c741 lines=10 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-2-20261228T004620Z-21a2187f.log>>


Start sha: <<slot elided: name=start_sha sha256=de7cbc662960789806b6ccae5a54b52724e6df4938bb821f12eab90a84df3fd5 lines=1 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-2-20261228T004620Z-21a2187f.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=563ac8e9928d9c8b5aa8962ba36dad5a9037b13f890e63524c820aac06e9527c lines=414 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-2-20261228T004620Z-21a2187f.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=526bfc884e57e4394ac7f376bbb98aa227d029a1ffefcde71802fd703687c81a lines=53 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-2-20261228T004620Z-21a2187f.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=56e2e7502a9c0dbf2d4fb09be092cce70c31df938072a27a166a046d2f9089bc lines=4 raw=.dev/evidence/TASK-WF-part5Source-20261228-003242/prompt-2-2-20261228T004620Z-21a2187f.log>>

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
