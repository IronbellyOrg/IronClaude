# The command tests run, can fail, and clean up after themselves

## In plain words

Background: Several tests of `superclaude eval run` never run: they skip themselves while waiting for a piece of code (task T04.10) that was never written, and two test files skip as a whole when the program is not installed. One test for the option `--no-mcp` (skip evaluations that need a remote tool server) could not detect the missing feature even if it ran. And the smoke test leaves a folder behind in `/tmp/eval-runs` on every run. This part makes those tests real, with a substitute executor instead of a real one. It is part 6 of seven of issue 1763.
What each answer does: No answer needed.
Risks: The test for an interrupted run sends a real interrupt signal inside the test process. It first checks that the harness's own handler is installed, sends the signal to the main thread by name, and limits every wait, so it cannot stop the test run itself. The `--no-mcp` test is recorded as an expected failure, because the feature itself is not part of this run.

Parent: issue 1763. Audit findings: C-1044, C-1045, C-1046, C-1089, C-1036, C-1049. Estimated size: about 6 hours (an estimate, not measured). If the plan estimates more than 8 hours, the `--no-mcp` test (C-1036) is split off as its own part; it then needs only part 1.
Full requirements: `.dev/brainstorms/20261225-053020-issue-1763-eval-harness/merged-requirements.md`, "Deliverable 6". Fixtures: `.dev/issues/1763/design-spec.md`, section 2.6.

## What it delivers

1. One shared helper `run_eval_cli` in `tests/cli/eval/conftest.py` replaces two copies. It looks for the program when a test uses it, so a missing program skips only the tests that need it, not whole files.
2. The tests for exit code 1 (a failed run), exit code 3 (an interrupted run) and the disk budget run inside the test process with the substitute executor (`inject_executor`). The tests for exit codes 0 and 2 and the smoke test stay real program runs.
3. The guards that wait for task T04.10 are removed from `test_exit_codes.py`, `test_retention_policy.py`, `test_no_mcp_skip.py`, `test_no_pty_exclusion.py` and `test_single_command.py` (all under `tests/cli/eval/`), with the text that describes them.
4. The `--no-mcp` test is marked as a strict expected failure that names finding C-0421 and issue 1703. It uses the substitute executor on a small suite with one evaluation that needs a remote tool server, reads standard output only, expects a skip reason that starts with `capability_gate:`, and calls `pytest.fail` on any exit code other than 0 or 1, so a broken command line cannot hide behind the expected failure.
5. The smoke test uses the existing self-cleaning folder fixture `allowlisted_output_dir`.

Proof for revived tests: the product code they check is already correct, so the pull request records two things for each: the skip today, and a run where the named product line is broken on purpose, the test goes red, and the line is restored.

Not included: connecting `--no-mcp`; rewriting the old test `test_keep_home_true_preserves_per_eval_homes_on_pass` (it only loses its dead guard; a kept HOME is checked in part 5).

## Acceptance checks

- `uv run pytest tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py tests/cli/eval/test_no_mcp_skip.py -rs` shows no skipped test on a machine with the program installed.
- A search of `tests/cli/eval/` for `_t0410_missing` finds nothing.
- `/tmp/eval-runs` holds no new `t04_11_` folder after the smoke test.
- The `--no-mcp` test is reported as an expected failure, and an unexpected pass is an error.
- `uv run pytest tests/cli/eval -q` and `make lint` pass. Only allowed files changed.
- The pull request has one line for each of the six findings and says "Refs" with this sub-issue's number.

## Tests that fail (or are skipped) before the change

| Test and file (under `tests/cli/eval/`) | It asserts | State today |
|---|---|---|
| `test_modules_import_without_the_program`, `test_exit_codes.py` | With no program to be found, both test files still import; a raised skip counts as a failure | Fails: the import raises a skip outside a test |
| `test_exit_code_1_failing_run` (FAIL, ERRORED, TIMEOUT, XPASS, and an executor that raises), same file | Exit code 1 in every case. Proof: break `commands.py` line 2014 | Skipped |
| `test_exit_code_3_interrupted_run`, same file | A real interrupt signal sent to the main thread gives exit code 3. Proof: break `commands.py` line 2001 | Skipped |
| `test_cli_emits_retention_advice_on_disk_budget_breach`, `test_retention_policy.py` | The executor writes 2 MB into the run folder; the breach file appears within a time limit; exit code 2; the advice is on stderr. Proof: break `commands.py` line 2012 | Skipped |
| `test_eval_run_no_mcp_skips_mcp_evals_end_to_end`, `test_no_mcp_skip.py` | The skip reason of point 4; reported as an expected failure | Skipped: its probe looks for text that is not there |
| `test_smoke_uses_the_self_cleaning_folder`, `test_single_command.py` | The smoke test takes the `allowlisted_output_dir` fixture | Fails: it builds its own folder and never removes it |

## Needs first

Part 1 (the shared fixtures, and the same files `conftest.py` and `test_no_pty_exclusion.py`).

## Parallel or not

It may be built beside parts 2, 3, 4, 5 and 7 once part 1 is merged. It merges last.
