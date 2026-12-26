2a66957922189a5cf65963b03c6debbab3377314
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=444 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T151937Z-5a79348a.log sha256=5a79348a57afaf28e01a1e19d649ef14827317326fe110a9ab4c3525e6ed35ba bytes=30550 lines=444 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=718e08b85203b936c956178824cee365b19abee1699ed6a69cffdaff1d138745 lines=18 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T151937Z-5a79348a.log>>
Global constraints: <<slot elided: name=global_constraints sha256=608bb562384e7131ba73181bfecfcaf187b30fc19dbf3b641a6e5650e52b3e8f lines=19 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T151937Z-5a79348a.log>>
Start sha: <<slot elided: name=start_sha sha256=5be65a0808e80354c79cff305d9b7a1e50ddba50ae8a81a0a3bf8d732e6da31f lines=1 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T151937Z-5a79348a.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=cc7f710256a94987a54dc0e8aa15353f126cfcf259f1d1db21c839201a509e48 lines=378 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T151937Z-5a79348a.log>>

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
