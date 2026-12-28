31150b91d96b08fb9a05ccd7573f38d9dbb4cf63
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=31 truncated=no
raw: .dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-2-20261227T221925Z-81189e10.log sha256=81189e10417ad5e4d0012a03c90ac1688fa82e2d19619de5ed7bafc983e7be3a bytes=4634 lines=31 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7c5306832a8ff42940e69907e43b2cc216d7cfb73f2a33a8cbe5462f523f2040 lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-2-20261227T221925Z-81189e10.log>>
Global constraints: <<slot elided: name=global_constraints sha256=f7d1340f1dfa220cd4295ad276e4204cc78996b27b78d0cdb7e37047ab524beb lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-2-20261227T221925Z-81189e10.log>>
Start sha: <<slot elided: name=start_sha sha256=3801be82d8150b1af627e71f893d97ae0942173bd12fbd8cac705a20d1d7bd73 lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-2-20261227T221925Z-81189e10.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=e83feee770d5ba8378149fb2548e7dd9bac79c4ea92f433e558220fcc5bc315e lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-2-20261227T221925Z-81189e10.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=0457513bca1a4a4a4bfe85417bc204d8ea6be16729238ffa019d447e47bdaf64 lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-2-20261227T221925Z-81189e10.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=420220e1ab4ebb450e85cc9c6feaccc256d8f9b0689cf5b7ea6ee9e5aad8f8cb lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-2-20261227T221925Z-81189e10.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=b4f265a38584591f342fb135729c642b0290a68df763a11ae76a06947900480a lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-1-2-20261227T221925Z-81189e10.log>>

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
