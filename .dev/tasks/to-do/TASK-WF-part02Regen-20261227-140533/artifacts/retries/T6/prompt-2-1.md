eebe6e67a71c8f881ff3e2352ee869fa11c37e88
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=25 of=75 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T223045Z-48bc49fb.log sha256=48bc49fb81675914ebd8db0103ddd46c60680353ba04d53fdd5210a64ae66700 bytes=12371 lines=75 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=3f9bc2f9a48b408e06f70d2c8fb48f646311d4d4b65da56c66f1813ab04994a5 lines=27 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T223045Z-48bc49fb.log>>
Global constraints: <<slot elided: name=global_constraints sha256=5587221259484bffa2ba5ecd6bf259cd7d478520fc1473a7ab2a0834e55f7f59 lines=16 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T223045Z-48bc49fb.log>>
Start sha: <<slot elided: name=start_sha sha256=20d59016eb4fbe1ce406c8f6612360a57dca8f2212afe32eebd71e8412e0401d lines=1 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T223045Z-48bc49fb.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=e21298f9ee9add81d20541b9d062fe432ada771b81e3f0a4590ce9173e27d4b9 lines=2 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T223045Z-48bc49fb.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=d00cb8f537069601d6d51b1b02401fdaec979fc57640c0d36ff650b93c557577 lines=1 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T223045Z-48bc49fb.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=7cbbb9aa6be7dc96e5851d545383aa2fcf05fc970081afc234f75700542137f5 lines=3 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-2-1-20261227T223045Z-48bc49fb.log>>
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
