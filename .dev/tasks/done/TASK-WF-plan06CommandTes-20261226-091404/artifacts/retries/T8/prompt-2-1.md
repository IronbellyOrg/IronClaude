a3092e85e63d7a1f77cdc91717fe962eb146a77e
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=29 of=820 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T100530Z-7ff630d4.log sha256=7ff630d46a79155c16986a2173973ae85539f7ebc2a7898ad70238132b87d9ad bytes=69332 lines=820 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=fc07a40af1b514e2977fcc5627e8eef3d48484f4c6f79799ff21a89fbf8d90e2 lines=30 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T100530Z-7ff630d4.log>>

Global constraints: <<slot elided: name=global_constraints sha256=24f8a579833a664c882e8f4282ce8a5d0a9e2dd5474540d0ca4a2595e3869046 lines=20 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T100530Z-7ff630d4.log>>

Start sha: <<slot elided: name=start_sha sha256=ade00fa150204a17e63a6d0247cb8265ce3b1899f1f3a2c86bdddd6cde56ebfd lines=1 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T100530Z-7ff630d4.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=487afa0d057fde3ab6c0cc10515298eeb266ac9ed651cfd5bdb22d94d082fb5a lines=600 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T100530Z-7ff630d4.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=678ce8127acd82801ae38c28a691da445f906f382591fa67a014c6455976a8d4 lines=135 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T100530Z-7ff630d4.log>>
 

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=591ddf80dc1043b7237b7805c9b9b00b5341960abae9f7415a554fe82aad9ed5 lines=4 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T100530Z-7ff630d4.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=61ad91df016bbce2b5d48cb0834c6a3d29c81245d3751a40385a5195fadacf40 lines=1 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T100530Z-7ff630d4.log>>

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
