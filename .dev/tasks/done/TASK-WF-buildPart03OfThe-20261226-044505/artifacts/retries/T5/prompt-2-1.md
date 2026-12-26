088e667e8036a0bf3923fe0016bd3f1055236d93
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=557 truncated=no
raw: .dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-1-20261226T062055Z-705593cb.log sha256=705593cb6a871955c9cc240bbc890c8d112c01b5a2aadd9507c799294a3697ce bytes=46445 lines=557 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e72d00a73c6290ca95735cb939efd79948177d7e7be5dc1105ea6126b2e837a0 lines=41 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-1-20261226T062055Z-705593cb.log>>
Global constraints: <<slot elided: name=global_constraints sha256=39c102e147940c83d274e3f309d750f04cf814f87d03239f3b9758785e762e32 lines=19 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-1-20261226T062055Z-705593cb.log>>
Start sha: <<slot elided: name=start_sha sha256=294809ea284e54c4bb5264fe28472eb446fe03edd58ab7010f7be4bb8f8740fe lines=1 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-1-20261226T062055Z-705593cb.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=43e73dce831f8e6a2a08d83423d080b9797e78fe9a169640d8dabe16c79f4219 lines=433 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-1-20261226T062055Z-705593cb.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=e4f0959676084d52239d6d85705001cf251e7cfd87154ee15dcaecba47758207 lines=26 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-1-20261226T062055Z-705593cb.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=a278d40a62c49dcba088e0e42660d033f88f916b601664df536cb9cd36a3eaaa lines=2 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-1-20261226T062055Z-705593cb.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=1a94ee5ef9f2d6e98adf68389aac7bc207d1ea8868dfe639cd99f541be40602d lines=11 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-1-20261226T062055Z-705593cb.log>>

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
