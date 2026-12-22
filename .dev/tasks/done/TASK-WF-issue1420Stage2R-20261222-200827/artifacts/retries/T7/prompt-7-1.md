7987520ca171ef16233e40a8a776a11df9184197
Review one task for spec compliance.

Task brief: Task 7 of the plan `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/TASK-WF-issue1420Stage2R-20261222-200827.md` (lines 119 to 131; read them there, they are the task text). Title: "Let a ledger destination name a lane group, and compare shard lanes with the baseline's one lane through an expected-differences input". Its acceptance criteria are, in order, T7.AC1, T7.AC2, T7.AC3 (the three bullets under "Acceptance criteria:" on lines 126 to 128 of that plan; the fourth bullet, line 129, is a `Start state:` declaration for the plan checker, not a criterion). The task text names the line numbers of the code as they were before the change. Tests of other files that read the real lane table (`tests/identity/*`, Tasks 9 and 10) are owned by later tasks and may fail now; that is not a finding of this review. The lane group and the template lanes come from Task 4, the shard assignment from Task 5.
Global constraints: the `## Constraints` section of the same plan, lines 17 to 30 (read them there).
Start sha: 7987520ca171ef16233e40a8a776a11df9184197
Diff against the start snapshot: Changed tracked files under `/home/coder/workspaces/worktrees/IronClaude/issue-1420/`: `scripts/ci_selection.py`, `tests/ci_support/test_selection_check.py` (run `git diff -- scripts/ci_selection.py tests/ci_support/test_selection_check.py`; the diff also holds the work of Tasks 2 to 6, which is the base this task builds on, so judge only what this task asked for); new files `.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/t7-test-summary.txt` and `.../t7-test-output.txt` (same package folder). `tests/ci_support/ledger.yaml` must be unchanged. Read-only commands you may run from the repository root: `git diff`, `git status --short`, `uv run python scripts/ci_selection.py check --help`, `uv run pytest tests/ci_support/test_selection_check.py -q -p no:cacheprovider`, `uv run ruff check scripts tests/ci_support`. The six assertions of the existing `_compare` tests must stay unedited: compare the assertions in the tests that call `_compare` (`test_every_difference_between_candidate_and_baseline_needs_a_ledger_row`, `test_a_keep_row_does_not_explain_a_removed_test`, `test_a_node_id_with_a_colon_and_space_in_its_parameter_is_matched_whole`, `test_a_baseline_with_a_not_run_id_is_rejected_as_a_comparison_input`) with `git show HEAD:tests/ci_support/test_selection_check.py`.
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
