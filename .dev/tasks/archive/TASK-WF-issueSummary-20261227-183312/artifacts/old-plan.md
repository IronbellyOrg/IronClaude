---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-182721
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1776, part 2 of 4: the execution package

Source: ./source.md
Goal: The `superclaude.execution` package holds only the parallel executor, that executor neither divides by zero nor runs a task whose dependency did not succeed, no document names the removed modules as present, and all 27 audit statements have a recorded place.

## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 2 only. Part 1 merged as pull request 2035.
- Part 2: statements C-1221, C-1222, C-0744, C-0745, C-0746, C-0740, C-0741, C-0742, C-0743, C-0870. Part 3: the remaining `pm_agent/` faults and the string arguments in `tests/unit/test_reflexion.py` (C-0756, C-0757, C-0758, C-0871, C-0873). Part 4: `contracts/` and `tools/arch_lint.py` (C-0738, C-0739, C-0846, C-0847).
- The pull request names issue 1776 with `Refs`, not `Fixes`, because parts 3 and 4 are still open after it merges.
- `superclaude.execution.parallel` keeps its module path and the names `ParallelExecutor`, `Task`, `ExecutionPlan` and `should_parallelize`: `src/superclaude/cli/swarm/dispatch.py` and tests under `tests/swarm/` use them.
- Do not edit inside any four-backtick fence of `docs/developer-guide/technical-architecture.md`; `tests/core/test_project_claude_md_absolute_rules.py` pins their hashes.
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.

## Phase 1: Remove the unused modules

## Task 1: Remove reflection.py and self_correction.py and trim the package exports

Delete `src/superclaude/execution/reflection.py` and `src/superclaude/execution/self_correction.py` (statements C-1221, C-1222: loaded on every swarm import, never called by product code). This also retires C-0744, C-0745 and C-0746 (faults inside those modules), C-0741 and the example of C-0740 (both in `intelligent_execute`), and the second confidence-and-reflexion stack of C-0870. In `src/superclaude/execution/__init__.py`, remove the two imports, `intelligent_execute`, `safe_execute` (both need the removed modules) and their names in `__all__`; keep the `parallel` exports and `quick_execute`; rewrite the module docstring to describe the parallel executor, with a `quick_execute` usage example that runs. Removing these public names is a breaking change for any outside importer and must be stated in the pull request description by Task 4. Delete `tests/unit/test_reflection_context.py`, whose two tests cover only the removed class. Before deleting, run `git grep -n -E 'reflection\.py|self_correction|execution\.reflection|ReflectionEngine|intelligent_execute|safe_execute|learn_from_failure|reflect_before_execution|ConfidenceScore|RootCause' -- . ':!.dev' ':!.claude-audit'` and, for each of the three removed files, `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` with `reflection.py`, `self_correction.py` and `test_reflection_context.py`; record all four outputs in `./artifacts/t1-reference-search.md`, each hit marked updated here, updated in Task 3, or unrelated with the reason. Add `tests/unit/test_execution_parallel.py` with a test that the two submodules can no longer be found and that the documented `quick_execute` call returns its operations' results in order.

Covers: REQ-1776002, REQ-1776003

Acceptance criteria:
- Both module files and `tests/unit/test_reflection_context.py` are gone, and `./artifacts/t1-reference-search.md` holds the search taken before the deletion with a disposition for every hit.
- `importlib.util.find_spec` returns None for `superclaude.execution.reflection` and `superclaude.execution.self_correction`; that test fails before the deletion and passes after it.
- The docstring example of `superclaude.execution` runs as written.
- Every name in `superclaude.execution.__all__` resolves, and `ParallelExecutor`, `Task`, `ExecutionPlan`, `should_parallelize` and `quick_execute` import from `superclaude.execution`.
- `uv run pytest tests/unit/test_execution_parallel.py tests/swarm -q` passes.

## Phase 2: Fix the executor

## Task 2: Skip dependents of a failed task and guard the speedup division

Depends on: Task 1

In `src/superclaude/execution/parallel.py`, change `ParallelExecutor.execute` and `_execute_group`. Statement C-0743: today a task that raises gets result None and the tasks that depend on it still run. A task whose `depends_on` names a task that failed or was skipped in this run must not be called; it gets status `FAILED`, an `error` naming the dependency, and result None, so the skip carries through a chain. Tasks without a failed dependency still run, and every task id stays a key of the returned dict. Track failures per `execute` call, so running a plan again does not inherit old status. A success also clears an old `error`, and a failure or skip sets the task's `result` to None (R2:F3). Statement C-0742: `actual_speedup` divides by the measured run time, which can be zero; use 1.0 in that case. Add both regression tests to `tests/unit/test_execution_parallel.py`. The only product caller, `src/superclaude/cli/swarm/dispatch.py`, passes `depends_on=[]` and is unchanged.

Covers: REQ-1776002

Acceptance criteria:
- With a plan where A raises, B depends on A, C depends on B and D depends on nothing: B and C are never called, both have status `FAILED` with an error naming the dependency and result None, and D runs and returns its value.
- With `time.time` in the module patched to a constant, `execute` returns the results without raising.
- A test runs one plan twice: a task that failed or was skipped the first time and succeeds the second ends with `error` None, and one that succeeded the first time and fails or is skipped the second ends with result None (R2:F3).
- Both tests fail on the code before the change and pass after it.
- `uv run pytest tests/unit/test_execution_parallel.py tests/swarm -q` passes.

## Phase 3: Documents

## Task 3: Stop documents from naming the removed modules as present

Depends on: Task 1

Update the three files under `docs/generated/contributor-knowledge-base/` that list the removed modules: `architecture-guide.md` (the file list of the execution folder and any text describing reflection or self-correction there), `components-guide.md` (the execution subsystem file list and its description) and `visual-architecture-summary.md` (the `EXEC_FILES` node). In `docs/developer-guide/technical-architecture.md` the line naming the modules sits inside a pinned fence: leave the fence unchanged and add one sentence outside it, next to it, saying that `execution/` now holds only `parallel.py` and `__init__.py`. Also drop the reflection and self-correction wording for `execution/` at `README.md:175`, `docs/generated/contributor-knowledge-base/repository-overview.md:46` and line 12 of `components-guide.md` (R2:F2). Record each changed file with its reason in `./artifacts/t3-docs.md`; all but `technical-architecture.md` and `README.md` are outside the source's allowed list (R2:F2).

Covers: REQ-1776003

Acceptance criteria:
- `git grep -n -E 'reflection\.py|self_correction\.py' -- . ':!.dev' ':!.claude-audit'` returns only the pinned-fence line of `docs/developer-guide/technical-architecture.md`, and the sentence outside the fence states that the listing is historical.
- `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q` passes.
- `./artifacts/t3-docs.md` names each changed file and why.

## Phase 4: Record

## Task 4: Write the statement outcomes for the pull request and run the checks

Depends on: Task 2
Depends on: Task 3

Write `./artifacts/pr-description.md`, the text the pull request description is built from. It holds one line for each of the 27 statements of the issue's Findings list: the eight already settled by pull request 2035 (C-0704, C-0707, C-0708, C-0004, C-1163, C-0737 fixed there; C-0992 and C-1002 not a defect); for part 2, C-1221, C-1222, C-0744, C-0745, C-0746, C-0741 and C-0870 as fixed by removal, C-0742 and C-0743 as fixed, and C-0740 as not a defect since pull request 1993, its function now removed; for the other nine, `known note: planned in part 3` or `part 4` as Constraints say. Each fixed line names the commit that holds the fix; this part's say `commit: pending` until that commit exists, and its id replaces the marker before the text goes into the pull request (F1). Each not-a-defect line names the file and line that shows it and the commit that line is read at; for C-0740 that is `src/superclaude/execution/__init__.py:14` at the commit before Task 1, which rewrites it (F1). C-0992 and C-1002 instead quote their own statement as the evidence: "No forbidden src/superclaude read or run instruction found in the refs that were checked" and "No secrets were found" (R1:N1). It also holds the list of removed public names marked as a breaking change, the reference search of Task 1, the line `Refs IronbellyOrg/IronClaude#1776`, and one line for each changed file outside the source's allowed list with the reason. The pull request itself is opened later with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`, not by this task.

Covers: REQ-1776001, REQ-1776004, REQ-1776005, REQ-1776006

Acceptance criteria:
- The artifact holds exactly 27 statement lines, one per C-number: 8 settled in pull request 2035, 9 fixed in this part (7 by removal), 1 not a defect, 9 known notes naming part 3 or 4.
- Each fixed line has a commit id (`commit: pending` for this part's), and each not-a-defect line has a file, line and the commit read at (F1), except C-0992 and C-1002, which quote their statement (R1:N1).
- It names issue 1776 on exactly one line, with `Refs`, and names `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude` as the way the pull request is opened.
- `uv run python -c 'import superclaude; print(superclaude.__version__)'` prints the version of `pyproject.toml`.
- `uv run pytest tests/unit tests/integration tests/swarm -q`, `make lint` and `make sync-dev && make verify-sync` pass; `git status --short` lists, outside `.dev/`, only the files named by these tasks (M2).
