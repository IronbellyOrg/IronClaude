---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-163429
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1776, part 1 of 4: small Python packages, the three medium code faults and the stale version file

Source: ./source.md
Goal: A self-check rejects test output that reports failures, a test marked for a confidence check is skipped only when its own marker says the checks were not done, the plugin's automatic labels are declared and matched inside the project only, one version number is left in the package, and all 27 audit statements have a recorded place.

## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 1 only.
- Part 1: `pm_agent/self_check.py`, `pytest_plugin.py`, `__version__.py` (statements C-0704, C-0707, C-0708, C-0004, C-1163, C-0737, C-0992, C-1002). Part 2: the `execution/` package, wire or remove the two unused modules and then the faults in what stays (C-1221, C-1222, C-0744, C-0745, C-0746, C-0740, C-0741, C-0742, C-0743, C-0870). Part 3: the remaining `pm_agent/` faults and the string arguments in `tests/unit/test_reflexion.py` (C-0756, C-0757, C-0758, C-0871, C-0873). Part 4: `contracts/` and `tools/arch_lint.py` (C-0738, C-0739, C-0846, C-0847).
- The pull request names issue 1776 with `Refs`, not `Fixes`, because parts 2 to 4 are still open after it merges.
- Do not rewrite the `pm_agent` package and do not remove or rename any public name or plugin fixture (`tests/ci_support/test_workflow_action_pins.py` and `.github/workflows/test.yml` name the fixtures).
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.

## Phase 1: Self-check verdict

## Task 1: Reject test output that reports failures

In `src/superclaude/pm_agent/self_check.py`, change `SelfCheckProtocol._check_tests_passing` (statement C-0704). Its only caller is `validate` in the same file. Today any output holding the substring `passed`, `OK`, a check mark is accepted, also when it says `1 failed, 9 passed`. Return False when the output reports failures (a non-zero count of failures or errors, the upper-case word `FAILED` or `FAIL`, or a cross mark), before looking for a passing indicator; a zero count such as `0 failed, 0 errors` is not a failure. Match `OK` as a whole word, so `TOKEN` or `BROKEN` is not a pass. Add the regression cases to `tests/unit/test_self_check.py`.

Covers: REQ-1776002

Acceptance criteria:
- `_check_tests_passing` returns False with `tests_passed` True for each of: `1 failed, 9 passed`; `Tests: 2 Failed, 10 passed`; `3 passed, 1 error`; `FAILED (failures=1)` followed by a line `OK`; and output holding only the word `TOKEN`.
- It returns True for `✅ 10 tests passed`, `10 passed, 0 failed, 0 errors` and `OK`, and the output used by `tests/integration/test_pytest_plugin.py` still validates.
- The new failure cases fail on the code before the change and pass after it: `uv run pytest tests/unit/test_self_check.py tests/integration/test_pytest_plugin.py -q`.

## Phase 2: Pytest plugin

## Task 2: Skip a confidence-checked test only on what its marker says

In `src/superclaude/pytest_plugin.py`, change `pytest_runtest_setup` (statement C-0707). It builds its context from the test name, file and marker names only, so `ConfidenceChecker.assess` (`src/superclaude/pm_agent/confidence.py`, unchanged) scores at most 0.2 and every marked test is skipped. New behaviour: the marker's keyword arguments are the check results (`duplicate_check_complete`, `architecture_check_complete`, `official_docs_verified`, `oss_reference_complete`, `root_cause_identified`). A marker with keyword arguments is assessed with them added to the context and skips below 0.7, as today. A bare marker states nothing to assess and the test runs. Say this in the hook's docstring and in the marker line registered by `pytest_configure`, update the `skips if < 70%` example in `docs/developer-guide/technical-architecture.md` (outside the allowed list: it would otherwise describe the old behaviour), and add the regression tests to `tests/integration/test_pytest_plugin.py` with pytest's `pytester` fixture. `tests/unit/test_confidence.py` holds a bare-marked test that is skipped today and must now run and pass.

Covers: REQ-1776002

Acceptance criteria:
- In a generated project, a test with a bare `confidence_check` marker passes; one whose marker gives all five results as True passes; one whose marker gives `duplicate_check_complete=False` and the other results True still passes (score 0.75); one whose marker gives only `duplicate_check_complete=True` is skipped with the score in the reason.
- The bare-marker case fails on the code before the change (skipped) and passes after it.
- `uv run pytest tests/unit/test_confidence.py tests/integration/test_pytest_plugin.py -q -rs` shows `test_confidence_check_marker_integration` as passed, not skipped.
- The documentation example states the new skip rule.
- Start state: none, reads no runtime id at start: src/superclaude/pytest_plugin.py:148

## Task 3: Declare the automatic labels and match them inside the project

Depends on: Task 2

In `src/superclaude/pytest_plugin.py`, change `pytest_configure` and `pytest_collection_modifyitems` (statement C-0708). Register `unit`, `integration`, `hallucination` and `performance` with `config.addinivalue_line`, and match the directory and file-name rules against the path relative to the pytest root folder (the part of `item.nodeid` before `::`), not the absolute `item.fspath`, so a folder above the project named `unit` or `performance` labels nothing. A top-level `unit/` or `integration/` folder of the project must still be labelled. Keep the `elif` structure and the `benchmark` rule. Add the regression tests to `tests/integration/test_pytest_plugin.py`; they need a generated project without this repository's `pyproject.toml` settings, because that file registers the labels itself.

Covers: REQ-1776002

Acceptance criteria:
- A generated project with its own empty `pytest.ini`, run with `--strict-markers -W error::pytest.PytestUnknownMarkWarning`, collects and passes tests under `tests/unit/`, `tests/integration/` and a top-level `unit/` with their labels selectable by `-m`.
- A generated project that sits inside a folder named `performance` labels none of its ordinary tests `performance`.
- Both cases fail on the code before the change and pass after it: `uv run pytest tests/integration/test_pytest_plugin.py -q`.
- Start state: none, reads no runtime id at start: src/superclaude/pytest_plugin.py:207

## Phase 3: One version number

## Task 4: Delete the stale version file

Delete `src/superclaude/__version__.py`, which says 0.4.0 (statements C-0004, C-1163, C-0737). Before deleting, run the reference search `git grep -n -F '__version__.py' -- . ':!.dev' ':!.claude-audit'` and `git grep -n -E 'from \.__version__|superclaude\.__version__' -- . ':!.dev' ':!.claude-audit'` and record both outputs in `./artifacts/t4-reference-search.md`. `src/superclaude/__init__.py` keeps `__version__ = "6.5.0"` unchanged (`scripts/release_prep.py` and `scripts/release_prep_write.py` read and write it there). Any hit that names the deleted file is updated in this task.

Covers: REQ-1776003, REQ-1776004

Acceptance criteria:
- The file is gone and `./artifacts/t4-reference-search.md` holds both searches with their output, taken before the deletion, with every hit that named the file updated or explained.
- `uv run python -c 'import superclaude; print(superclaude.__version__)'` prints the version of `pyproject.toml`.
- `uv run pytest tests/unit tests/integration -q` and `uv run pytest tests/release_prep -q` pass.

## Phase 4: Record

## Task 5: Write the statement outcomes for the pull request and run the checks

Depends on: Task 1
Depends on: Task 3
Depends on: Task 4

Write `./artifacts/pr-description.md`, the text the pull request description is built from. It holds one line for each of the 27 statements of the issue's Findings list, grouped by the parts in Constraints: for part 1, `fixed` (C-0704, C-0707, C-0708, C-0004, C-1163, C-0737, each with a commit slot) or `not a defect` (C-0992 and C-1002, which the audit wrote as statements that nothing was found, quoting that line); for the other 19, `known note: planned in part N of issue 1776`, except C-0740, which is `not a defect` since pull request 1993 (cite the line in `src/superclaude/execution/__init__.py` that now passes `current_branch`). It also holds the reference search of Task 4, the line `Refs IronbellyOrg/IronClaude#1776`, and one line for each changed file outside the source's allowed list with the reason. The pull request itself is opened later by the launch prompt's submit step with `/sc:pr-submit --monitor 3`, not by this task.

Covers: REQ-1776001, REQ-1776005, REQ-1776006

Acceptance criteria:
- The artifact holds exactly 27 statement lines, one per C-number: 6 fixed, 3 not a defect, 18 known notes naming part 2, 3 or 4.
- It names issue 1776 on exactly one line, with `Refs`, and names `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude` as the way the pull request is opened.
- `uv run pytest tests/unit tests/integration -q`, `make lint` and `make sync-dev && make verify-sync` pass; `git status --short` lists only the files named by these tasks and the plan package.
