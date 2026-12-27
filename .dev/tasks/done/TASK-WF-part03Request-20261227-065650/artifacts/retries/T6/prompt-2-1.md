f62549f60023bb13fde466989e5ccc67e47d3dfa
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=51 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-2-1-20261227T083339Z-371ca67e.log sha256=371ca67e1dc4123cd597b750e8a1ab2709741cf3ddc9854a4dbb720bbde71fc1 bytes=9104 lines=51 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=1d0bbc3871f7f54a93999d3cbc81d63d3609e02b2bb0bf7ff895ec6f958c2fee lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-2-1-20261227T083339Z-371ca67e.log>>
Global constraints: <<slot elided: name=global_constraints sha256=205d23e2a03d2b9bf3f6f131399d0f035eaa97f30d2492359182aba6e9388818 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-2-1-20261227T083339Z-371ca67e.log>>
Start sha: <<slot elided: name=start_sha sha256=d59cda4d7fd8ed9e89c85bbfa1952b61c5f82bc72f06e12de149f274afe8566f lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-2-1-20261227T083339Z-371ca67e.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=1aceef40ad220b5d404bae3e1190fd2369febd6746aafb4235d69dbfd360d6a7 lines=6 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-2-1-20261227T083339Z-371ca67e.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=6d53aaf48b2806c5d4f3d6fd316e2b0ec7c6d1e1e62485bb3be29058bcafbe25 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-2-1-20261227T083339Z-371ca67e.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=22101c01edf7cd4b4a709b85b4d8a393ae5c666b23c270e97457dd40419972ca lines=4 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-2-1-20261227T083339Z-371ca67e.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=58677c3f57a6848112566a4acae449089f98a4de3e8b5c47346562b94ef5ae2e lines=13 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-2-1-20261227T083339Z-371ca67e.log>>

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
