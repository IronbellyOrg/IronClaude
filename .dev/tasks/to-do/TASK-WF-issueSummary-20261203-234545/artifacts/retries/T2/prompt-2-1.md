81e8ce8e17ba9b98061a128ff093582e64272f04
Review one task for spec compliance.

Task brief: Task 2 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-823/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/TASK-WF-issueSummary-20261203-234545.md (lines 44 to 53; read them there). Task 2: "Add the live-test-record check to the first-run code, only under option (b)". Body: Read the `decision-2-option:` line of `./artifacts/decisions.md` (that is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/decisions.md`). Under option (a) change nothing and write `./artifacts/task2-skipped.md` with the single line "skipped: decision 2 is option (a)". Under option (b) first write `./artifacts/option-b-rule.md` ... (the option (b) steps do not apply when the line says `a`; read them in the plan).
AC ids, in source order:
- T2.AC1: Under option (a): no file under `src/` or `tests/` changes and `./artifacts/task2-skipped.md` exists.
- T2.AC2: Under option (b): `./artifacts/option-b-rule.md` quotes the owner's words and the section 14.2 condition, and `uv run pytest tests/issue_watch/test_first_run.py tests/issue_watch/test_dispatch.py tests/issue_watch/test_cycle.py tests/issue_watch/test_module_boundaries.py` passes; the new cases fail when the check is removed.
- T2.AC3: Under option (b): `dispatch.py` handles the new `failed` reason, and the note in `option-b-rule.md` says whether a refusal makes `run-all` retry the check on every sweep.
Facts for the reviewer: the `decision-2-option:` line of `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/decisions.md` is `decision-2-option: a` (option (a)); T2.AC2 and T2.AC3 apply only under option (b) and are therefore not applicable; mark each as `met` citing the `decision-2-option:` line that makes it not applicable.
Global constraints: the plan's `## Constraints` section, lines 17 to 26 of the plan file named above (read them there; a quote you cite as a breach must be byte-present in that section or in the task text above).
Start sha: 81e8ce8e17ba9b98061a128ff093582e64272f04
Diff against the start snapshot: Touched file of this task (created, untracked, not in the start snapshot): `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/task2-skipped.md`. Its full contents, verbatim (one line plus a newline):
skipped: decision 2 is option (a)
No file under `src/` or `tests/` changed: `git status --porcelain=v1 -- src tests` printed nothing after the task. Read the real files; you have no shell.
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
