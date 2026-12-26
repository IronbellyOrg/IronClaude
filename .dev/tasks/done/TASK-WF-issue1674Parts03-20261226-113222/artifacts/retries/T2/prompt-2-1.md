19e570931607ed59b3b010db8a756a50e907b89b
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=1432 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T121447Z-1ec23143.log sha256=1ec23143dd57ea639f2b9e21b476b7db200cd1c46dace164d91a9ad7a840e64b bytes=85523 lines=1432 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=5f46bd8cea3edf945c3b09bb93e70877cb3999ab431ee5b3ec9413a0c2cdcfbd lines=27 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T121447Z-1ec23143.log>>

Global constraints: <<slot elided: name=global_constraints sha256=fcf16ecc7c1c9cb48c9b76b3925ece1e82e9c81810e8b09d3488591ce175a26b lines=17 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T121447Z-1ec23143.log>>

Start sha: <<slot elided: name=start_sha sha256=fc81cdfd89e6a774f4d8832e8ffd755ed549d6a704f95cba0af2ec2643aa48b1 lines=1 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T121447Z-1ec23143.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=beeb2bf795b2a94f20c7e438fbff1dc6c444f32fedbf3e495f48abf54316024a lines=784 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T121447Z-1ec23143.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=9a5071754c018c21fa02e0a8423481904ddaf90960e80b4558df96f1b453ef36 lines=566 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T121447Z-1ec23143.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=2fa8c340dce1732efcce405e5ac87a46b25328f4502d51bd6a50271618449a65 lines=3 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T121447Z-1ec23143.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=61b4e84756c07704fee271d14cfed9992bc443001410cb35ff7eab22ac859a82 lines=4 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-2-1-20261226T121447Z-1ec23143.log>>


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
