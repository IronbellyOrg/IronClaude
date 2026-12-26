284a2e23be5f049bc18e3f2399cf94408ece9302
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=1348 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-3-1-20261226T125357Z-e75d6211.log sha256=e75d6211e3650bc0f5b5390d90a6a3508fed7ce631590f36c7423e4fdccc2418 bytes=87353 lines=1348 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=99cbd29e0794511b3b3f6e413e87edb21c5c113d2815c6f969461dab2ce39f5c lines=36 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-3-1-20261226T125357Z-e75d6211.log>>

Global constraints: <<slot elided: name=global_constraints sha256=fcf16ecc7c1c9cb48c9b76b3925ece1e82e9c81810e8b09d3488591ce175a26b lines=17 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-3-1-20261226T125357Z-e75d6211.log>>

Start sha: <<slot elided: name=start_sha sha256=74941b94cd0f996f21555399a53afcbd3975a4116d591a7eb235866d5696c6b6 lines=1 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-3-1-20261226T125357Z-e75d6211.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=29e033a5fa7d8a0d89e1b12ef6a61e598d0beb2de40e4ffda200a0ecd30a0896 lines=1262 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-3-1-20261226T125357Z-e75d6211.log>>

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=39dc26b66a289bf021395a424cd805acbf237d23a5c4488b5a762c4fc8c1ceb3 lines=2 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-3-1-20261226T125357Z-e75d6211.log>>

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
