dad3572f0d7d0df68a7fba42a07197ee19940e98
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=71 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-1-1-20261226T183839Z-ede70699.log sha256=ede7069980b12978753e08b1c723d5cb7fff15967092835c4bea2f7bab1c202b bytes=8083 lines=71 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=94e4f82e431ec23191d5a12d57a8e9bbe61c127df494f703848bda1cc6065e29 lines=17 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-1-1-20261226T183839Z-ede70699.log>>
Global constraints: <<slot elided: name=global_constraints sha256=0df3c6d796e70569676dc9f7a7c6a8a961ef7cacce333f9a7f16ae856594377c lines=10 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-1-1-20261226T183839Z-ede70699.log>>
Start sha: <<slot elided: name=start_sha sha256=a5dd16e9893d41c947f050fd6dd0688462b156c86a9de132980cbcd74f3adb49 lines=1 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-1-1-20261226T183839Z-ede70699.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=c82046583561886f654962b7cf948f24eaf7e077c5220112ef780e780f2df218 lines=16 raw=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-1-1-20261226T183839Z-ede70699.log>>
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
