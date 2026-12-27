6a7c3b37998feb5bf25dac614e00796884be83f3
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=32 of=434 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261227T000049Z-645087a3.log sha256=645087a39b93784f67ad5092855af705be3708028cd17bf01aee6ec424f15cc4 bytes=30792 lines=434 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7a3fc43a9d7b5720e503c2ec7e73a6b269b0cabd84090ae226d8b4bd30f5b199 lines=32 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261227T000049Z-645087a3.log>>

Global constraints: <<slot elided: name=global_constraints sha256=c72f1e8ce148f4cba619f7bb9e2b87e0d8de77bd5bc856ff74bf4ba47131bd4d lines=14 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261227T000049Z-645087a3.log>>

Start sha: <<slot elided: name=start_sha sha256=67eac55e11f3d35858d71b238ae8b286f3351cf617dd05695aa95ea9944dd89e lines=1 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261227T000049Z-645087a3.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=531fabb34e3de1e8c6ae088e52c64a931b5e255730a13321c6a6a97568528e1b lines=355 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261227T000049Z-645087a3.log>>
 
 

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
