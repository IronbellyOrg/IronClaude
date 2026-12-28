31349c1290122624057791874f2f36ed1b35d29c
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-2-1-20261227T200645Z-780159be.log sha256=780159be8a563a726d107e9c82aef1ba346b79adf278526e084c20d7864039b2 bytes=5080 lines=36 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e0337b93dee13c66ccc83a384ccbfee9e118c4584f95cd05da24f4918567d17d lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-2-1-20261227T200645Z-780159be.log>>
Global constraints: <<slot elided: name=global_constraints sha256=03ddec6a58bbe90cb720663fc73e1b09df34a5211b193f349cc6353ad03bff25 lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-2-1-20261227T200645Z-780159be.log>>
Start sha: <<slot elided: name=start_sha sha256=8f8f23b2404e562fae9304d065556c482f27bf4edb8935781583655c65632b3c lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-2-1-20261227T200645Z-780159be.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=ef08d3f95c3d5c1537bcb4f5b03d16b40a1be7e4e035b92cf1bb903b8173adaf lines=4 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-2-1-20261227T200645Z-780159be.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=03b1ad4a85523fc09d547b2968f7179fb1cf3e2709433430e47cbea961fdffb6 lines=1 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-2-1-20261227T200645Z-780159be.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=0a11d7398f069ea4804425a3e74b1ab1fed81776017807247cd863818797f43b lines=2 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-2-1-20261227T200645Z-780159be.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=e0a2124764cf7e0cbfbfcf16f2931f1c5fd6f0b1135b7314e28c67c9eb69e1e0 lines=2 raw=.dev/evidence/TASK-WF-part10C3Request-20261227-195541/prompt-2-1-20261227T200645Z-780159be.log>>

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
