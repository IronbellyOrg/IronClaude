a4953a948db31cd28b5d04982f83eb11e5483f94
Review one task for spec compliance.

Task brief: T1 of .dev/tasks/to-do/TASK-WF-mergedRequiremen-20261227-044158/TASK-WF-mergedRequiremen-20261227-044158.md (read its "Task 1" section; AC ids T1.AC1 to T1.AC5 are its five acceptance bullets in order). Parent rules: source.md beside it. Coordinator condition: word the 1200-second sentence in plan.md as "silent reviews and the missing security answer only". T1.AC4's "to confirm" rows are settled later by Task 5, so leaving them marked "to confirm" is correct now.
Global constraints: the plan's "## Constraints" section.
Start sha: a4953a948db31cd28b5d04982f83eb11e5483f94
Diff against the start snapshot: one new untracked file, read it in full: .dev/eval-workspaces/exp-readiness-verdict/plan.md
Delta diff from the previous reviewed tree (empty on the first review): added "No calibration." to "How B answers"; reworded the script-label sentence under "Readers"; added mapping-table rows for A and B.
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T1.AC1 the Source's "No calibration." is missing. F1.2 ac=T1.AC1 the rule that the readers' label wins is unclear. F1.3 ac=T1.AC4 no rows for A and B.
Saved-probe re-check hit locations (may be empty): plan.md "How B answers", "Readers", mapping table.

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
