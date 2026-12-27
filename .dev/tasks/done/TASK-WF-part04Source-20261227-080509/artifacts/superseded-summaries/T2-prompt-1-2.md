08d760979cd8e07215941a5aa211fa0d3218c3e6
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=33 truncated=no
raw: .dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T094248Z-7f50c0bb.log sha256=7f50c0bb3e5870a21ed482fd299c013df30ac62b2495ad10637d9f4b66bd8c8f bytes=7261 lines=33 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=29fdf1299901eb9f5c2728a3f7299e200139075caed9f6e44d01badd4ac163d9 lines=1 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T094248Z-7f50c0bb.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4f9e8fbe3e703ab30f7de52400d523d7273961a1c76d359f071b68f2a78150f lines=1 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T094248Z-7f50c0bb.log>>
Start sha: <<slot elided: name=start_sha sha256=ed3c96e49b2c4cc77472697dfd379ec45d9275c3af7ab955bb7b6caf2fcffacb lines=1 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T094248Z-7f50c0bb.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=735fe14c7b99759cec07d9c3e21dab64e7f43c6b7737924c70db0705ec273ff9 lines=2 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T094248Z-7f50c0bb.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=4aa56024b0a816a2aac510b5293912cd0f41e5ed99454d35a03f624338fc4f03 lines=1 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T094248Z-7f50c0bb.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=32cb310b6dcc38d3af3dae4a59866c32855137b1b45d6da8e1048fa7a2efd46a lines=2 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T094248Z-7f50c0bb.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=ce1f552b7608ee51ff4da60f84cff96a79800cd7568a3639b366c726ded853aa lines=1 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T094248Z-7f50c0bb.log>>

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
