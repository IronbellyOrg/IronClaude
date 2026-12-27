26daa13a11c43bd5b79a14b321dc1a3b140cf601
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=732 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T004733Z-0514db15.log sha256=0514db15238e11291b5d940460b3814dc1aea6d7d47b17d727ce6c94d00b3781 bytes=39875 lines=732 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=dbda7d82e0f3f0a1e6992d3d9ddbf7382ddf40558ecfb1cd1d49c638dcf7d151 lines=34 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T004733Z-0514db15.log>>

Global constraints: <<slot elided: name=global_constraints sha256=b6e534c313f5e71890341a63e8388e205418d3e10a9a85953bb914340a10ae00 lines=21 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T004733Z-0514db15.log>>

Start sha: <<slot elided: name=start_sha sha256=438678946a59260405337bae0b56903ee00b403f1efa223968fd8f48872a18d0 lines=1 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T004733Z-0514db15.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=e5b81c20a20686d417953e15f8e2f8138cef512ff98c661d1abbd30d58660c5a lines=533 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T004733Z-0514db15.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=529b9321fb4a125856c294822a97746481c2dd68546612c1c05b1a9a7f80c8f7 lines=102 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T004733Z-0514db15.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=76cc7667dc38a0ed1f61fb85aa0eeb9a097da6803a28a4300a740910527ab0ae lines=2 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T004733Z-0514db15.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=f98149b5df98a710b5d36d9824b02fa18bbfcae9d800c702f5b21a2eec62d3e9 lines=9 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T004733Z-0514db15.log>>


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
