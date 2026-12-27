21f41321d315573f9aa3f05c827c4504ab134f2a
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=34 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-1-20261227T202937Z-666177fe.log sha256=666177fe853e705b0e9311a4de6ee96981e7f9dfef71bc03aea01327a1df1631 bytes=4437 lines=34 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=4ffb1e7b1b02540ecbe658b91505fecae1294bccf42ef6cd0f44858550e475e2 lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-1-20261227T202937Z-666177fe.log>>
Global constraints: <<slot elided: name=global_constraints sha256=03ddec6a58bbe90cb720663fc73e1b09df34a5211b193f349cc6353ad03bff25 lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-1-20261227T202937Z-666177fe.log>>
Start sha: <<slot elided: name=start_sha sha256=e1cc4958d0c3c0537eff8def7dcb32ff9ee36f931cf6717ae5595425dcb2c03a lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-1-20261227T202937Z-666177fe.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=1310ff87f7f610486bab98a2970fb25a8e2e12c4316d74dc440f568609b3f393 lines=4 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-1-1-20261227T202937Z-666177fe.log>>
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
