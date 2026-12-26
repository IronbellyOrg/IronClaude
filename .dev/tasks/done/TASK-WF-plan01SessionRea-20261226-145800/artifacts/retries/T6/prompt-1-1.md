759ebfa1dccfb96b0b9d866cf4456fe6f9fcc70c
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=378 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T154658Z-12b481ac.log sha256=12b481ace27952993aaf767086630bcc39c5769a415cf2e8b89864599e4e4e94 bytes=27014 lines=378 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=2c36b44717ede425080b5373f5d7489599dfe4f4ad65202c8b8fbfc03cc02674 lines=37 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T154658Z-12b481ac.log>>
Global constraints: <<slot elided: name=global_constraints sha256=608bb562384e7131ba73181bfecfcaf187b30fc19dbf3b641a6e5650e52b3e8f lines=19 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T154658Z-12b481ac.log>>
Start sha: <<slot elided: name=start_sha sha256=4e687a0798c1f6ddea213277ce838b6be954c50d508314468d0e509488e0a370 lines=1 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T154658Z-12b481ac.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=13534ea72a38ab7903550bbc34a0b2a0a80e43d996420e42d5470459a3699033 lines=293 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T154658Z-12b481ac.log>>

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
