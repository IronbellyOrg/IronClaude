f33d04d21b954fca12ec1cd5ee46be1446241f88
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=178 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T045656Z-aeb3d5aa.log sha256=aeb3d5aa8862b158014d0074d400ad27697ee5452caca6af3b351881dc318dac bytes=13850 lines=178 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=5cd26a5aa00018a691dd9f43af5c97c6067d486a919e827578938dc3317827eb lines=22 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T045656Z-aeb3d5aa.log>>
Global constraints: <<slot elided: name=global_constraints sha256=575f0138db11dee7f7b3b35e4d93364dd9e120b0f6186e66f3e1093efbe0681e lines=13 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T045656Z-aeb3d5aa.log>>
Start sha: <<slot elided: name=start_sha sha256=d939f9b0ff0f76a9d38660d167d099c7baab48a4d2c82ba85088347c6642b4c6 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T045656Z-aeb3d5aa.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=a5bad7ad7b5b7e13fb3fdb7eeac38af3b88a56812bfc5907bf5ea0c7bc02dda4 lines=115 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T045656Z-aeb3d5aa.log>>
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
