9d3fdd797a1c79b47089e083b2c558b1bf48c103
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=689 truncated=no
raw: .dev/evidence/TASK-WF-canaryProbeOfCan-20261226-234156/prompt-1-1-20261226T235011Z-5dbddc13.log sha256=5dbddc13617a8a15d2f2e5a8d68364255e7ed362319ddfce4f3d17e4480475c1 bytes=35534 lines=689 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=75cede24a1782e6ab7a5b83f754b2f7ee435376a82f37796dedf450fec953fce lines=22 raw=.dev/evidence/TASK-WF-canaryProbeOfCan-20261226-234156/prompt-1-1-20261226T235011Z-5dbddc13.log>>
Global constraints: <<slot elided: name=global_constraints sha256=7a85447ed6af01ca782902bd24b295ac8c00660cfc53be8f885204d959c85f3f lines=10 raw=.dev/evidence/TASK-WF-canaryProbeOfCan-20261226-234156/prompt-1-1-20261226T235011Z-5dbddc13.log>>
Start sha: <<slot elided: name=start_sha sha256=61ea9551b723887ec837a0b88401ec3958bb35ece394ff68ecee8d09a9f37bd6 lines=1 raw=.dev/evidence/TASK-WF-canaryProbeOfCan-20261226-234156/prompt-1-1-20261226T235011Z-5dbddc13.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=6d39d49ea76ec4a4e23f7f75e2bb34f7866893585b1df44d6a9ac053a435a3a2 lines=629 raw=.dev/evidence/TASK-WF-canaryProbeOfCan-20261226-234156/prompt-1-1-20261226T235011Z-5dbddc13.log>>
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
