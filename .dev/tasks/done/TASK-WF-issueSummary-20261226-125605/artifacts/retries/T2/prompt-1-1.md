2d56be85fdb40055d74f7cd74f6b2215fb87b3b6
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=359 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-1-1-20261226T132516Z-5fee9ef4.log sha256=5fee9ef4fc3e5f59ab8b81e3d84990eb3b33395158a34399ee79c145e19680fd bytes=22522 lines=359 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=fa22807923758c67b12fa50fa08ab1d55d3402c20af02b3891916e933b2a51d6 lines=31 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-1-1-20261226T132516Z-5fee9ef4.log>>
Global constraints: <<slot elided: name=global_constraints sha256=99f189d5874909e625fc2c5d4cab12f36338213137c3a5612f82e6b46571aa48 lines=12 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-1-1-20261226T132516Z-5fee9ef4.log>>
Start sha: <<slot elided: name=start_sha sha256=6f954955784c0c5547c0b6a39f238d43a9c2d1c0e79a79a56d0d1e5c6e8c9e16 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-1-1-20261226T132516Z-5fee9ef4.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=f3fa37cc8afe74958354bfbe7cefbcb45ed1c5451b5b8e1a7099001b29e497d3 lines=287 raw=.dev/evidence/TASK-WF-issueSummary-20261226-125605/prompt-1-1-20261226T132516Z-5fee9ef4.log>>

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
