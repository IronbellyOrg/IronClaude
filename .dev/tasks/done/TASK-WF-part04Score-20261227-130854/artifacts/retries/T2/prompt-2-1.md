8d1f6c2cec5201ea18a595357c5cd06615d20ca5
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132046Z-4dd4cb45.log sha256=4dd4cb45fa8e9e2039e49a18899d0223df17fb995aac79e5ccf5a4e327c1131e bytes=4841 lines=36 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=b4acafe53095d132a25971faa8b5376329b25546c620c55e466406ba4ee3996d lines=1 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132046Z-4dd4cb45.log>>
Global constraints: <<slot elided: name=global_constraints sha256=6d6c3fa9763e239fa2867795ae863952bfa15747d1f6c4ccd8533ae3acd07311 lines=1 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132046Z-4dd4cb45.log>>
Start sha: <<slot elided: name=start_sha sha256=e16c8e95cb1f5cd15fae1a04b720aca3f1810ecefbc6214ec2de5eb1fb6d3d4c lines=1 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132046Z-4dd4cb45.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=fd0e01ae6e3e3256a7672b892724b5b83f34ac0b5354d481d52a7af763923aab lines=4 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132046Z-4dd4cb45.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=8878e84e809a0edfcf09e9683c17a8f586257b8d952534bb1a6b95998458a6a7 lines=1 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132046Z-4dd4cb45.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=f3b6b64e8d51a2d43d27632abe7f9607a5f60b31dd1b47e20dbe3c0b6c6cc369 lines=2 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132046Z-4dd4cb45.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=f18abab2a54df3299cf7a66c48661aabce9d33253a31a36df325adb7592776b6 lines=2 raw=.dev/evidence/TASK-WF-part04Score-20261227-130854/prompt-2-1-20261227T132046Z-4dd4cb45.log>>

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
