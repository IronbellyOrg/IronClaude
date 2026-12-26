11ea541c380b69c5afcac70c28c69599f499bd4a
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=376 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-1-20261226T172338Z-66c5b4a1.log sha256=66c5b4a1633fcde35ed73625946611b016a7d950a1282b9b685520cc2904138d bytes=38502 lines=376 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=03d18dc0440a3680a5320c0ba81869238e06ba5f9a177bbed7c12fd050492e26 lines=22 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-1-20261226T172338Z-66c5b4a1.log>>
Global constraints: <<slot elided: name=global_constraints sha256=aaedbdea3969ebb11c738e5d6bc6b9882c990a2bb5442912cfbd493be765046d lines=15 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-1-20261226T172338Z-66c5b4a1.log>>
Start sha: <<slot elided: name=start_sha sha256=75dba834c2bb21be316c0e09cde40125f86460d2816a1eb73f12ffbd2bec907b lines=1 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-1-20261226T172338Z-66c5b4a1.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=f0c3d77c2cf8f3e0170c3c0a04f1dd0af5b98c9774e46f10ad655e541eacae69 lines=202 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-1-20261226T172338Z-66c5b4a1.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=24e0cdbd623b1a7c6ba08876cfb959364a03c646c3fb583f02a7e250a2739f0f lines=103 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-1-20261226T172338Z-66c5b4a1.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=9d93d7b377f15cd21cf5d4f9d58397db875bc45b030e2dc188a1cbf4d8c292fa lines=2 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-1-20261226T172338Z-66c5b4a1.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=107415a9df2bdd40084251d33ec2cecd21daa4f7d1de11c8b467914c440a254e lines=7 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-2-1-20261226T172338Z-66c5b4a1.log>>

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
