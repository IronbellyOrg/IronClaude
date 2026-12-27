ccdfb7e7d627eb3c8b6f9a4d847e97155151c39c
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=48 truncated=no
raw: .dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-1-20261227T110848Z-3db452fe.log sha256=3db452fe0fc84e08cc3261bb8aed84ac983cbae6a6800df0e5cfeefb48da6cea bytes=6930 lines=48 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=6da89cd09e2f094345303f20623342a59f6a986792dc1745f81af81fb6d134e9 lines=13 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-1-20261227T110848Z-3db452fe.log>>
Global constraints: <<slot elided: name=global_constraints sha256=8c2fb56532d5229ff6a167f2d1a7de8773864bd0b5e3998a9ec7b2ff407b7898 lines=5 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-1-20261227T110848Z-3db452fe.log>>
Start sha: <<slot elided: name=start_sha sha256=a3daf324969d9d5e0242b48e1a23f09d5689fe453659764f6e926d82cbe54714 lines=1 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-1-20261227T110848Z-3db452fe.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=9c103ab5c0ae797da0b1341a1b0e53da14d9cfe08da41e4359976f4ac92e000e lines=1 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-1-20261227T110848Z-3db452fe.log>>
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=ce9be06b4b98fbec673a7be3d1b3719c19c793580ea438c963690df4c6f4ddb3 lines=2 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-1-20261227T110848Z-3db452fe.log>>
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
