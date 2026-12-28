f9ae9e196adfee6b0f452b7f5476837ecc2798c3
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=77 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T213147Z-b9d5c5eb.log sha256=b9d5c5ebc1268547960c08ffeba2a9b48de9cda4049a0636f84ddf7125985ead bytes=15644 lines=77 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=b16f17413ee846f4f50350cb72eec3c2e127eee862b233f47e4e9cffd34d8f21 lines=29 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T213147Z-b9d5c5eb.log>>
Global constraints: <<slot elided: name=global_constraints sha256=5587221259484bffa2ba5ecd6bf259cd7d478520fc1473a7ab2a0834e55f7f59 lines=16 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T213147Z-b9d5c5eb.log>>
Start sha: <<slot elided: name=start_sha sha256=bb43100619fe3abf93f50c35d25a517690392c515757d20f0d002c9a4e37a9ff lines=1 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T213147Z-b9d5c5eb.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=a8b4671619be427c149bef85ab35d8a4275dcaaf9e92a4eb5c7a9ab7b4ed68ca lines=2 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T213147Z-b9d5c5eb.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=c36b3ff2cb77c1cb7bb8c70c818b79f5f960f2ee6248dcd51899558bce6abddc lines=1 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T213147Z-b9d5c5eb.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=9ff8e18ab79ffcbf05c9adaa6d61a817013b351d1ecf00b505170d1174d7bef6 lines=3 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T213147Z-b9d5c5eb.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=86436497bb66e1fa9c66e8f9ba4eb8a23022d774c0135c2f3a19898046afc1d8 lines=1 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T213147Z-b9d5c5eb.log>>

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
