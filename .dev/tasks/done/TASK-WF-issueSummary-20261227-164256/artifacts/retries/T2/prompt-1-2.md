7ca26e2f3854966913146fcc46f9440817110011
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=176 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173040Z-2177a481.log sha256=2177a481b61ad80d65c31332aa3496923f18ed8a6eb646246da4c9246c4af245 bytes=11805 lines=176 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=93eaec9957e2166c5ee5c42ad289c3beb6d9a6c31d884a7bea3b50d889c92e65 lines=13 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173040Z-2177a481.log>>
Global constraints: <<slot elided: name=global_constraints sha256=c0b32158dd626339cefe4b3495a3a84992e45df7ff73cd2a508698aba1070eb6 lines=8 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173040Z-2177a481.log>>
Start sha: <<slot elided: name=start_sha sha256=fa9e6a65af7bd5a9cfbe86af2abda9ab8e18198dab61f9623c62f912f5610820 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173040Z-2177a481.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=b737d3f55c37fe89987559dbaca9a81832074d4db027314e0dc27d87598bf52c lines=126 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173040Z-2177a481.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=4e262c57696f59ce323d5c854e2480d7841c3f1ca2cfffbe7473d29700385fdc lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173040Z-2177a481.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=37c13861bdb56e7ba2039d90ade2867266ac8a4b3f9c8c1b11d42ac75d5eaec2 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-2-20261227T173040Z-2177a481.log>>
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
