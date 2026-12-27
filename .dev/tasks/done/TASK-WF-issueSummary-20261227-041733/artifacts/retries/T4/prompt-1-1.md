f8ef5ce70309a7310443c3aee4fdf3c91670ed27
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=53 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-041733/prompt-1-1-20261227T042825Z-f4801acb.log sha256=f4801acb67ab8dac349a8ec8134c44838f21768f94bfa3ba251a2b70652b66e1 bytes=6590 lines=53 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=d3463778beb65fc7681fd3e9195cf2b3058d9e20c4b34c97739c0dd934796366 lines=13 raw=.dev/evidence/TASK-WF-issueSummary-20261227-041733/prompt-1-1-20261227T042825Z-f4801acb.log>>
Global constraints: <<slot elided: name=global_constraints sha256=ec550afe4d1ca3eb19ab4c50f2e55c1b2917007cfe9578cc1ad8f4b3a6169f79 lines=8 raw=.dev/evidence/TASK-WF-issueSummary-20261227-041733/prompt-1-1-20261227T042825Z-f4801acb.log>>
Start sha: <<slot elided: name=start_sha sha256=61eb2093b6078ac37ae9f60ccc039ae791c96157d5658597239e0cbdba530e84 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-041733/prompt-1-1-20261227T042825Z-f4801acb.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=8da3e0c7fd1624af3bfac437a1095384691eb0d2d536065cad8af928d761bafc lines=4 raw=.dev/evidence/TASK-WF-issueSummary-20261227-041733/prompt-1-1-20261227T042825Z-f4801acb.log>>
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
