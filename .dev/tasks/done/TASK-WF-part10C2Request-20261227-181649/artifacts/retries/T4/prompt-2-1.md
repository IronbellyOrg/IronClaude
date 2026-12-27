a5c37df2c2d1d85a2303dbe85acabb380a312e8b
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T185037Z-359a98d4.log sha256=359a98d4d2b520088aa2084380d8db575c60bd029ed98063d7f1113c19844a39 bytes=5157 lines=36 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e632d7e176492a873dacbba0793269d24caa950c855938fd64c9253ac00825ab lines=1 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T185037Z-359a98d4.log>>
Global constraints: <<slot elided: name=global_constraints sha256=34a1879eb74738c7d5eef80ffd5443fda01f6fe3a63228a2d63d14dfbd472cd6 lines=1 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T185037Z-359a98d4.log>>
Start sha: <<slot elided: name=start_sha sha256=9248d3a93f0140e4196a7527cea82d9fab72b881ca2f8f0cb3cdf652a43f3664 lines=1 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T185037Z-359a98d4.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=107d203e11cd2bcc11b8df9eb992fda65f230ba019eb359226c4bca56ee09a5e lines=4 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T185037Z-359a98d4.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=62b882d289f758c194a5789be9258cf47564355a9e538eae68ba48b459965913 lines=1 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T185037Z-359a98d4.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=ae9288e3018bd08b97cc4e523bf3f24993251d7e3e716e5319d36dd53fc07de9 lines=2 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T185037Z-359a98d4.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=59b1cda53218d65a0393c1d3aa231fd51bd49e99dde3f7b524d8393cf84eb4fc lines=2 raw=.dev/evidence/TASK-WF-part10C2Request-20261227-181649/prompt-2-1-20261227T185037Z-359a98d4.log>>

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
