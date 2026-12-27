f581af499363b602a6962b4460012033327c13ab
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=236 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-5-20261227T173039Z-62f4f960.log sha256=62f4f960d41169a9d8c4b96ab4d6e714c6e3f7b73b1a2304458558cd4d5f8d87 bytes=14317 lines=236 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=dcd3187197a7518f711a733d165bacd6d810f26e2949bf310cb3209c213ec10d lines=11 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-5-20261227T173039Z-62f4f960.log>>
Global constraints: <<slot elided: name=global_constraints sha256=c0b32158dd626339cefe4b3495a3a84992e45df7ff73cd2a508698aba1070eb6 lines=8 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-5-20261227T173039Z-62f4f960.log>>
Start sha: <<slot elided: name=start_sha sha256=a265865f9b76d75e4a1cdbece6356bf072ff71d2dd70b3c38dc79c18e89f9575 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-5-20261227T173039Z-62f4f960.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=5ec4d87d44194206f8213931a1398543e7c9406638e7b40c8d6bb313685a82ab lines=112 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-5-20261227T173039Z-62f4f960.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=cb0aad7a0412d4955bf53e5046e339fce06d8c6f5b7f4c47c4a1968392ac2ee7 lines=75 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-5-20261227T173039Z-62f4f960.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=66e60b394bfa72c62e66c129336e55d9bd690ebe9b7034f06a272b151215d0ac lines=3 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-5-20261227T173039Z-62f4f960.log>>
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
