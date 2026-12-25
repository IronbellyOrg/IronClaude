a0348aaa95df9bffb55165d06937c2c34cb2b643
Review one task for spec compliance.

Task brief: ## Task 2: Move `tests/cli/eval/test_panel_slots.py` to `tests/cli/reflect/test_panel_slots.py` with `git mv` and rename its entry in `tests/ci_support/timings.json`

Audit finding C-1537. `tests/cli/eval/test_panel_slots.py` tests `superclaude.cli.review.panel` (the review panel), not the evaluation harness. Its only reference outside `.dev` is its entry in `tests/ci_support/timings.json` (the record of test durations that `scripts/ci_selection.py` uses to spread test files over the test shards). The file computes the repository root as `Path(__file__).resolve().parents[3]`; `tests/cli/reflect/` is at the same depth as `tests/cli/eval/`, so the value is the same after the move and the file needs no edit.

Before the move, save the output of `git grep -n -F 'test_panel_slots' -- . ':!.dev' ':!.claude-audit'` to `./artifacts/t2-grep-before.txt` and the output of `uv run pytest tests/cli/eval/test_panel_slots.py -q` to `./artifacts/t2-before.log` (31 tests pass today). Then run `git mv tests/cli/eval/test_panel_slots.py tests/cli/reflect/test_panel_slots.py`. In `tests/ci_support/timings.json`, remove the entry with the key `tests/cli/eval/test_panel_slots.py` from its place between `tests/cli/eval/test_orchestrator.py` and `tests/cli/eval/test_parallel_15.py`, and insert it with the key `tests/cli/reflect/test_panel_slots.py` and the same two values (`items` 31, `seconds` 0.176) between `tests/cli/reflect/test_panel_engine.py` and `tests/cli/reflect/test_preflight_phase_complete.py`, in the file's existing indentation. Update every other hit the saved search shows, if there is one (today the timing entry is the only hit).

Depends on: Task 1 (F1)

Acceptance criteria:
- `./artifacts/t2-grep-before.txt` holds the search output taken before the move; every path it lists is updated.
- `tests/cli/eval/test_panel_slots.py` no longer exists and `tests/cli/reflect/test_panel_slots.py` does; `git status` shows the change as a rename and `git diff --cached -M --stat` (after staging) shows no content change in the moved file.
- `./artifacts/t2-after.log` holds the output of `uv run pytest tests/cli/reflect/test_panel_slots.py -q`: the same number of tests passes as in `./artifacts/t2-before.log` (31).
- `./artifacts/t2-grep-after.txt` holds the output of the same search after the change: its only hit is the entry `tests/cli/reflect/test_panel_slots.py` in `tests/ci_support/timings.json`.
- `tests/ci_support/timings.json` still parses as JSON, has the same number of entries as before, its keys are in the same sorted order rule as before (the new key sits between `tests/cli/reflect/test_panel_engine.py` and `tests/cli/reflect/test_preflight_phase_complete.py`), and its diff shows only the removal of the old four lines and the insertion of the four new ones.
- `uv run pytest tests/ci_support/test_selection_partition.py tests/ci_support/test_selection_check.py tests/docs/test_test_suite_and_ci_page.py -q` passes (the tests that read the timing record and the page that names it); output in `./artifacts/t2-ci-support.log`.
- (F1) With both tasks' changes in place and before the commit, `./artifacts/final-checks.log` holds the output of `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/`; all three pass.
- (F1) `./artifacts/final-files.txt` holds the output of `git status --porcelain --no-renames -- . ':!.dev'`; it lists no file outside the four named in the first Constraints line.

AC ids: T2.AC1..ACn, the bullets under 'Acceptance criteria:' in order.
Global constraints: ## Constraints

- Only these files change: `tests/cli/eval/test_perf_home_setup.py`, `tests/cli/eval/test_panel_slots.py` (moved away), `tests/cli/reflect/test_panel_slots.py` (the moved file), `tests/ci_support/timings.json`. Evidence goes under `./artifacts/`.
- No file under `src/` changes. `BUDGET_SEC`, `N_PARALLEL` and `N_ITERATIONS` in `tests/cli/eval/test_perf_home_setup.py` keep their values (2.0, 15, 30).
- The moved file's content is not edited: the move is a pure rename.
- In `tests/ci_support/timings.json` only the one entry of the moved file changes (its key and its position); no number in the file changes and no other entry moves.
- No real evaluation run and no model call.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run once, before the commit.
- Use `uv` for every Python command.
Start sha: a0348aaa95df9bffb55165d06937c2c34cb2b643
Diff against the start snapshot: diff --git a/tests/ci_support/timings.json b/tests/ci_support/timings.json
index 8028a5199..18e0d91df 100644
--- a/tests/ci_support/timings.json
+++ b/tests/ci_support/timings.json
@@ -641,10 +641,6 @@
    "items": 22,
    "seconds": 0.376
   },
-  "tests/cli/eval/test_panel_slots.py": {
-   "items": 31,
-   "seconds": 0.176
-  },
   "tests/cli/eval/test_parallel_15.py": {
    "items": 7,
    "seconds": 2.126
@@ -853,6 +849,10 @@
    "items": 19,
    "seconds": 0.722
   },
+  "tests/cli/reflect/test_panel_slots.py": {
+   "items": 31,
+   "seconds": 0.176
+  },
   "tests/cli/reflect/test_preflight_phase_complete.py": {
    "items": 8,
    "seconds": 0.011
diff --git a/tests/cli/eval/test_panel_slots.py b/tests/cli/reflect/test_panel_slots.py
similarity index 100%
rename from tests/cli/eval/test_panel_slots.py
rename to tests/cli/reflect/test_panel_slots.py

--- new untracked file, 1 lines, not inlined; Read it at: /home/coder/workspaces/worktrees/IronClaude/issue-1763/.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-192537/artifacts/t2-grep-before.txt ---
--- new untracked file, 9 lines, not inlined; Read it at: /home/coder/workspaces/worktrees/IronClaude/issue-1763/.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-192537/artifacts/t2-before.log ---
--- new untracked file, 9 lines, not inlined; Read it at: /home/coder/workspaces/worktrees/IronClaude/issue-1763/.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-192537/artifacts/t2-after.log ---
--- new untracked file, 1 lines, not inlined; Read it at: /home/coder/workspaces/worktrees/IronClaude/issue-1763/.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-192537/artifacts/t2-grep-after.txt ---
--- new untracked file, 41 lines, not inlined; Read it at: /home/coder/workspaces/worktrees/IronClaude/issue-1763/.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-192537/artifacts/t2-timings-check.txt ---
--- new untracked file, 31 lines, not inlined; Read it at: /home/coder/workspaces/worktrees/IronClaude/issue-1763/.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-192537/artifacts/t2-ci-support.log ---
--- new untracked file, 234 lines, not inlined; Read it at: /home/coder/workspaces/worktrees/IronClaude/issue-1763/.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-192537/artifacts/final-checks.log ---
--- new untracked file, 4 lines, not inlined; Read it at: /home/coder/workspaces/worktrees/IronClaude/issue-1763/.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-192537/artifacts/final-files.txt ---
Codegraph context
index_state: fresh
checked_at: 2026-12-25T19:31:45Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none found (Grep over the repository outside .dev).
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
