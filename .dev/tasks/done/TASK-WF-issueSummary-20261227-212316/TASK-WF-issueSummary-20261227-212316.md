---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-212316
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1776, part 4 of 4: contracts and the architecture lint

Source: ./source.md
Goal: A changed plan is reported even when the ledger has no start line, the architecture lint fails on what it cannot read and on the redefinitions it claims to catch, the constant registry says truthfully who reads it, and all 27 audit statements have a recorded place.

## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 4, the last one. Parts 1, 2 and 3 merged as pull requests 2035, 2042 and 2050.
- No guard or check is removed or made weaker: Makefile Check 11, every arch_lint rule and the `arch-lint: allow-duplicate` opt-out keep working, and no check is narrowed.
- Nothing under `src/superclaude/execution/` changes; its removal waits for the owner.
- No file is removed, moved or merged, and no name in `superclaude.contracts.__all__` changes.
- The pull request names issue 1776 with `Refs`, not `Fixes`, because statements C-1221, C-1222 and C-0870 stay open.
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.

## Phase 1: Ledger check

## Task 1: Report a changed plan when the ledger has records but no start line

Statement C-0739. In `measure_package` of `src/superclaude/contracts/progress.py` the pin is compared only `if ledger.started`, so a ledger with verdict lines and no `T<id>: start` line is measured against a changed plan or source without a conflict. Compare the pin whenever the ledger has any task record (`ledger.task_ids`); a ledger with only a header and a `PLAN:` line keeps today's answer, because a plan may still be re-pinned then. A ledger with task records and no pin is `ledger-nonconforming`, as a started one already is. Add the tests to `tests/test_progress.py`.

Covers: REQ-1776002

Acceptance criteria:
- A ledger with a verdict line, no start line and a `PLAN:` line for another plan text gives `conflict` with reason `plan-changed`; with another source text, `source-changed`. These tests fail before the change and pass after it.
- A ledger with only a header and an old `PLAN:` line is still `ok`.
- A ledger with a verdict line, no start line and no `PLAN:` line gives `unknown` with reason `ledger-nonconforming`; this test fails before the change and passes after it. (R1:F1)
- `uv run pytest tests/test_progress.py tests/observe tests/sweep -q` passes; the callers in `src/superclaude/cli/sweep/` and `src/superclaude/cli/observe/sweepfile.py` need no change.

## Phase 2: Architecture lint

## Task 2: Fail on unreadable files and catch the missed redefinitions

In `src/superclaude/tools/arch_lint.py`. Statement C-0846: `scan_file` returns no violation when a file cannot be read, decoded or parsed. Return one violation instead (catching `OSError`, `UnicodeDecodeError`, `SyntaxError` and `ValueError`), with a message that says the file could not be checked, not that a constant was redefined; `main` then exits 1. Statement C-0847: also flag a `def` or `async def` named like a canonical name, a canonical name anywhere inside a tuple, list or starred assignment target, and a string literal equal to a `ROADMAP_ENTITY_ID_FAMILIES` body, keeping the docstring skip and the opt-out marker for the new cases. Update the module docstring to match. Add the tests to `tests/contracts/test_arch_lint.py`.

Covers: REQ-1776002

Acceptance criteria:
- A file with a syntax error and a file that is not UTF-8 each give a violation and exit code 1; `scan_file` on a missing path gives one violation (R1:F2).
- A `def`, an `async def` and tuple, list and starred targets with a canonical name (R1:F2), and an entity-family literal, are each flagged; with the opt-out marker they are not.
- The new tests that expect a violation fail before the change, all new tests pass after it (R1:F3), and every existing test in the file still passes.
- `uv run pytest tests/contracts/test_arch_lint.py -q` and `make lint-architecture` pass with Check 11 green and the Makefile unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/tools/arch_lint.py:251

## Phase 3: Registry

## Task 3: Say who reads the constant registry

Statement C-0738: the registry has no runtime consumer, yet lint Check 11 guards it. Removing the registry would remove that check, which this work may not do, so the constants and the check stay. In `src/superclaude/contracts/__init__.py`, say in the module docstring that no runtime module reads these constants, that `superclaude.tools.arch_lint` and its tests do, and that they are kept because Check 11 guards them; correct the comments that name `spec_parser` or `structural_checkers` as current consumers. Only comments and docstrings change. Record the search behind the statement in `./artifacts/t3-consumer-search.md`.

Covers: REQ-1776002

Acceptance criteria:
- The artifact holds the search for each name in `__all__` over `src/` outside the contracts module and what it found.
- The docstring and comments name no consumer that does not exist in the repository.
- The diff of the file changes only comments and docstrings, and `uv run pytest tests/contracts -q` passes.

## Phase 4: Record

## Task 4: Write the statement outcomes for the pull request and run the checks

Depends on: Task 1
Depends on: Task 2
Depends on: Task 3

Write `./artifacts/pr-description.md`, the text the pull request description is built from. It holds one line for each of the 27 statements of the issue's Findings list, copying the lines for parts 1 to 3 from `.dev/issues/1776/pr-body-p3b.md`, with the part 3 lines naming commits d688229002 and e74d03a731; C-1221, C-1222 and C-0870 stay `open: removal waits for the owner's decision that the old execution engine is retired`; C-0739, C-0846 and C-0847 are fixed with `commit: pending` until the commit exists; C-0738 is `kept: no runtime module reads the registry, and lint Check 11 guards it; the comments now say so`. It states that this part removes, moves or merges no file, holds the line `Refs IronbellyOrg/IronClaude#1776`, and one line for each changed file outside the source's allowed list with the reason. The pull request itself is opened later with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`, not by this task.

Covers: REQ-1776001, REQ-1776003, REQ-1776004, REQ-1776005, REQ-1776006

Acceptance criteria:
- The artifact holds exactly 27 statement lines, one per C-number.
- It names issue 1776 on exactly one line, with `Refs`, and names `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`.
- `uv run python -c 'import superclaude; print(superclaude.__version__)'` prints the version of `pyproject.toml`.
- `uv run pytest tests/unit tests/integration tests/contracts tests/test_progress.py tests/observe tests/sweep -q`, `make lint` and `make sync-dev && make verify-sync` pass; `git status --short` lists, outside `.dev/`, only the files named by these tasks (M2).
