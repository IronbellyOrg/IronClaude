a2433d11ab2f36992a50e6c15e2fbf1166a7246e
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=33 truncated=no
raw: .dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T024357Z-c44e6506.log sha256=c44e6506968f1265ecc6f7a9f373a0d783897ac50afeb2daf30f703622f7dd5d bytes=4137 lines=33 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e9dd2623f46cf3da2c18a4fddaf7c709ba717760e615a35f58b7c67853e83346 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T024357Z-c44e6506.log>>
Global constraints: <<slot elided: name=global_constraints sha256=cd536d8689179ab79cc94f6abcfeb3318e73ac5fe03e015e4d01caf480c65825 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T024357Z-c44e6506.log>>
Start sha: <<slot elided: name=start_sha sha256=aae2c19294b66768afd543bb0738ae6c74710bac23960237e20932f064529dd1 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T024357Z-c44e6506.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=d8b13db1f4019dc195ce543921e0552f0a6529022be8bf4473e8871c70c6a8a3 lines=3 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-1-1-20261227T024357Z-c44e6506.log>>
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
