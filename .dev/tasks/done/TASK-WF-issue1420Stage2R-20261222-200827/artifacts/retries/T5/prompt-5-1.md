37624bb0b56f18e5034ebeecb6542cdadfdd7fc3
Review one task for spec compliance.

Task brief: Task 5 of the plan `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/TASK-WF-issue1420Stage2R-20261222-200827.md` (lines 91 to 104; read them there, they are the task text). Title: "Add the one shard function and make the plan and job checks plan the files of a shard lane". Its acceptance criteria are, in order, T5.AC1, T5.AC2, T5.AC3, T5.AC4 (the four bullets under "Acceptance criteria:" on lines 98 to 101 of that plan; the fifth bullet, line 102, is a `Start state:` declaration for the plan checker, not a criterion, and the `Covers:` line is metadata). The task text names the line numbers of the code as they were before the change. Tests of other files that read the real lane table (`tests/ci_support/test_selection_lane.py` for Task 6, `tests/identity/*` for Tasks 9 and 10) are owned by later tasks and may fail now; that is not a finding of this review. `partition` keeps its required `--shards` option in this task (Task 6 makes it optional).
Global constraints: the `## Constraints` section of the same plan, lines 17 to 30 (read them there).
Start sha: 37624bb0b56f18e5034ebeecb6542cdadfdd7fc3
Diff against the start snapshot: Changed tracked files under `/home/coder/workspaces/worktrees/IronClaude/issue-1420/`: `scripts/ci_selection.py`, `tests/ci_support/test_selection_check.py`, `tests/ci_support/test_selection_partition.py` (run `git diff -- scripts/ci_selection.py tests/ci_support/test_selection_check.py tests/ci_support/test_selection_partition.py`; `git diff` also shows `tests/ci_support/lanes.py`, `lanes.yaml`, `test_lanes.py` and `timings.json`, which belong to Tasks 2 and 4 and are not part of this review's diff against the start snapshot, but they are the base this task builds on); new files `.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/t5-test-summary.txt` and `.../t5-test-output.txt` (same package folder). Read-only commands you may run from the repository root: `git diff`, `git status --short`, `uv run python scripts/ci_selection.py check --phase plan`, `uv run python scripts/ci_selection.py partition --shards 7 --index 0`, `uv run pytest tests/ci_support/test_selection_check.py tests/ci_support/test_selection_partition.py -q -p no:cacheprovider`, `uv run ruff check scripts tests/ci_support`.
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
