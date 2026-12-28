5896dd25c658446ac7d8a17b5473c8f4a03bd914
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=491 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261228-013000/prompt-1-2-20261228T021929Z-26e0a63f.log sha256=26e0a63f3b2f11353ab666a206f3a457fe654e6b3cac016893aaa18c80780590 bytes=49440 lines=491 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=c5cb8327d1e42e2a3ffaa9db531e0c2218fe9dfa3a3024bdb22ab0f7dd1f5c01 lines=17 raw=.dev/evidence/TASK-WF-part12Source-20261228-013000/prompt-1-2-20261228T021929Z-26e0a63f.log>>
Global constraints: <<slot elided: name=global_constraints sha256=5d2263a1e1f93bcc509cf74f4b6e0a90c5dd2ff67202a79bfb5377b3811f02a4 lines=8 raw=.dev/evidence/TASK-WF-part12Source-20261228-013000/prompt-1-2-20261228T021929Z-26e0a63f.log>>
Start sha: <<slot elided: name=start_sha sha256=8abae6c4b54bed7fb4d3006eb15618dba415509d891a97a5fb4a59b04e71e41d lines=1 raw=.dev/evidence/TASK-WF-part12Source-20261228-013000/prompt-1-2-20261228T021929Z-26e0a63f.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=7bcbfb463c3a1f64e2db7f3bc1330196bf0926458c8ad06f184bf7188f427253 lines=435 raw=.dev/evidence/TASK-WF-part12Source-20261228-013000/prompt-1-2-20261228T021929Z-26e0a63f.log>>
 
 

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
