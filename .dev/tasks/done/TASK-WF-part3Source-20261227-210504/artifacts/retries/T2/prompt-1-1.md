db4b7b156b617883fa02b8ddb188e11670f8517c
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=180 truncated=no
raw: .dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-1-1-20261227T212110Z-3b67fed3.log sha256=3b67fed3083b0e73df1a746659947825683067c741f3a60a81aec5a7b798755f bytes=12349 lines=180 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=14bdcc089b4e80900ae5444c937e2e17534948b9d1b4dc14592349ec10f38c28 lines=10 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-1-1-20261227T212110Z-3b67fed3.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4506d7badc843f222ad4ae7e2134be700043f26349810452bada23d38e6ff6d lines=15 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-1-1-20261227T212110Z-3b67fed3.log>>
Start sha: <<slot elided: name=start_sha sha256=616bf08d1c686b7e8f4e71d88ae2759e8435d1e372d7e66bffa0cc5a17f3bc67 lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-1-1-20261227T212110Z-3b67fed3.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=567c17a2e9bd330a33cbd4b78ea32cb0e63ced9c89488998b8710933f01b2551 lines=127 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-1-1-20261227T212110Z-3b67fed3.log>>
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
