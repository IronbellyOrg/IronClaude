---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-020800
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Name the calling command in the eval coverage-gate failure message

Source: ./source.md
Goal: `eval run` prints `eval run:` as the first word of its coverage-gate failure message, `eval doctor --check-coverage` keeps `eval doctor:`, and the roster lines, exit code 2 and gate order are unchanged, with a model-free test and the testing guide updated to match.

## Constraints

- Change only `src/superclaude/cli/eval/commands.py`, `tests/cli/eval/test_coverage_gate_integration.py` and `docs/testing/v5.0.0/user/D15-eval-harness.md`; none of them is mirrored under `.claude/`, so no sync step is needed.
- Coverage policy stays as it is: do not change `src/superclaude/cli/eval/coverage.py`, the exit code, the gate position before worker dispatch, the `coverage_missing:` artifacts, the other `eval doctor:` messages in `commands.py`, or how a corrupt `~/.claude/settings.json` is reported.
- Tests stay model-free: they use click's CliRunner and the existing fixtures, with no live model run.
- Out of scope: the fixture copy of the helper under `.dev/eval-workspaces/`, `docs/testing/v6.4.0/user/D11-eval-harness.md`, `docs/testing/master-51f0c9a1/user/D11-eval-harness.md` and `docs/testing/v5.0.0/post-release-report.md`.

## Phase 1: Name the calling command in the shared message

## Task 1: Give the coverage-failure formatter a command label and pass it from both callers

Covers: REQ-560001, REQ-560002, REQ-560003

Edit `src/superclaude/cli/eval/commands.py`. The helper `_format_coverage_missing_roster` (lines 642-647) builds its first line from the fixed text `eval doctor: coverage gate FAILED — uncovered matcher patterns:` and has no way to know which command called it. Add a required second parameter `command: str` after `result`, build the first line as `f"{command}: coverage gate FAILED — uncovered matcher patterns:"`, keep the loop that appends `  - {m.event}: {m.pattern}` lines and the final join unchanged, and adjust the one-line docstring to say the first line carries the calling command's label. Update its two callers in the same file: the `doctor` command (call at line 920) passes `"eval doctor"` and `eval_run` (call at line 1828) passes `"eval run"`. A Grep of `src/` and `tests/` found no other caller. Leave the other `eval doctor:` messages in this file (lines 499, 518, 602, 856, 876, 879 and 911) as they are, because they belong to doctor-only paths.

Acceptance criteria:
- An `eval run` coverage failure prints `eval run: coverage gate FAILED — uncovered matcher patterns:` as its first stderr line, and `eval doctor --check-coverage` still prints `eval doctor: coverage gate FAILED — uncovered matcher patterns:` as its first line.
- The roster lines `  - {event}: {pattern}`, exit code 2 (`COVERAGE_GATE_FAILED_EXIT_CODE`), the gate running before worker dispatch in `eval_run`, and the `coverage_missing:` artifacts behave as before; the diff of `src/superclaude/cli/eval/commands.py` shows only the helper's signature, first line and docstring plus the two call arguments (B1: `ruff format` may wrap the longer doctor call over 3 lines, which shifts later lines by 2).
- Both dependents still work: `doctor` (call at line 920) and `eval_run` (call at line 1828) each pass a label, and a Grep for `_format_coverage_missing_roster` in `src/` and `tests/` shows only the definition and those two calls.
- `uv run pytest tests/cli/eval/test_coverage_gate.py tests/cli/eval/test_coverage_gate_integration.py -q` still reports 34 passed, and `uv run ruff check` and `uv run ruff format --check` on `src/superclaude/cli/eval/commands.py` report no error (B1).
- Start state: none, launch path unchanged: src/superclaude/cli/eval/commands.py:1828

## Phase 2: Pin both labels with a model-free test

## Task 2: Assert each command's own label in the coverage-gate integration tests

Depends on: Task 1

Covers: REQ-560004

Edit `tests/cli/eval/test_coverage_gate_integration.py`. Its two tests that hit the failing gate only check that stderr contains `coverage gate FAILED`, so they pass with the wrong label: `test_doctor_check_coverage_fails_when_fourth_matcher_uncovered` (lines 144-163) runs `eval doctor --check-coverage` with the `SETTINGS_MISSING` fixture, and `test_run_exits_2_when_settings_has_uncovered_matcher` (lines 238-266) runs `eval run` with the same fixture and the `allowlisted_output_dir` fixture. After the existing assertions in each, add first-line checks on `result.stderr`: in the doctor test assert the first line starts with `eval doctor: coverage gate FAILED`, and in the run test assert the first line starts with `eval run: coverage gate FAILED` and that `eval doctor:` does not appear anywhere in stderr. Keep every existing assertion (exit code `COVERAGE_GATE_FAILED_EXIT_CODE`, the `coverage gate FAILED` substring, `UNCOVERED_PATTERN`) and use only the existing fixtures and CliRunner, so no model runs and coverage enforcement is not weakened.

Acceptance criteria:
- The run test fails if `eval run` prints the doctor label, and the doctor test fails if `eval doctor --check-coverage` prints the run label; the two expected first-line prefixes differ, so one fixed label in the helper cannot satisfy both tests.
- All existing assertions in both tests are kept, including the exit code 2 check and the uncovered-pattern check, and the roster split on `uncovered matcher patterns:` at line 191 still passes.
- The tests run with click's CliRunner and the existing `clean_host`, `allowlisted_output_dir`, `SETTINGS_MISSING` and `SUITE_FIXTURE` fixtures only; no subprocess, no live Claude process.
- `uv run pytest tests/cli/eval/test_coverage_gate.py tests/cli/eval/test_coverage_gate_integration.py -q` passes with 34 tests, and `uv run ruff check` and `uv run ruff format --check` on `tests/cli/eval/test_coverage_gate_integration.py` report no error (B1).
- After `make sync-dev` (this worktree has no `.claude/` mirrors, which the audit and hook-sync tests expect), `make test` (runs `uv run pytest`) and `make lint` (runs `lint-architecture`, then `uv run ruff check .`) are run once Task 2's edits are made, because Task 2 is the last task that touches code (B2). Before Task 1, run `make sync-dev` and `make test` and save the ids of any failing tests; the check passes when no failing test id is new compared with that saved list, and `make lint` reports no new error (R1:F1). No repository gate runs a type checker (R1:F1).

## Phase 3: Correct the testing guide

## Task 3: Update the D15 testing guide's expected `eval run` message and its historical note

Depends on: Task 1

Covers: REQ-560005

Edit `docs/testing/v5.0.0/user/D15-eval-harness.md`; do not run any command from the guide. Make four edits. First, the bullet at line 28 (under the observed-as-coded list) says the `eval run` coverage-gate failure message starts with `eval doctor:`; reword it as a historical note that the message started with `eval doctor:` in the 5.0.0 release as first observed because one formatter served both commands (`commands.py:642-647,1828`) and that it now starts with `eval run:` (issue 560). Second, in the Step 13 expected-output block (lines 445-450) change only line 448 to `eval run: coverage gate FAILED — uncovered matcher patterns:`. Third, at the end of the paragraph at line 459 replace the sentence `Observed-as-coded: the message starts with `eval doctor:`.` with a sentence saying the message starts with `eval run:` and that before issue 560 it read `eval doctor:`. Fourth, in the source cite at line 461 check that `message commands.py:642-647` still matches the helper's lines after Task 1 and correct it if it moved, and do the same for the gate cite `commands.py:1813-1829` (B1). Leave the doctor rows (for example line 543) and every other step unchanged, and do not claim a new manual run or any change to coverage policy.

Acceptance criteria:
- Line 448 of the guide reads `eval run: coverage gate FAILED — uncovered matcher patterns:` and lines 445-450 otherwise keep their text, so the expected output for `eval run` now names `eval run` (REQ-560005).
- Every remaining mention of `eval run` starting with `eval doctor:` in the guide is worded as history tied to the 5.0.0 release or issue 560; the doctor-row expectations such as line 543 still say `eval doctor:`.
- The source cite at line 461 gives the helper's real lines in `src/superclaude/cli/eval/commands.py` (Read after Task 1), and the gate cite `commands.py:1813-1829` is re-read after Task 1 and corrected if the format wrap shifted it (B1).
- The guide's text does not state that a new manual test was run and does not describe any change to coverage policy.
