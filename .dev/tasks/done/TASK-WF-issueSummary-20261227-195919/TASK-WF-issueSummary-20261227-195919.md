---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-195919
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1776, part 3 of 4: the remaining pm_agent faults

Source: ./source.md
Goal: The error memory reports a known solution only for a solved error, writes only inside its own folder, creates nothing until it records, stamps records in UTC, the PM agent classes carry no unused helpers, and all 27 audit statements have a recorded place.

## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 3 only. Parts 1 and 2 merged as pull requests 2035 and 2042.
- Part 3: statements C-0756, C-0757, C-0758, C-0871, C-0873 and the string arguments in `tests/unit/test_reflexion.py`. Part 4: `contracts/` and `tools/arch_lint.py` (C-0738, C-0739, C-0846, C-0847).
- Do not delete `src/superclaude/execution/reflection.py` or `self_correction.py` and do not change anything under `src/superclaude/execution/`; their removal waits for the owner.
- The pull request names issue 1776 with `Refs`, not `Fixes`.
- No plugin fixture and no public method is removed or renamed.
- Do not edit inside any four-backtick fence of `docs/developer-guide/technical-architecture.md`.
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.

## Phase 1: Lookup

## Task 1: Return only solved records from get_solution

In `src/superclaude/pm_agent/reflexion.py`, change `ReflexionPattern._search_local_files` (statement C-0757). Today the first matching row is returned even when it has no `solution`, so an error that was only recorded is reported as known. Skip a matching row whose `solution` is missing or empty and keep reading, so a later solved row is found. In `tests/unit/test_reflexion.py`, the calls to `get_solution` pass a string where a dictionary is expected: pass the error as a dictionary and assert the returned solution text, not `solution is None or isinstance(solution, str)`. Update the sentences that describe the lookup as returning the first matching row, or that say an unsolved row is returned or stops the search (F2: also `docs/user-guide/memory-system.md:74` and `docs/reference/pm-agent-autonomous-reflection.md:214-215`), in `docs/user-guide/memory-system.md`, `docs/memory/README.md`, `docs/memory/pm_context.md`, `docs/mcp/mcp-integration-policy.md` and `docs/reference/pm-agent-autonomous-reflection.md`; record these files and the reason in `./artifacts/t1-docs.md`.

Covers: REQ-1776002

Acceptance criteria:
- After recording an error without a solution, `get_solution` for it returns None; after then recording the same error with a solution, it returns that solution. This test fails before the change and passes after it.
- No call in `tests/unit/test_reflexion.py` passes a string to `get_solution`, and each lookup test asserts the returned solution text.
- The five documents say the first matching row that has a solution is returned, and none says an unsolved row is returned or stops the search (F2).
- `uv run pytest tests/unit/test_reflexion.py -q` passes.

## Phase 2: Files and time

## Task 2: Keep record files safe, create folders only when recording, stamp UTC

Depends on: Task 1

In `src/superclaude/pm_agent/reflexion.py`. Statement C-0758: `_create_mistake_doc` builds the file name from the unchecked `test_name`, so a name with a path separator fails or writes outside the mistakes folder. Turn `test_name` into text with `str()` first, so a non-string name still records (F4). Replace every run of characters other than letters, digits, `.`, `_` and `-` with `-`, strip leading and trailing `.` and `-`, cut to 100 characters, use `unknown` when nothing is left, and append `~` (F1: no safe name holds it) and a short hash of the original name whenever the result differs from it, so two different names never overwrite each other's document. A name that is already safe keeps today's file name. Statement C-0871: `__init__` creates both folders, and so does any lookup through it. Create the memory folder in `record_error` and the mistakes folder in `_create_mistake_doc` instead. The `reflexion_pattern` fixture in `src/superclaude/pytest_plugin.py` keeps handing out an existing memory folder (`tests/integration/test_pytest_plugin.py` asserts it), so it creates that folder itself. Correct the comment at `tests/conftest.py:204-208`, which says the constructor creates the folder (F3). Statement C-0873: `timestamp` and the file-name date use local time without a zone; use UTC with its offset, and the same date in `tests/unit/test_reflexion_pollution_guard.py`. Say all three behaviours in `docs/user-guide/memory-system.md` and correct the other documents of Task 1 where they state the old behaviour. Add the regression tests to `tests/unit/test_reflexion.py`.

Covers: REQ-1776002

Acceptance criteria:
- Recording a solved error whose `test_name` holds `../` and `/` writes one document directly inside the mistakes folder; two different names that sanitize alike give two documents, and so do `a/b` and the safe name `a-b-<short hash of a/b>` (F1).
- Constructing `ReflexionPattern` with a new directory, then calling `get_solution` and `get_statistics`, creates no file or folder; `record_error` still works on it.
- A recorded `timestamp` parses as a timezone-aware UTC time.
- These tests fail before the change and pass after it.
- `uv run pytest tests/unit/test_reflexion.py tests/unit/test_reflexion_pollution_guard.py tests/integration/test_pytest_plugin.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/pytest_plugin.py:98

## Phase 3: Unused code

## Task 3: Remove the unused helpers and constant

Statement C-0756: remove `ConfidenceChecker._has_existing_patterns` and `ConfidenceChecker._has_clear_path` from `src/superclaude/pm_agent/confidence.py`, with any import only they use, and `SelfCheckProtocol.HALLUCINATION_RED_FLAGS` from `src/superclaude/pm_agent/self_check.py` (`_detect_hallucinations` does not read it; its docstring already lists the seven flags). Before removing, run `git grep -n -E '_has_existing_patterns|_has_clear_path|HALLUCINATION_RED_FLAGS' -- . ':!.dev' ':!.claude-audit'` and record its output in `./artifacts/t3-reference-search.md`. No file is removed.

Covers: REQ-1776003

Acceptance criteria:
- The artifact holds the search taken before the removal, and the same search afterwards returns nothing.
- `uv run pytest tests/unit/test_confidence.py tests/unit/test_self_check.py -q` passes.

## Phase 4: Record

## Task 4: Write the statement outcomes for the pull request and run the checks

Depends on: Task 2
Depends on: Task 3

Write `./artifacts/pr-description.md`, the text the pull request description is built from. It holds one line for each of the 27 statements of the issue's Findings list: eight settled by pull request 2035 (C-0704, C-0707, C-0708, C-0004, C-1163, C-0737 fixed at 89f860c99b; C-0992 and C-1002 not a defect, quoting their own statement); seven by pull request 2042 (C-0741 to C-0746 without C-0740 fixed at ae5ee2a2fb, and C-0740 not a defect since pull request 1993, naming `src/superclaude/execution/__init__.py:14` read at 38aa6cdf41); C-1221, C-1222 and C-0870 as `open: removal waits for the owner's decision that the old execution engine is retired`; C-0756, C-0757, C-0758, C-0871 and C-0873 as fixed with `commit: pending` until the commit exists, and the C-0871 and C-0873 lines say the fix covers `pm_agent` only (F5); C-0738, C-0739, C-0846 and C-0847 as `known note: planned in part 4`. It states that this part removes, moves or merges no file, names the removed names of Task 3, has a known note that the execution modules still create folders on construction and use local time, holds the line `Refs IronbellyOrg/IronClaude#1776`, and one line for each changed file outside the source's allowed list with the reason. The pull request itself is opened later with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`, not by this task.

Covers: REQ-1776001, REQ-1776004, REQ-1776005, REQ-1776006

Acceptance criteria:
- The artifact holds exactly 27 statement lines, one per C-number.
- It names issue 1776 on exactly one line, with `Refs`, and names `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`.
- `uv run python -c 'import superclaude; print(superclaude.__version__)'` prints the version of `pyproject.toml`.
- `uv run pytest tests/unit tests/integration -q`, `make lint` and `make sync-dev && make verify-sync` pass; `git status --short` lists, outside `.dev/`, only the files named by these tasks (M2).
