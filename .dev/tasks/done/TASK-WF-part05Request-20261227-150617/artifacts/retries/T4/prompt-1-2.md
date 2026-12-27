9593930b07bba24d9d2ea57a7f6ecf07d78ac211
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=40 truncated=no
raw: .dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T153416Z-5221cb46.log sha256=5221cb4642d6fd194785bf284377341427d638b3aed0bf591a3a2b1857a68eb2 bytes=6272 lines=40 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=88cd27afe32c9b6f1a93b4ced924d6b22d5962a4b9853b433789a6a0928a864f lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T153416Z-5221cb46.log>>
Global constraints: <<slot elided: name=global_constraints sha256=03ddec6a58bbe90cb720663fc73e1b09df34a5211b193f349cc6353ad03bff25 lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T153416Z-5221cb46.log>>
Start sha: <<slot elided: name=start_sha sha256=be125f33607bf12ad3b96ee75e88ae7669737c034af9f4587385986ded7dfaf9 lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T153416Z-5221cb46.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=d27e2d4df40df0229803cb8cc3c3a6d3abfe236096f01a8bd09d998ea1ab4d31 lines=6 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T153416Z-5221cb46.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=5b296a95aab4dadfc636c094849a39ed0c67c1dcd367c68b5334a16bf452fcf9 lines=1 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T153416Z-5221cb46.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=097bc383d6fea8ed3178d7603641a191a5f1fcf798e0e8847d5a11ab6e00e74e lines=3 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T153416Z-5221cb46.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=818716e807593a6330da857f06a6a8ea6bcee59c041fa80bae9c8b68d67bd138 lines=3 raw=.dev/evidence/TASK-WF-part05Request-20261227-150617/prompt-1-2-20261227T153416Z-5221cb46.log>>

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
