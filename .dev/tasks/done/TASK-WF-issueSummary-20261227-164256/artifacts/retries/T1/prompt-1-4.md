f581af499363b602a6962b4460012033327c13ab
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=194 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-4-20261227T173039Z-1debac26.log sha256=1debac26937f40203ff242836908e852c9915e70f1bd39cf00d46a6e698fcfa1 bytes=11787 lines=194 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=dcd3187197a7518f711a733d165bacd6d810f26e2949bf310cb3209c213ec10d lines=11 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-4-20261227T173039Z-1debac26.log>>
Global constraints: <<slot elided: name=global_constraints sha256=c0b32158dd626339cefe4b3495a3a84992e45df7ff73cd2a508698aba1070eb6 lines=8 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-4-20261227T173039Z-1debac26.log>>
Start sha: <<slot elided: name=start_sha sha256=a265865f9b76d75e4a1cdbece6356bf072ff71d2dd70b3c38dc79c18e89f9575 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-4-20261227T173039Z-1debac26.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=4ad0b553d3f7cb0105adf9eb7abca9448fafd140b96d8ce55beb2f8cfc3a0972 lines=97 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-4-20261227T173039Z-1debac26.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=0be0e7c2ad5d8d9f69ee778fbacbdf14fdaee658180e8f2915a570b92f5f149e lines=50 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-4-20261227T173039Z-1debac26.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=eae309261ea705fc7152dff43cfee34e424fa1ab0fb192abfe46c94034674ef3 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-164256/prompt-1-4-20261227T173039Z-1debac26.log>>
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
