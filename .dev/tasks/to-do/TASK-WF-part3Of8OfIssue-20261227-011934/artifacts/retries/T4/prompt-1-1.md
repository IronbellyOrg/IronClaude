1037acbc9dc11be5b387c5dc5a9e381e53da1983
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=148 truncated=no
raw: .dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-1-20261227T020711Z-fa3cb04d.log sha256=fa3cb04d02f827dfccb19102f548c73b3e280ad47fd0554df3a9bb359e63cb3b bytes=15653 lines=148 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=57054e25f8ea092b90bbfd4595499b1b67b41289bace9cdc96ae8b4fe8c7d9de lines=16 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-1-20261227T020711Z-fa3cb04d.log>>
Global constraints: <<slot elided: name=global_constraints sha256=bf90c095d66ab5b815a3a756cb9eb9824bac28bd7ce553a5e3bd2fd579e99400 lines=16 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-1-20261227T020711Z-fa3cb04d.log>>
Start sha: <<slot elided: name=start_sha sha256=2891f242a4ef7a6cd9721a4a879a47202347323097e7e159342446e80db23542 lines=1 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-1-20261227T020711Z-fa3cb04d.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=637361c8d6fde75a306061d1d9adffde6149756a73607d1c3b8bc323e6ef86f6 lines=88 raw=.dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/prompt-1-1-20261227T020711Z-fa3cb04d.log>>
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
