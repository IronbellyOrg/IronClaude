369fefedc2d1736bc54530fa82d80e1423dafc2f
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=592 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095840Z-239e3c6e.log sha256=239e3c6ec5eeffad714e528dd43e7c67c6f0628a253960bb35cb13258b77bc5c bytes=41803 lines=592 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e909dfe4505c89f2cb2a7470d809b463cd4aaea5ad4375d8ead5e333b0678d5f lines=35 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095840Z-239e3c6e.log>>

Global constraints: <<slot elided: name=global_constraints sha256=24f8a579833a664c882e8f4282ce8a5d0a9e2dd5474540d0ca4a2595e3869046 lines=20 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095840Z-239e3c6e.log>>

Start sha: <<slot elided: name=start_sha sha256=f296a5130b22052fee20d6d6d23089bd2e1afb0d8c6dbfeeb7a328a8b59600c4 lines=1 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095840Z-239e3c6e.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=0e9c109049be100f7985e14d6a089c04074e311ed1858b8b49ba5fd73c3d2c06 lines=433 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095840Z-239e3c6e.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=d150d6c01c42ede7e3f14068b69dd3940d6ccebc9b092a7ed798c921fda8527d lines=71 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095840Z-239e3c6e.log>>
 
 

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=f30ee8dbc53a568351e270813a6bca426b14ad623590b81bef3105e2b5b41f83 lines=1 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095840Z-239e3c6e.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=c76a0c45d8025bd748a55a1f93bd29057f3552bd1838887f7075b818b39222f2 lines=1 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095840Z-239e3c6e.log>>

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
