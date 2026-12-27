08d760979cd8e07215941a5aa211fa0d3218c3e6
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=33 truncated=no
raw: .dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T095051Z-b6e2c885.log sha256=b6e2c885ba1293a26eff28c98c0e6a90ae7c00533db6e00f0296d8a1e7142534 bytes=5628 lines=33 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=020f875b9d8f0c40b426bd866b10a1f3142679cd95316c60da47212685acba8c lines=1 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T095051Z-b6e2c885.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4f9e8fbe3e703ab30f7de52400d523d7273961a1c76d359f071b68f2a78150f lines=1 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T095051Z-b6e2c885.log>>
Start sha: <<slot elided: name=start_sha sha256=ed3c96e49b2c4cc77472697dfd379ec45d9275c3af7ab955bb7b6caf2fcffacb lines=1 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T095051Z-b6e2c885.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=8d5d613d142858fe1e644093e23f1bca44368c7e470aab63d24c1e4ee9a6008c lines=2 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T095051Z-b6e2c885.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=55f15cd61a4b502dfe2d06496f1c27eab8257b3ab3228cf79b3e862eea35a28c lines=1 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T095051Z-b6e2c885.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=428898e46677b84a13c7165c0f09813b173b12e3500876b04cc4936adc462e23 lines=2 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T095051Z-b6e2c885.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=b503d499f34f93fc06de11d074aea1af9da0c905637cc632fcd63d0abc65729b lines=1 raw=.dev/evidence/TASK-WF-part04Source-20261227-080509/prompt-1-2-20261227T095051Z-b6e2c885.log>>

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
