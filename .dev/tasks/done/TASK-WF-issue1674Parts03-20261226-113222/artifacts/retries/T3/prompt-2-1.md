7df79449a8016e16cdff4b29f29177ba5b7e904a
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=1798 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T122500Z-e0ac5f62.log sha256=e0ac5f6273c3ca390f2bad7e2b27f7a8dbc38d5a3c9ca7b23dad40ed195aad74 bytes=113222 lines=1798 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=0179739f686baebaaf5e8c89a0d8cea445d4da970232acf533fd4aad2cf8d484 lines=31 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T122500Z-e0ac5f62.log>>

Global constraints: <<slot elided: name=global_constraints sha256=fcf16ecc7c1c9cb48c9b76b3925ece1e82e9c81810e8b09d3488591ce175a26b lines=17 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T122500Z-e0ac5f62.log>>

Start sha: <<slot elided: name=start_sha sha256=3b2758f07fdc330f106c64170945decd519eaaf3aa10c997eebeb7f7765daa64 lines=1 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T122500Z-e0ac5f62.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=0bab46cc7ffc4e993f530978967dc9fcc55173ef1c7a8ec6b3c41f508d2758f9 lines=992 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T122500Z-e0ac5f62.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=5fb713b3afc9178eb08af41fb45482d735025cce286113c9f0366849df68b0c3 lines=723 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T122500Z-e0ac5f62.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=f5d11bdb008a740fecfdfd646109619654ee58c59d89231fb332a04a8aef115d lines=1 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T122500Z-e0ac5f62.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=b71ad7f546c72f168f920769d9431a4fe82eb62f8129be7b77392c35a250754a lines=3 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T122500Z-e0ac5f62.log>>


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
