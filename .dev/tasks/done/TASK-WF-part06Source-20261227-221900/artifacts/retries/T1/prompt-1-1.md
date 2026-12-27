1e5a36018938a3ea4f6a2a21f2eaac31c94b46f6
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=32 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-221517/prompt-1-1-20261227T225152Z-6fb75f62.log sha256=6fb75f62ea642895ca1872752fa7638ccd738ecc621bf577bda7c3cd53446469 bytes=4319 lines=32 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=390da3a979794bbfdad5cb6e6dcb1703804bd3f168eff6fd24139d1dbe6855a7 lines=1 raw=.dev/evidence/TASK-WF-part06Source-20261227-221517/prompt-1-1-20261227T225152Z-6fb75f62.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4f9e8fbe3e703ab30f7de52400d523d7273961a1c76d359f071b68f2a78150f lines=1 raw=.dev/evidence/TASK-WF-part06Source-20261227-221517/prompt-1-1-20261227T225152Z-6fb75f62.log>>
Start sha: <<slot elided: name=start_sha sha256=db5281dd3a9ea62e8437e92d7172a7d4d286d4957097302d6fc0cf6cf62e46e2 lines=1 raw=.dev/evidence/TASK-WF-part06Source-20261227-221517/prompt-1-1-20261227T225152Z-6fb75f62.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=fc2be0d265c5044657fe264a2b605444f485323dec654dec47b2a0d707e3d2cb lines=2 raw=.dev/evidence/TASK-WF-part06Source-20261227-221517/prompt-1-1-20261227T225152Z-6fb75f62.log>>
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
