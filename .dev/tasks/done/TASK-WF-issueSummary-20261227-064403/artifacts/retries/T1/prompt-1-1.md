57d2ab9a2505aaf02c33b47982fbc772ad652c01
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=128 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-1-1-20261227T070117Z-85d6de5f.log sha256=85d6de5f63753834398fa1be8b968be914f1bdd87c0301b44d52c2da156bece6 bytes=15221 lines=128 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=12658ca380738a01bce18714b644d52b97e334fc63d527358ccb90a5b1031675 lines=14 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-1-1-20261227T070117Z-85d6de5f.log>>
Global constraints: <<slot elided: name=global_constraints sha256=4dd3cebcfbdae292ff8dbb0b62fc657b339d6f305378ba1ab9b3b0d38ff3539d lines=15 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-1-1-20261227T070117Z-85d6de5f.log>>
Start sha: <<slot elided: name=start_sha sha256=9755ceb03d82a381a1b8e0c40c8960eb53da6e0465ed988a2b4d912ce285798a lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-1-1-20261227T070117Z-85d6de5f.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=ca03398ca5b9cd819e90b76262e00890a1272891eca06d4b5af4de97a048b676 lines=71 raw=.dev/evidence/TASK-WF-issueSummary-20261227-064403/prompt-1-1-20261227T070117Z-85d6de5f.log>>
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
