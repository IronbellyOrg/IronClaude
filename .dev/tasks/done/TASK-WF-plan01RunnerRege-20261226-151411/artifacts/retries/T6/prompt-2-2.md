5ca4f660b51470fef26a28191a8956223c638c71
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=411 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-2-20261226T160230Z-a8298302.log sha256=a8298302377a87bd98118737b6a3132e02cdd384687ff75efdf8d3e819f7225b bytes=30205 lines=411 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=c37bdbb1ae5b399054289515a02be8bac7943a06945f6cd07e3f51d4f4342d64 lines=12 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-2-20261226T160230Z-a8298302.log>>
Global constraints: <<slot elided: name=global_constraints sha256=aaedbdea3969ebb11c738e5d6bc6b9882c990a2bb5442912cfbd493be765046d lines=15 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-2-20261226T160230Z-a8298302.log>>
Start sha: <<slot elided: name=start_sha sha256=f7716eba6cdd132b092584b076c1a4fbc8abfc75034751046c3da89d0e236a34 lines=1 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-2-20261226T160230Z-a8298302.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=5680425275ad22cec2a0042ec3e6c7f076e058e0ed01ddcbe09d4c1664056b34 lines=259 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-2-20261226T160230Z-a8298302.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=370d4ab401b3804d0292acded1a17714adc7cc23e8f2fc92d6be1051a7e79df2 lines=66 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-2-20261226T160230Z-a8298302.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=24b2c39c2b51f8c14e3078faf171abf67656b561818e11db73522bab52a8bce6 lines=4 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-2-20261226T160230Z-a8298302.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=425693a8e63bb64a8e18764af2de4ac22de1df8d66ffa64abc3e4868b4c6c96c lines=30 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-2-20261226T160230Z-a8298302.log>>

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
