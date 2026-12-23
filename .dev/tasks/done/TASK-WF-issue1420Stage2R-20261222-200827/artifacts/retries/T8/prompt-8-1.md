e7f821e6627867e6f9ee3fa578ec7f9f71da3e5b
Review one task for spec compliance.

Task brief: Task 8 of the plan `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/TASK-WF-issue1420Stage2R-20261222-200827.md` (lines 137 to 151; read them there, they are the task text). Title: "Rewrite the Test job of `.github/workflows/test.yml` as planner, shards and gate". Its acceptance criteria are, in order, T8.AC1 to T8.AC5 (the five bullets under "Acceptance criteria:" on lines 146 to 150 of that plan; the sixth bullet, line 151, is a `Start state:` declaration for the plan checker, not a criterion). The task text names the line numbers of the files as they were before the change, and names the tests that fail on purpose until Tasks 9, 10 and 12 (`tests/identity/test_reading_a_not_wired.py`, `tests/identity/test_workflow_aggregators.py`, `tests/identity/test_ci_trial_workflow.py`, `tests/docs/test_test_suite_and_ci_page.py`); their failure is not a finding of this review. The task says to keep the display names, action versions and the install and mirror steps "byte for byte" from the draft file that this task deletes; the draft is `git show HEAD:tests/ci_support/drafts/reading-a-test.yml.draft`.
Global constraints: the `## Constraints` section of the same plan, lines 17 to 30 (read them there).
Start sha: e7f821e6627867e6f9ee3fa578ec7f9f71da3e5b
Diff against the start snapshot: Changed under `/home/coder/workspaces/worktrees/IronClaude/issue-1420/`: `.github/workflows/test.yml` and `.github/workflows/README.md` (run `git diff -- .github/workflows/test.yml .github/workflows/README.md`), the deleted tracked file `tests/ci_support/drafts/reading-a-test.yml.draft` (deleted with `git rm`, so `git status --short` shows it staged), and the new files `.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/t8-planner-dry-run.txt` and `.../t8-argfile-collect.txt` (same package folder). The diff also holds the work of Tasks 2 to 7, which is the base this task builds on. Read-only commands you may run from the repository root: `git diff`, `git status --short`, `git show HEAD:<path>`, `uv run python -c` with `yaml.safe_load` of the workflow, `uv run python scripts/ci_selection.py check --phase plan`, `... partition`, `... partition --index 0`.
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
