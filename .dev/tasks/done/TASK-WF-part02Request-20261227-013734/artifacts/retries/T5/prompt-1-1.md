035e839118a5c84199f94026f1b9fc0e315ee75c
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=34 truncated=no
raw: .dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T024920Z-a2d747cb.log sha256=a2d747cb872d65f3142534e2c5a49738a5fc1cc67dc19967159386a7691e0c89 bytes=4204 lines=34 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=f33393e4ee0dac97ecdd0195d9b62cb2e641ed05bf4c3ed0480f108e7cdf2ec2 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T024920Z-a2d747cb.log>>
Global constraints: <<slot elided: name=global_constraints sha256=cd536d8689179ab79cc94f6abcfeb3318e73ac5fe03e015e4d01caf480c65825 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T024920Z-a2d747cb.log>>
Start sha: <<slot elided: name=start_sha sha256=3bf540fd8a29f978b66ea0f6dc06817b8ce108d5cefb8684f628a5d46769cb32 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T024920Z-a2d747cb.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=e66ee06f8dae7bd2e72df3b1dd185bb12ad7edf7fe6fb1530d1c85da9a6ac248 lines=4 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T024920Z-a2d747cb.log>>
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
