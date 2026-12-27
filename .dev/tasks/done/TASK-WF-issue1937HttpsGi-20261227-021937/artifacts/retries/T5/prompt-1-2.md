dd104b1e2880cd329e99636826ccb6abee1c5781
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=440 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T041743Z-8011c5a6.log sha256=8011c5a694708a47518218c6c26aedbc6edfd93cfa817e0810de44163f4f70b2 bytes=106068 lines=440 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=cd16104a18ab4d86132911f24c128543c7a277f16707d99e7c4ac666940abe4e lines=32 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T041743Z-8011c5a6.log>>
Global constraints: <<slot elided: name=global_constraints sha256=bbf5dec5f01b01eb19d4bdb3ca1b4231e7b648ce85ba88a74bc5546f3f4be1a6 lines=20 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T041743Z-8011c5a6.log>>
Start sha: <<slot elided: name=start_sha sha256=0c6b324e780314518dd1f57d68973520daa1c1fa9220d65482ee275624635a3c lines=1 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T041743Z-8011c5a6.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=b06dafd3465e79b704900ed701179527671057ca6219007088fb23a48d636c7c lines=310 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T041743Z-8011c5a6.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=ae28eccd9364fbc7c3a1c7959b87fa8881310a8a312b10a37a023e547f10e904 lines=45 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T041743Z-8011c5a6.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=89baea39c3026a123453368b26f9815027719e652086860a2f41a28b8f48efae lines=2 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T041743Z-8011c5a6.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=38f6854c2d2a1678b96ed54e5e1b2c78ecc2afc4891127033b8d3f61d44bd076 lines=4 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-2-20261227T041743Z-8011c5a6.log>>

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
