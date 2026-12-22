---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-014226
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Postpone eval run folder creation until suite and eval selection are validated

Source: ./source.md
Goal: `superclaude eval run` rejects an unknown suite, a suite that fails to load, or an unknown eval id with exit code 2 before it creates the per-run folder or its homes child, while valid runs, the scratch-root checks and the hook-coverage gate behave as before.

## Constraints

- Change only `src/superclaude/cli/eval/commands.py` and `tests/cli/eval/test_eval_run.py`; do not touch `resolve_scratch_root`, `compose_run_dir`, `coverage_gate`, `SuiteLoader` or the exit-code constants.
- Postpone creation; never delete folders after a rejection (a deletion could remove output shared with another run).
- Tests stay model-free: they use the `--no-pty` path, the real suite file or a tiny manifest written into `tmp_path`, and no live model call.
- Do not edit the fixture copy under `.dev/eval-workspaces/sc-troubleshoot/evals/fixtures/real-bug-scratch-root/commands.py` or the unrelated `eval_run` in `src/superclaude/cli/recommend/commands.py`.

## Phase 1: Allocate run folders only after selection is validated

## Task 1: Move suite and eval-id validation ahead of the run and homes folder creation in eval_run

Edit the function `eval_run` in `src/superclaude/cli/eval/commands.py`. Keep the output-root validation block (the `try` that calls `resolve_scratch_root` and `compose_run_dir`, which writes nothing) first, so a scratch-root violation is still reported first. Directly after it, run the existing suite block unchanged in behavior: `resolve_suite_manifest` (SuiteNotFound exit), `SuiteLoader().load` (SuiteLoaderError exit) and the `--eval` filtering (EvalNotFound exit). Only after that block, run `resolved_run_dir.mkdir(parents=True, exist_ok=True)`, define `home_root`, build `runtime_allowed` and `runtime_config`, and run `home_root.mkdir(parents=True, exist_ok=True)` in that order, so the allowlist still contains the run folder and homes path before the homes folder is created. The hook-coverage gate (`coverage_gate` with `output_dir=resolved_run_dir`) stays after these mkdir calls. Update the H5a ordering comments next to the moved code so they describe the new order. The only dependents of `eval_run` are tests: `tests/cli/eval/test_no_mcp_skip.py` (`_no_mcp_runtime_wired`, `test_eval_run_no_mcp_skips_mcp_evals_end_to_end`) run valid selections and must keep passing.

Acceptance criteria:
- In `src/superclaude/cli/eval/commands.py` no `mkdir` call for the run folder or homes folder is reachable before suite resolution, suite load and eval-id filtering have passed; the `mkdir` calls come after the EvalNotFound check.
- The scratch-root validation still comes first, and an output directory outside the allowlist still exits with `SCRATCH_ROOT_VIOLATION_EXIT_CODE`.
- The allowlist extension (`runtime_allowed`) still happens before the homes `mkdir`, and `coverage_gate` still receives an existing run folder.
- `uv run pytest tests/cli/eval/test_eval_run.py tests/cli/eval/test_no_mcp_skip.py tests/cli/eval/test_coverage_gate_integration.py tests/cli/eval/test_home_isolation_extend.py -q` passes after the change (R1:M-3; valid runs still create their folders and summaries).
- The diff changes only the order of the existing statements in `eval_run` and the comments next to them; no exit code or message text changes.

## Phase 2: Pin the rejection paths with regression tests

## Task 2: Assert that an unknown suite creates no output folders

Depends on: Task 1

Edit `test_suite_not_found_exits_2` in `tests/cli/eval/test_eval_run.py` (it uses the `allowlisted_output_dir` fixture and passes `--output-dir allowlisted_output_dir / "sn"`). Keep the existing exit-code (`SUITE_NOT_FOUND_EXIT_CODE`) and `SuiteNotFound` stderr assertions and add an assertion on the test's own output root: the path `allowlisted_output_dir / "sn"` must not exist after the invocation, so neither the run folder (`.dev/eval-runs/<date>/<run-id>`) nor its `homes` child was created. Use the test's own subtree, not a snapshot of the shared scratch root, because the shared fixture deliberately ignores other test workers' folders.

Acceptance criteria:
- `test_suite_not_found_exits_2` still asserts exit code 2 and `SuiteNotFound` in stderr, and now asserts the output root passed with `--output-dir` does not exist after the run.
- Running the test against the pre-change `commands.py` (with Task 1 reverted) fails on the new assertion, so it pins the defect.

## Task 3: Assert that an unknown eval id creates no output folders

Depends on: Task 1

Edit `test_unknown_eval_id_exits_2` in `tests/cli/eval/test_eval_run.py` (it passes `--eval E9999` for `REAL_SUITE_PATH` with `--output-dir allowlisted_output_dir / "en"`). Keep the existing `EVAL_NOT_FOUND_EXIT_CODE` and `EvalNotFound` assertions and add an assertion that `allowlisted_output_dir / "en"` does not exist after the invocation.

Acceptance criteria:
- `test_unknown_eval_id_exits_2` still asserts exit code 2 and `EvalNotFound` in stderr, and now asserts the output root passed with `--output-dir` does not exist after the run.
- The new assertion fails against the pre-change ordering and passes after Task 1.

## Task 4: Add a test that a suite that fails to load creates no output folders

Depends on: Task 1

Add a new test next to the two rejection tests in `tests/cli/eval/test_eval_run.py`, named `test_suite_load_error_exits_2_and_creates_no_folders`. Write a minimal invalid manifest file (a YAML file with no `name` key, for example one line of `not_a_suite: true`) into `tmp_path`, invoke `eval_group` with `run --suite <that file> --no-pty --output-dir allowlisted_output_dir / "le"`, and assert the exit code is `SUITE_LOADER_ERROR_EXIT_CODE` (import it from `superclaude.cli.eval.loader`, as `tests/cli/eval/test_schema_id_rejection.py` does), that the stderr names the loader error, and that `allowlisted_output_dir / "le"` does not exist. The test uses no model and no PTY.

Acceptance criteria:
- The new test passes after Task 1 and fails if the run folder is created before the suite is loaded.
- The test writes its manifest only under `tmp_path` and its output root only under the `allowlisted_output_dir` fixture subtree, and runs no model call.

## Phase 3: Keep the existing safety checks pinned

## Task 5: Assert that the scratch-root violation still writes nothing and still wins over a bad suite

Depends on: Task 1

Edit `test_output_dir_outside_allowlist_exits_scratch_root_violation` in `tests/cli/eval/test_eval_run.py` to also assert that its rejected `--output-dir` (`tmp_path / "rogue"`) does not exist after the invocation. Add one new test, `test_scratch_root_violation_wins_over_unknown_suite`, that passes both an output directory outside the allowlist (`tmp_path / "rogue2"`) and an unknown suite name, and asserts that the exit code is `SCRATCH_ROOT_VIOLATION_EXIT_CODE`, that stderr mentions the scratch-root banner (lower-case `scratch-root`), that `SuiteNotFound` does not appear in stderr, and that `tmp_path / "rogue2"` does not exist. Leave `test_run_real_suite_no_pty_skips_e1_and_exits_clean` and `test_run_anchors_output_via_compose_run_dir` unchanged: they are the guards that a valid run still creates its folders and summary files.

Acceptance criteria:
- `test_output_dir_outside_allowlist_exits_scratch_root_violation` asserts the rogue output directory was not created, and `test_scratch_root_violation_wins_over_unknown_suite` asserts the scratch-root exit code and message take precedence over the suite error with nothing written.
- `uv run pytest tests/cli/eval/test_eval_run.py -q` passes, including the unchanged valid-run tests, and `uv run ruff check src/superclaude/cli/eval/commands.py tests/cli/eval/test_eval_run.py` reports no new errors, `uv run ruff format --check src/superclaude/cli/eval/commands.py tests/cli/eval/test_eval_run.py` passes (R1:M-2), and `uv run mypy src/superclaude/cli/eval/commands.py` reports no error that the file did not already have before Task 1 (R1:M-1).
