---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-addAVerboseFlagT-20261201-040459
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Print each doctor check name before its result under --verbose

Source: ./source.md
Goal: `superclaude doctor --verbose` prints a line naming each health check before that check's result line; without `--verbose` the output is unchanged.

## Constraints

- Scratch plan for evidence only (issue 898); it is never implemented.
- The `--verbose` option already exists on the `doctor` command, so the change extends it rather than adding a second flag.

## Phase 1: Verbose check-name output

## Task 1: Print the check name before its result in the doctor command

In `src/superclaude/cli/main.py`, the `doctor` command (around lines 503 to 534) loops over `results["checks"]` and prints `check["name"]` together with its status symbol. When `verbose` is true, print a line naming the check before the status line. `run_doctor` in `src/superclaude/cli/doctor.py` already takes `verbose` and needs no change.

Acceptance criteria:
- With `--verbose`, each check's name appears on its own line before that check's result line.
- Without `--verbose`, the output is identical to today's.

## Task 2: Add one test for the verbose output

Depends on: Task 1

Add one test to `tests/unit/test_cli_doctor.py` that runs `doctor --verbose` through click's test runner and asserts that each check name appears before its result line.

Acceptance criteria:
- The new test passes with `uv run pytest tests/unit/test_cli_doctor.py -v`.
- The existing tests in that file still pass.
