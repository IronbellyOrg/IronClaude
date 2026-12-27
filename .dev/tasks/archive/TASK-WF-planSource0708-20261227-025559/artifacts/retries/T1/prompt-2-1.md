99ee85fb92ebc5238f6bdfb9eebc70eef60ee99b
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=369 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T041239Z-dd3b3b2e.log sha256=dd3b3b2e6b636eec88bf84f7593982d5ab34760401ee941319a73c5cfcf47e7a bytes=31278 lines=369 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=fa8f9e14229a4d077c3a4d4c03e448d155bcec2a13a8fd2872c0b8d0e5d31369 lines=9 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T041239Z-dd3b3b2e.log>>

Global constraints: <<slot elided: name=global_constraints sha256=3d3cf48792490fa2ce8079b050f4bc6b0f810269cd0c8a7731dde07fcc9ca2cd lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T041239Z-dd3b3b2e.log>>

Start sha: <<slot elided: name=start_sha sha256=82ee73f6a6515f8465ea9f09ef8aba578b474494a6d943ed0eaa68e83d9bc3f0 lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T041239Z-dd3b3b2e.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=b56a5f7f9e8fa4c404636e0fc6932e3b50524ff00c9c4af1c90e13645c6e5a77 lines=237 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T041239Z-dd3b3b2e.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=6311b381e2f20d9d10afeac3465e8c7f37d8353d24beb211f8dd7cca709485c8 lines=67 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T041239Z-dd3b3b2e.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=253d66a39a6b4783d8f14aa5390a4f67f7bc0de641fcb7c47388cffd633846e5 lines=2 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T041239Z-dd3b3b2e.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=be2ebebfa4553cc34c5bee055618462482e5d61a42c3d6016567f8ad02b75410 lines=4 raw=.dev/evidence/TASK-WF-planSource0708-20261227-025559/prompt-2-1-20261227T041239Z-dd3b3b2e.log>>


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
