---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-183824
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1776, part 2 of 4: the execution package

Source: ./source.md
Goal: The `superclaude.execution` package handles failures and its memory file correctly, its parallel executor neither divides by zero nor runs a task whose dependency did not succeed, nothing is removed, and all 27 audit statements have a recorded place (K1).

## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 2 only. Part 1 merged as pull request 2035.
- Part 2: statements C-1221, C-1222, C-0744, C-0745, C-0746, C-0740, C-0741, C-0742, C-0743, C-0870. C-1221, C-1222 and C-0870 stay open: removal waits for the owner's decision that the old execution engine is retired (K1). Part 3: the remaining `pm_agent/` faults and the string arguments in `tests/unit/test_reflexion.py` (C-0756, C-0757, C-0758, C-0871, C-0873). Part 4: `contracts/` and `tools/arch_lint.py` (C-0738, C-0739, C-0846, C-0847).
- The pull request names issue 1776 with `Refs`, not `Fixes`, because parts 3 and 4 are still open after it merges.
- `superclaude.execution.parallel` keeps its module path and the names `ParallelExecutor`, `Task`, `ExecutionPlan` and `should_parallelize`: `src/superclaude/cli/swarm/dispatch.py` and tests under `tests/swarm/` use them.
- No file is deleted, no public name is removed, no document is edited and `CHANGELOG.md` is not touched (K1).
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.

## Phase 1: Fix the faults in the reflection and self-correction path (K1)

## Task 1: Fix failure reporting, engine paths and the memory file (K1)

Fix these statements in `src/superclaude/execution/`, each with a test in the new file `tests/unit/test_execution_engines.py` that fails before the fix (K1). C-0741, `__init__.py`: `intelligent_execute` treats a returned None as failure and drops the real exception. Decide failures from each task's status and pass `str(task.error)` to the correction engine as the failure's `error`; a returned None is success (K1). C-0744, `reflection.py`: `_reflect_mistakes` reads a `mistake` field the writer never stores; read `error_message` (K1). C-0745: `get_reflection_engine` and `get_self_correction_engine` ignore `repo_path` after the first call; a call with a different `repo_path` returns an engine for that path (K1). C-0746, `self_correction.py`: the memory file is rewritten in place and a damaged file crashes the error handler. Write a temporary file in the same folder and `os.replace` it; on a damaged file, rename it aside without deleting it, to a name that does not exist yet (S1), and start a new memory, without raising (K1). C-0740 is not a defect (pull request 1993); its example stays in `__init__.py` (K1).

Covers: REQ-1776002

Acceptance criteria:
- An operation that returns None gives status `success` with no failures; one that raises gives `partial_failure`, and the stored `error_message` is the exception's message (K1).
- A reflection on a task similar to a stored failure lists that failure's `error_message` in its mistake concerns (K1).
- After a first call, each of the two getters called with a different `repo_path` returns an engine for that path (K1).
- The memory file is written through a temporary file and `os.replace`; with a `reflexion.json` holding invalid JSON, `learn_and_prevent` does not raise, the damaged content is kept under another name, and the new memory holds the new failure; after two damaged files in a row, both damaged contents are still on disk (S1) (K1).
- The tests for these fail on the code before the change and pass after it (K1).
- `uv run pytest tests/unit/test_execution_engines.py tests/unit/test_reflection_context.py -q` passes (K1).

## Phase 2: Fix the executor

## Task 2: Skip dependents of a failed task and guard the speedup division

In `src/superclaude/execution/parallel.py`, change `ParallelExecutor.plan`, `ParallelExecutor.execute` and `_execute_group`. Before planning, `plan` validates ids, because today both faults are reported as "Circular dependency detected": a duplicate task id raises ValueError naming the ids, a dependency on an unknown id raises ValueError naming the task and the dependency, and a real cycle keeps the circular message (K2). Statement C-0743: today a task that raises gets result None and the tasks that depend on it still run. A task whose `depends_on` names a task that failed or was skipped in this run must not be called; it gets status `FAILED`, an `error` naming the dependency, and result None, so the skip carries through a chain. Tasks without a failed dependency still run, and every task id stays a key of the returned dict. Track failures per `execute` call, so running a plan again does not inherit old status. A success also clears an old `error`, and a failure or skip sets the task's `result` to None (R2:F3). Statement C-0742: `actual_speedup` divides by the measured run time, which can be zero; use 1.0 in that case. Add both regression tests to the new file `tests/unit/test_execution_parallel.py` (K1). The only caller outside this package, `src/superclaude/cli/swarm/dispatch.py`, passes `depends_on=[]` and is unchanged.

Covers: REQ-1776002

Acceptance criteria:
- With a plan where A raises, B depends on A, C depends on B and D depends on nothing: B and C are never called, both have status `FAILED` with an error naming the dependency and result None, and D runs and returns its value.
- With `time.time` in the module patched to a constant, `execute` returns the results without raising.
- A test runs one plan twice: a task that failed or was skipped the first time and succeeds the second ends with `error` None, and one that succeeded the first time and fails or is skipped the second ends with result None (R2:F3).
- The speedup and failed-dependency tests fail on the code before the change and pass after it (K2).
- One test covers a duplicate id, an unknown dependency and a real cycle, and fails before the change for the first two (K2).
- `uv run pytest tests/unit/test_execution_parallel.py tests/swarm -q` passes.

## Phase 3: Record

## Task 3: Write the statement outcomes for the pull request and run the checks

Depends on: Task 1
Depends on: Task 2

Write `./artifacts/pr-description.md`, the text the pull request description is built from. It holds one line for each of the 27 statements of the issue's Findings list: the eight already settled by pull request 2035 (C-0704, C-0707, C-0708, C-0004, C-1163, C-0737 fixed there; C-0992 and C-1002 not a defect); for part 2, C-0741, C-0742, C-0743, C-0744, C-0745 and C-0746 as fixed, C-0740 as not a defect since pull request 1993, and C-1221, C-1222 and C-0870 as `open: removal waits for the owner's decision that the old execution engine is retired` (K1); for the other nine, `known note: planned in part 3` or `part 4` as Constraints say. Each fixed line names the commit that holds the fix; this part's say `commit: pending` until that commit exists, and its id replaces the marker before the text goes into the pull request (F1). Each not-a-defect line names the file and line that shows it and the commit that line is read at; for C-0740 that is `src/superclaude/execution/__init__.py:14` at the commit before Task 1 (F1). C-0992 and C-1002 instead quote their own statement as the evidence: "No forbidden src/superclaude read or run instruction found in the refs that were checked" and "No secrets were found" (R1:N1). It also states that this part removes, moves or merges no file (K1), and holds the line `Refs IronbellyOrg/IronClaude#1776` and one line for each changed file outside the source's allowed list with the reason. The pull request itself is opened later with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`, not by this task.

Covers: REQ-1776001, REQ-1776003, REQ-1776004, REQ-1776005, REQ-1776006

Acceptance criteria:
- The artifact holds exactly 27 statement lines, one per C-number: 8 settled in pull request 2035, 6 fixed in this part, 1 not a defect, 3 open awaiting the owner, 9 known notes naming part 3 or 4 (K1).
- The artifact states that this part removes, moves or merges no file (K1).
- Each fixed line has a commit id (`commit: pending` for this part's), and each not-a-defect line has a file, line and the commit read at (F1), except C-0992 and C-1002, which quote their statement (R1:N1).
- It names issue 1776 on exactly one line, with `Refs`, and names `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude` as the way the pull request is opened.
- `uv run python -c 'import superclaude; print(superclaude.__version__)'` prints the version of `pyproject.toml`.
- `uv run pytest tests/unit tests/integration tests/swarm -q`, `make lint` and `make sync-dev && make verify-sync` pass; `git status --short` lists, outside `.dev/`, only the files named by these tasks (M2).
