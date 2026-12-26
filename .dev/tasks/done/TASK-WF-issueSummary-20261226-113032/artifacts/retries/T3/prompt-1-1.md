d90c920e9f38041acbc753bf668b7b20b7fc9494
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=31 of=146 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-113032/prompt-1-1-20261226T121209Z-943af167.log sha256=943af1676c9296198d40ff5badbec3e388d38c25c6c4b0581a8aaa1795fa5125 bytes=11972 lines=146 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=1ea040ebd9254c3e5ba02bf06e7dacc55418f5e380209724da6ff5c5e59705c4 lines=21 raw=.dev/evidence/TASK-WF-issueSummary-20261226-113032/prompt-1-1-20261226T121209Z-943af167.log>>

Global constraints: <<slot elided: name=global_constraints sha256=1576cb048584608c5df8d2307d73c4afe4d1bc08a9fb04174c2ae37b5950380e lines=10 raw=.dev/evidence/TASK-WF-issueSummary-20261226-113032/prompt-1-1-20261226T121209Z-943af167.log>>

Start sha: <<slot elided: name=start_sha sha256=163c4bd7d1cea803ca05525724c3a3a5fea782f9fb1dfe9151f0a59048374f43 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-113032/prompt-1-1-20261226T121209Z-943af167.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=8c6adc8c0bf0bed21af4da80f58d21d0461fc401c8a14736379200fe3b5d8374 lines=83 raw=.dev/evidence/TASK-WF-issueSummary-20261226-113032/prompt-1-1-20261226T121209Z-943af167.log>>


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
