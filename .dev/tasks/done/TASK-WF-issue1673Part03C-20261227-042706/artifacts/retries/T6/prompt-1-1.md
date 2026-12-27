a7baf9d8d37e8df237aafa780cf267f8108f31cf
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=153 truncated=no
raw: .dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T053432Z-1eb8e554.log sha256=1eb8e55484f012aa99aaf1c5165396c87cd03a71a00c86fb17c0de42a8f4dc7e bytes=12804 lines=153 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=22c5f7d9c9a44abacece9e2872b952e4f0c33092dc633dac3510de50edc4793c lines=19 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T053432Z-1eb8e554.log>>
Global constraints: <<slot elided: name=global_constraints sha256=22352d0db1f90715faf408c1305adf3febeac9731dbcc3f3021edb3349d2a019 lines=15 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T053432Z-1eb8e554.log>>
Start sha: <<slot elided: name=start_sha sha256=13150a40e0363cdc702734f7ac66e6d3a514b0f1e77ad3e048f6a1f9aae7543c lines=1 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T053432Z-1eb8e554.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=f6a0aa2a0e74ae67ba51fd87772b5a4d0089520bff033c6d733bc789905b006d lines=91 raw=.dev/evidence/TASK-WF-issue1673Part03C-20261227-042706/prompt-1-1-20261227T053432Z-1eb8e554.log>>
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
