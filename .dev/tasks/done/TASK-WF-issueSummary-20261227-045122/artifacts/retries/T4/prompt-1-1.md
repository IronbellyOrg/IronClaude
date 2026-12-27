98fd51c3ddc71f9f667f5fbc4d94b7cae4c3445d
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=517 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T051057Z-cacdb693.log sha256=cacdb693643e97df9298d776c2f12be61546e713396243d7e991a6089738faa2 bytes=34131 lines=517 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=0fb89b74ea2a419f69ba4a2fef53e1e099e409c938184356bfb6b4a03ad4e68a lines=23 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T051057Z-cacdb693.log>>
Global constraints: <<slot elided: name=global_constraints sha256=575f0138db11dee7f7b3b35e4d93364dd9e120b0f6186e66f3e1093efbe0681e lines=13 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T051057Z-cacdb693.log>>
Start sha: <<slot elided: name=start_sha sha256=c90616a44b156c92830f31642075173afc041c89afca6cc4b17aeef0a2648306 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T051057Z-cacdb693.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=7bfa438f49289f7053dbd5ad6ef6d3a592cf3b69a93d82cad2876330434bb760 lines=453 raw=.dev/evidence/TASK-WF-issueSummary-20261227-045122/prompt-1-1-20261227T051057Z-cacdb693.log>>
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
