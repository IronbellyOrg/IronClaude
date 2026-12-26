f71b12df9008ca3980aaaa828abfd2fc24708d7d
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=25 of=86 truncated=no
raw: .dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-2-1-20261226T224408Z-8dd0fd57.log sha256=8dd0fd5748d0ce9b2e118cb306b3d44d14f15d5bedbf72db9145f2fbe0e7b152 bytes=13575 lines=86 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=a6d34c7a229c9d552d6828356ff2ee3b492b0cd986b949da57b0a716e763a7ee lines=1 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-2-1-20261226T224408Z-8dd0fd57.log>>
Global constraints: <<slot elided: name=global_constraints sha256=faefea41d5bb6a09e085e901b640cb118aa71097c58bd1f8c57fc22541083e5c lines=1 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-2-1-20261226T224408Z-8dd0fd57.log>>
Start sha: <<slot elided: name=start_sha sha256=17bf2b8a7dafc10089173a64dcde25b56350350a2c0aa17980a80482bd859171 lines=1 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-2-1-20261226T224408Z-8dd0fd57.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=3e9c82b4d59e9169850f4266549f4f03b1a3b42e725456a82096cf90eb1be51e lines=42 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-2-1-20261226T224408Z-8dd0fd57.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=e169017775e347410b8a7b5c5c51171619b692257de98fa142571ce6f744e498 lines=13 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-2-1-20261226T224408Z-8dd0fd57.log>>
 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=cb8c7829e242c75d84c5131d0f639ba363f145f4a6015758b3d23a2baccf637f lines=2 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-2-1-20261226T224408Z-8dd0fd57.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=cb615399a54739cdf60f8f1c99326927f8c2b83329ad526ca903935fb67fb5ed lines=1 raw=.dev/evidence/TASK-WF-amendTheFrozenPl-20261226-223033/prompt-2-1-20261226T224408Z-8dd0fd57.log>>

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
