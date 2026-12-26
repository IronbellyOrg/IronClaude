a6e4afaf7395211bf5a93386559fe0cc1b16f63f
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=335 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-1-1-20261226T094333Z-bc89c41e.log sha256=bc89c41e83109f12305fd551149f9e86c35c5dac267eedbf0dfae84ad1f6c24d bytes=24334 lines=335 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=cde5ad153b75a62da2cb0448b9af3657235792b2f9cb114074886afefc9639ec lines=25 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-1-1-20261226T094333Z-bc89c41e.log>>

Global constraints: <<slot elided: name=global_constraints sha256=24f8a579833a664c882e8f4282ce8a5d0a9e2dd5474540d0ca4a2595e3869046 lines=20 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-1-1-20261226T094333Z-bc89c41e.log>>

Start sha: <<slot elided: name=start_sha sha256=ed12e04ccb6898df3c0dab9eac9313b12e728f58bf12c51fbb3843c2f5d94f6a lines=1 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-1-1-20261226T094333Z-bc89c41e.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=8528034af98d7b1731d60c599256e99117393e5b65e9c857b4b14eff5cee4fc0 lines=259 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-1-1-20261226T094333Z-bc89c41e.log>>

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
