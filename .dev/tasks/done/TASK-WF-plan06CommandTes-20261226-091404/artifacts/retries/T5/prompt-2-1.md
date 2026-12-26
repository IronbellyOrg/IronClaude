fcba8f39a57e590a852229d52903ca9cf5273ae6
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=655 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095011Z-98aad3a6.log sha256=98aad3a69998e9073bf15873697c07c221a56b697fffe8d24af6e59574d83c88 bytes=39916 lines=655 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=ddb8beb80aea4d4694f4aed1c24f993a2d77358a0823f1e803174a769fa280bd lines=22 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095011Z-98aad3a6.log>>

Global constraints: <<slot elided: name=global_constraints sha256=24f8a579833a664c882e8f4282ce8a5d0a9e2dd5474540d0ca4a2595e3869046 lines=20 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095011Z-98aad3a6.log>>

Start sha: <<slot elided: name=start_sha sha256=d5766989fa9af4ba496ece5e11939bab64537d8effd01254665502bbc985452c lines=1 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095011Z-98aad3a6.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=fc4f55de9ef9b214da15888da2e09e8523afaa990ab12891a03804652fdfb128 lines=509 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095011Z-98aad3a6.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=20663de57b6f031f2e2629be68cf0b2f2ee794b2e466a65330cc1617556d3de7 lines=73 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095011Z-98aad3a6.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=04aebba087894b2e592015cb2575ebb080408ba162e5ed46523146e72d20111d lines=1 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095011Z-98aad3a6.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=a2fc9f501284f75797e6b67ea9e233f881049148c34ce7e8e3176d04c4b4614e lines=1 raw=.dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/prompt-2-1-20261226T095011Z-98aad3a6.log>>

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
