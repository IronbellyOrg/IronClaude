b3d773479cd620741f188343c41f4fdf49f7c246
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=1290 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-061022/prompt-1-1-20261227T062238Z-63028537.log sha256=630285371c0bfe9aabdc1d4209e5e4210b20c468d1b0a7a8790f7102a606cb13 bytes=55984 lines=1290 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=06225bdcb67f5a949f41c18f7a070fdff42cd0e48d25efd7518c13141f0f34f8 lines=31 raw=.dev/evidence/TASK-WF-issue1667Judge-20261227-061022/prompt-1-1-20261227T062238Z-63028537.log>>
Global constraints: <<slot elided: name=global_constraints sha256=30a468170284038a4f986b64becd2f6ac611f5f5921a462c58b64f82d5dd9eb5 lines=15 raw=.dev/evidence/TASK-WF-issue1667Judge-20261227-061022/prompt-1-1-20261227T062238Z-63028537.log>>
Start sha: <<slot elided: name=start_sha sha256=e0c34af891b213117f4ffa6b77d81b75a3b4a5132330e4cb7d2242dff6136d6d lines=1 raw=.dev/evidence/TASK-WF-issue1667Judge-20261227-061022/prompt-1-1-20261227T062238Z-63028537.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=b7abd06f69945e9bc5981a342cfb907de64351e2796be534144054562b7cd259 lines=1215 raw=.dev/evidence/TASK-WF-issue1667Judge-20261227-061022/prompt-1-1-20261227T062238Z-63028537.log>>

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
