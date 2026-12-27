22723934266c4ed10eca8d9af3388de3292c8803
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=285 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261227T000821Z-b9e48ad3.log sha256=b9e48ad3e4aca4448094c50b516ad931cdd33b3b2440b592684049b0f356b773 bytes=28754 lines=285 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=6e1127c0d92ac81b5b5e2fed392a3eafda3aaa29fc9e2c83e47056c44606ca37 lines=21 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261227T000821Z-b9e48ad3.log>>

Global constraints: <<slot elided: name=global_constraints sha256=c72f1e8ce148f4cba619f7bb9e2b87e0d8de77bd5bc856ff74bf4ba47131bd4d lines=14 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261227T000821Z-b9e48ad3.log>>

Start sha: <<slot elided: name=start_sha sha256=48386996acfe7a155015ff37ca40a9dbf5ca536c734b99f5ad5f159a5f3c7ad9 lines=1 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261227T000821Z-b9e48ad3.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=902606d8bc08cc0913db179bd533a081ad4f9a169634387469d12a37e529be47 lines=219 raw=.dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/prompt-1-1-20261227T000821Z-b9e48ad3.log>>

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
