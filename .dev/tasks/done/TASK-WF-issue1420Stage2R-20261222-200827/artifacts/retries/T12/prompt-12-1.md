797609ac37fdda26dd1a1d5418b435d1f5e0e54d
Review one task for spec compliance.

Task brief: Task 12 of the plan `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/TASK-WF-issue1420Stage2R-20261222-200827.md` (lines 204 to 213; read them there, they are the task text). Title: "Update the developer guide, the workflows README, the Makefile help and the docs test". Its acceptance criteria are, in order, T12.AC1, T12.AC2, T12.AC3 (the three bullets under "Acceptance criteria:" on lines 211 to 213 of that plan). The task text names the line numbers of the files as they were before the change. "The guide" in the task text is `docs/developer-guide/test-suite-and-ci.md`; the sentence "at line 101 of the same guide" is in that file (the sentence that says the trial workflow repeats the install steps of the `test` job); the job-name list is on line 138 of `docs/developer-guide/branch-protection.md`.
Global constraints: the `## Constraints` section of the same plan, lines 17 to 30 (read them there).
Start sha: 797609ac37fdda26dd1a1d5418b435d1f5e0e54d
Diff against the start snapshot: Changed tracked files under `/home/coder/workspaces/worktrees/IronClaude/issue-1420/`: `docs/developer-guide/test-suite-and-ci.md`, `docs/developer-guide/branch-protection.md`, `Makefile` (only the help line may change; run `git diff -- Makefile`), `tests/docs/test_test_suite_and_ci_page.py` (run `git diff -- docs/developer-guide tests/docs Makefile`; `.github/workflows/README.md` was changed by Task 8 and only has to be consistent with the guide); new files `.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/t12-test-summary.txt` and `.../t12-test-output.txt` (same package folder). The workflow described is `.github/workflows/test.yml`, the lane table is `tests/ci_support/lanes.yaml`, and the tool is `scripts/ci_selection.py`; check the claims the guide makes about them against those files. Read-only commands you may run from the repository root: `git diff`, `git status --short`, `make help`, `uv run pytest tests/docs/test_test_suite_and_ci_page.py -q -p no:cacheprovider`, `uv run ruff check scripts tests/ci_support tests/identity tests/docs`, `uv run ruff format --check` on the same paths, and Grep.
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
