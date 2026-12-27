e8e09d4c22d432dd4ca5ebe8459f0189f1de04e5
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=318 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T070205Z-c8febdbe.log sha256=c8febdbe23cf373f76b04fd7ec79460c5b39d81653186764ae590a64381616a3 bytes=34825 lines=318 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=85be82b577fe7d06ef8a73701d0b45433bbb64d680916f0dbee7bb266b15eb47 lines=25 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T070205Z-c8febdbe.log>>

Global constraints: <<slot elided: name=global_constraints sha256=44b37209fc94a0b7e1d9ce9aabfeffb5554c103f7a4d2b31b4ce27b989f794a8 lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T070205Z-c8febdbe.log>>

Start sha: <<slot elided: name=start_sha sha256=e8c6dd6e866551600d57c65cd3e8d9bde2aefadc3c387bb2d7b45411fd99ce9b lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T070205Z-c8febdbe.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=1c7c8779811b018b63fb7384b03509637fdf27d254b269971fe345d4490771ca lines=243 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-1-1-20261227T070205Z-c8febdbe.log>>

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
