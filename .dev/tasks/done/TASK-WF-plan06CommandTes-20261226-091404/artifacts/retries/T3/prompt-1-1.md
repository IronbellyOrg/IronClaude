f4c7e7a466378746f6922032edac521e7dcfe497
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=516 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-1-1-20261226T093900Z-2186d683.log sha256=2186d6836561e2c901976fe0dbecf9ac55ed475e5e8c77df497b204cce571cb8 bytes=35602 lines=516 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=302e7b62864cd507589e817ec129cc683f27669484dd9684e7b1fa6a9c7d5f03 lines=37 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-1-1-20261226T093900Z-2186d683.log>>

Global constraints: <<slot elided: name=global_constraints sha256=24f8a579833a664c882e8f4282ce8a5d0a9e2dd5474540d0ca4a2595e3869046 lines=20 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-1-1-20261226T093900Z-2186d683.log>>

Start sha: <<slot elided: name=start_sha sha256=1158455c926e3ece69f667258f042c0bec949ab2221842ff1a9b195608b0355d lines=1 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-1-1-20261226T093900Z-2186d683.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=33539c9c255f3bcd4a53e2993ae3fd2e46986c01851cfae4cd48e8ce543f33e8 lines=428 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-1-1-20261226T093900Z-2186d683.log>>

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
