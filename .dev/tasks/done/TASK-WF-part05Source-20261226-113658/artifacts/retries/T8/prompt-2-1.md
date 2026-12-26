136e882a9b155a49f38f3d3309ad4eb58ec165b1
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=98 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133957Z-0ca50385.log sha256=0ca50385b4a5b7e602530cb4fa10fd449c21c508be08131810a756a817f63bd9 bytes=17991 lines=98 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=444c1870163064d2db6b792db852be4a0884d994c391672f30fce3c5313c85f9 lines=14 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133957Z-0ca50385.log>>
Global constraints: <<slot elided: name=global_constraints sha256=219e15b9b3775fbfb02115c366bf087204fb5e513a0ea61d373da99d65bdc209 lines=17 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133957Z-0ca50385.log>>
Start sha: <<slot elided: name=start_sha sha256=60ada7ddb203e0baf8735b78b8a613058bd958ed8c09c49569c5b64407134d6f lines=1 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133957Z-0ca50385.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=8ec8954a10795fa842ac3b8cd323b41b6362adf7e13822fb4ec069d1908235e6 lines=22 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133957Z-0ca50385.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=d5b48d60c35dd7cef7dbdd05dafc8beff37f59e1803191e417fb3b45a79c1bfc lines=13 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133957Z-0ca50385.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=567cafe12ede1f2b997a27dec817cb5da22296f80b48046b2d29324376cd106e lines=2 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133957Z-0ca50385.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=fce9a78b64803686e6c96e2cbbc8502b454e0856886679dc0e55d483d58b03b4 lines=5 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-1-20261226T133957Z-0ca50385.log>>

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
