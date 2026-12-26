d4fadf0833463a6fe8cc853ba0f6ea7af6ff5a0d
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=1179 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-2-1-20261226T164247Z-879f6be8.log sha256=879f6be854b8fa0495e64b7c472bf726274d23ca1e1fa6f26b96460fe3b84f6c bytes=98427 lines=1179 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=ac09b4f4705f884e60ffdf6936a51e73cbb66a8ffee0f1063803a0db9cbebbce lines=24 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-2-1-20261226T164247Z-879f6be8.log>>
Global constraints: <<slot elided: name=global_constraints sha256=608bb562384e7131ba73181bfecfcaf187b30fc19dbf3b641a6e5650e52b3e8f lines=19 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-2-1-20261226T164247Z-879f6be8.log>>
Start sha: <<slot elided: name=start_sha sha256=9d1aa7b1b294faba2efa10bad759e9194d33ad70cf9ddfc77d4321cfcb9ba9aa lines=1 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-2-1-20261226T164247Z-879f6be8.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=69ec8cdd835c9b72aa090b21ccb25523a04bb939942d03fe506fe4df6fa6f568 lines=794 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-2-1-20261226T164247Z-879f6be8.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=54094b2002ea770f3040dbdd82de21f7e58585919973bf6d17272bb80c29ba52 lines=291 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-2-1-20261226T164247Z-879f6be8.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=ca8348273d876266f094e8c082c69d9e2b9b1a910451f539465417a46f802955 lines=2 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-2-1-20261226T164247Z-879f6be8.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=30699f515c582d8d5f16154588f73ad7efbbd4516f6708ca5da3a9c196de6174 lines=22 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-2-1-20261226T164247Z-879f6be8.log>>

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
