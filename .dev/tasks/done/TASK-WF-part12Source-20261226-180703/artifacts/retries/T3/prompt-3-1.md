dad3572f0d7d0df68a7fba42a07197ee19940e98
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=160 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T184730Z-5d791faf.log sha256=5d791faf3e195c3798c8cf4fd3871558d07e1d72be6b2cd046cec20235e1d724 bytes=18598 lines=160 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=94e4f82e431ec23191d5a12d57a8e9bbe61c127df494f703848bda1cc6065e29 lines=17 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T184730Z-5d791faf.log>>
Global constraints: <<slot elided: name=global_constraints sha256=0df3c6d796e70569676dc9f7a7c6a8a961ef7cacce333f9a7f16ae856594377c lines=10 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T184730Z-5d791faf.log>>
Start sha: <<slot elided: name=start_sha sha256=a5dd16e9893d41c947f050fd6dd0688462b156c86a9de132980cbcd74f3adb49 lines=1 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T184730Z-5d791faf.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=e7353c744ff13a6147e8dffcb5cd72ee8d0a506ca2858af9983dca1152bd174b lines=52 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T184730Z-5d791faf.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=eb129a9cb78829eea4a768699f0bd916ed42f366da5b37cb48db9fd7455c9319 lines=50 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T184730Z-5d791faf.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=6f0e7013b672b06675f198931be4c84a6f02bed093ea5f7753512a738e6f7324 lines=3 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T184730Z-5d791faf.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=fc6c1dc64ce014a0fa22bfbc4fe3a624bc49a2a5dc03a9b360c3a18348e7536d lines=3 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-3-1-20261226T184730Z-5d791faf.log>>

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
