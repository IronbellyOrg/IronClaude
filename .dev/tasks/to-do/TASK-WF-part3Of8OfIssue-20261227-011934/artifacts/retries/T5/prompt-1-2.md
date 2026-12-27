76370d233255fecb2bb5bb83e84c36e107db0871
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=25 of=140 truncated=no
raw: .dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T021321Z-f47a65bd.log sha256=f47a65bd691d0bbfcdcb50e126517e9c1fd2be044cb6361706cf2aa566652915 bytes=13400 lines=140 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=2e0e4d53b3479a79383c1cbff22ee4f7e45767e788b1cae449ef750c6ddd5a4f lines=11 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T021321Z-f47a65bd.log>>
Global constraints: <<slot elided: name=global_constraints sha256=bf90c095d66ab5b815a3a756cb9eb9824bac28bd7ce553a5e3bd2fd579e99400 lines=16 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T021321Z-f47a65bd.log>>
Start sha: <<slot elided: name=start_sha sha256=9356adba9b3ee9ba9ae4d0c9bc2374daae7269eb996c526b18f0f3b52abcbfee lines=1 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T021321Z-f47a65bd.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=7af9b9d72beab31c9d9b9a43450ea7a459a7bc7860f87632ff9d2a561a065700 lines=73 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T021321Z-f47a65bd.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=e4fa605de8e39371668ee06352d0cc96156bad658bba72f792ea0d0c66338101 lines=12 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T021321Z-f47a65bd.log>>
 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=faf75eeaddd1f0d573a6c34eb20c044aa23cc2d0f854e2c7743b896d9d49810f lines=1 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T021321Z-f47a65bd.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=7d7ac7e400b5407508c1ce5749c472b1282a9ab862be0ce228fbcea24b77252b lines=1 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-2-20261227T021321Z-f47a65bd.log>>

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
