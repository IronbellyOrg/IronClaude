cfa55e061d210e1248d7dd260ead0bf7e1182948
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-1-20261227T152525Z-a886380b.log sha256=a886380b07f0d1ce2c8217a5dd84fc43f18467ef6f2c32695d325866e36799ec bytes=4882 lines=36 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=a532d73ad6a3284dd9240a52639f8e56ad0f535f3825f446171d95e221a7400c lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-1-20261227T152525Z-a886380b.log>>
Global constraints: <<slot elided: name=global_constraints sha256=03ddec6a58bbe90cb720663fc73e1b09df34a5211b193f349cc6353ad03bff25 lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-1-20261227T152525Z-a886380b.log>>
Start sha: <<slot elided: name=start_sha sha256=36448ec393d59c3d2a69b4e5a77022680df56e43a448e9f891ab15064c3dc039 lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-1-20261227T152525Z-a886380b.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=3d8f9b4fe684ab8734d98d551778690e3419894885db01546d3c5a00a96874f8 lines=6 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-1-20261227T152525Z-a886380b.log>>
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
