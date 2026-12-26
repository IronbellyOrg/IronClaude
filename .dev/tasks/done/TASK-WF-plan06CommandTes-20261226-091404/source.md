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

## Review of the first plan (2026-12-26): what the new plan must fix and must not repeat

The first plan for this part (`TASK-WF-plan06CommandTes-20261226-064835`) failed its review: `.dev/reflect/pre-plan06CommandTes-20261226070537/REPORT.md`, 5 blocking findings and 2 Medium findings after the citation check. The new plan keeps the first plan's design (eight tasks, the same six test files, the same tests) and changes what the findings name. Line numbers of test files below are those of the files before any edit.

### Blocking findings the new plan fixes

- B1, the two closing checks of the `--no-mcp` task could not pass on a correct change. A search of `tests/cli/eval/test_no_mcp_skip.py` for the bare text `no-pty` also hits docstring lines 17, 187 and 225 of other tests, which the task must not edit; and a check that the file's diff "shows neither `--suites-dir` nor a replacement of `_run_one_spec`" also sees the removed lines, which hold both. Fix: search for the quoted forms `"--suites-dir"` and `"--no-pty"` (today only at lines 548 and 553, inside the test that is rewritten), and check the test file as it is after the temporary edits are undone, not the diff.
- B2, the check for "no new `t04_11_` folder" compared two counts of the shared folder `/tmp/eval-runs` taken hours apart. The baseline run of the old smoke test adds a folder itself, another checkout can add one at any time, and equal counts can hide a new name. Fix: no count comparison. Right before the run that is checked, create a marker file; after the run, capture one command that prints only the `t04_11_` entries newer than the marker (`find /tmp/eval-runs -maxdepth 1 -name 't04_11_*' -newer <marker>`) and require that it prints no line. Say what happens when a line is printed.
- B3, the full requirements say that acceptance runs use a temporary HOME, with `UV_CACHE_DIR` set when `uv run` needs it (`.dev/brainstorms/20261225-053020-issue-1763-eval-harness/merged-requirements.md` line 106; `.dev/issues/1763/design-spec.md` line 112). The first plan had no such step. Fix: every recorded pytest run starts with `env HOME=<a new temporary folder> UV_CACHE_DIR=<the uv cache folder, read before HOME changes>`, so the evidence shows both in its command line. Tried on this checkout on 2026-12-26: `env HOME=<temporary folder> UV_CACHE_DIR=/home/coder/.cache/uv uv run superclaude --version` exits 0.
- B4, the check for "Only allowed files changed" looked at the folders `src`, `tests` and `docs` only. Fix: record the status of the whole repository before the first edit and at the end; the tracked files that changed are exactly the six allowed files, and every new untracked entry is named and is under this package's folder or a review folder.
- B6, the strict expected-failure test did not look at the state of the result row, so a setup error, a timeout or a row that never ran would raise the accepted `AssertionError` and be reported as the expected failure. The full requirements say: "Any exit code other than 0 or 1, a parse failure or a setup failure calls `pytest.fail`" (merged requirements, line 234). Fix: before its one assertion the test calls `pytest.fail` unless the row has status `PASS` (the evaluation ran although `--no-mcp` was given: the fault the marker records) or is `SKIPPED` with a reason that starts with `capability_gate:`. One more recorded run, with a substitute executor that raises, shows the test reported FAILED and not as an expected failure.

### Medium findings the new plan must not repeat

- M3, text that describes the removed guards was not listed for rewrite and the closing search did not look for it: `tests/cli/eval/test_retention_policy.py` lines 22 to 25 (the module "reuses" the forward-dependency probe), its section comments at lines 60 and 365 ("forward-dep"), and the module docstring of `tests/cli/eval/test_exit_codes.py` (lines 1 to 5 say all four exit codes are pinned by starting the program). The new plan names them and its closing search also looks for `forward-dep`.
- M4, the first plan said that a `pytest.skip` at import time "skips the whole file". Without `allow_module_level=True` pytest reports a collection error for the file. The new plan and the pull request notes say that a missing program makes the whole file fail at collection.

### Remarks of the review that lost their evidence in the citation check

These four are not findings (the cited lines did not show what was claimed). The new plan words the points so that they hold either way.

- The check of the full run of `tests/cli/eval` must not assume that the `--no-mcp` test is the only expected failure of that folder: other, unchanged tests may report one for reasons of the machine.
- Criteria must not ask an evidence file for test names that the planned command does not print: `-rs` prints file, line and reason of a skip, and a quiet run prints no name of a passed test.
- The `except KeyboardInterrupt` around the in-process run only covers an interrupt raised outside the command's own handling; the plan must not call it the guard for an interrupt inside the command.
- A search that finds nothing ends with exit code 1, and the evidence summary then shows `exit code: 1` and `result: fail`; a criterion that wants "nothing found" must say that this is the wanted outcome.

### Notes of the review, taken over

- The 5 second default of the disk watcher is at `src/superclaude/cli/eval/disk_budget.py` lines 128 to 131; line 216 is the class line.
- The goal must not say that a missing program skips "only the tests that start it": the smoke test starts the program through `uv run` and has no such skip.
- This part merges last (the coordinator's step).
- The number of old `t04_11_` folders changes (127 on 2026-12-26); the plan gives no number.
- Issue 1763's common acceptance lines `make sync-dev && make verify-sync` and "each fixed finding carries its commit in the pull request text" are carried.

## Revision 1

- Replaces package: TASK-WF-plan06CommandTes-20261226-075914 (archived under .dev/tasks/archive/TASK-WF-plan06CommandTes-20261226-075914/)
- Review report: .dev/reflect/pre-plan06CommandTes-20261226081000/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan06CommandTes-20261226-090411 (archived under .dev/tasks/archive/TASK-WF-plan06CommandTes-20261226-090411/)
- Review report: .dev/reflect/rereview3-plan06CommandTes-20261226/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
