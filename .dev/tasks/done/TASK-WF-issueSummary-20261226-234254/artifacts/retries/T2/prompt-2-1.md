1385234173a6a0741c8309e57c77855ece36aa8c
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=775 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T002417Z-ee8d2259.log sha256=ee8d22591f2b4241fb661dabbefb82a418021f042e69a51d7f89a296a7d9168a bytes=39091 lines=775 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=f6f24d427d86654b1359c1db2a8aa3118cfab2d174c1fffe9f3739ac7eaa5e08 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T002417Z-ee8d2259.log>>
Global constraints: <<slot elided: name=global_constraints sha256=94026bcf6a4b9c94c8cd6aeb9a983b5fa157e13060f851e865a953a25bc6dfd7 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T002417Z-ee8d2259.log>>
Start sha: <<slot elided: name=start_sha sha256=6240cc2fdbe58476948427bc740d2a8417d2ef9c87e5a491946694a513e63a8a lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T002417Z-ee8d2259.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=edf4ddc1b4c23f685803f4d90d541c90df87e3d72cd2a3d3bc245d5603146742 lines=616 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T002417Z-ee8d2259.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=98d55618f2da7611e4d79e17317877ae4c24cd4ca2a4c6ed8ca4269fbc8cfca2 lines=120 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T002417Z-ee8d2259.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=1c0ce6dd11c30f2e22a61746c52ad6ce4e33c3b73936d4f8857d65ae7852bd8f lines=3 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T002417Z-ee8d2259.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=0761a62625a07b145e6d265f87098802465403a3c3044af4c48195f3ffa9333a lines=5 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T002417Z-ee8d2259.log>>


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
