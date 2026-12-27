2db03fb333414588efe92c06cb07f4e746170ced
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=85 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T050546Z-fbbf0812.log sha256=fbbf0812d211ea5075f0c38b13d723ef17cd41f5dff4f4ec071ab54ac3d7db1c bytes=10391 lines=85 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=4e1557d23741025e52fc0471d8b8ca06ed62c175c289d54a5c080f8ec3fd1508 lines=15 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T050546Z-fbbf0812.log>>
Global constraints: <<slot elided: name=global_constraints sha256=575f0138db11dee7f7b3b35e4d93364dd9e120b0f6186e66f3e1093efbe0681e lines=13 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T050546Z-fbbf0812.log>>
Start sha: <<slot elided: name=start_sha sha256=cfa96cb34e5ba547840105617a6d540fa8528a84563a76a0d8bef93e45a1a443 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T050546Z-fbbf0812.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=14d493def567018f31a4acf134a31309f5b584a8a7ee5dbe14b1f2892d47d8e8 lines=29 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T050546Z-fbbf0812.log>>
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
