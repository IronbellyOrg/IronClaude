8b6618778ac235bd3cb994fad4acb231cae971ec
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=127 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-1-1-20261227T070726Z-8c0d0f9f.log sha256=8c0d0f9fb0697c3e4737be923e1c41ddb23522701a3011bb259495acc2a67bce bytes=17464 lines=127 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=d26b1928dea0192d77962a7166f57409a9498d1b652a5b1a22518806eafaabab lines=26 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-1-1-20261227T070726Z-8c0d0f9f.log>>
Global constraints: <<slot elided: name=global_constraints sha256=4dd3cebcfbdae292ff8dbb0b62fc657b339d6f305378ba1ab9b3b0d38ff3539d lines=15 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-1-1-20261227T070726Z-8c0d0f9f.log>>
Start sha: <<slot elided: name=start_sha sha256=26cfaaf5368bb49f88ed47cf06842809240abff7ebc2511d03b4c4e62666d24a lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-1-1-20261227T070726Z-8c0d0f9f.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=4d96786918b8f5ca3a507f97cd18745d8b73965765a263232eeaac08571e123b lines=58 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-1-1-20261227T070726Z-8c0d0f9f.log>>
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
