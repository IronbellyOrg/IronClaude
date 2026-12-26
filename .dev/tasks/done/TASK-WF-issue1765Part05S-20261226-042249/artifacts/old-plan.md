---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1765Part05S-20261226-041617
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Swarm run: report failed and partial runs in the exit code, and record real times (issue 1765, part 05)

Source: ./source.md
Goal: `superclaude swarm run`, new and resumed, exits 0 only for a run whose status is `success`, 3 for `partial` and 1 for `failed`, prints one line on the error output for 3 and 1, and writes the start time, finish time and elapsed time of the attempt into `return-contract.yaml`; the two skills that read the exit code are corrected in the same change.

## Constraints

- Scope is deliverable D5 of the source only (findings C-0466, C-0467). No change for any other deliverable, no new command option, no new field in the job record or the result file. `swarm status` keeps its own exit rule (`src/superclaude/cli/swarm/commands.py` lines 3513 to 3514). The background launcher keeps exit 0 for "launched" (line 1544), and the interrupted exit 130 (line 2443) is not touched.
- Line numbers in this plan were read at commit `8188dc558`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only; Reference 3 holds the current ones.
- The exit codes and the two skill texts land in the same commit and the same pull request (source: "never separated").
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, or a patched `dispatch_wave1` (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-issue1765Part05S-20261226-031152 -- <the pytest command>`. Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares.
- Only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `make lint`, `make sync-dev` and `make verify-sync` (a skill file changes) and the full test run are the executor's gate before the single commit (rule R3). Only the `src/` side of a skill is staged; nothing under `.claude/` is staged.
- An existing test that pins exit 0 for a run that did not succeed is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4). Reference 3 of the source lists the 38 measured tests; a fake dispatch that returns no workers is changed to return successful workers, and its assertion is not weakened.
- Old job records (rule R5): nothing is added to `manifest.json`; `contract_version` stays `"1.0"`; resume never rewrites the job record.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6): under `docs/swarm` only the passages the source lists are corrected, each at its current line number and only when the code change makes it wrong (Task 6). A passage outside that list is never edited; Task 7 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` (approver `COORD-IronClaude, 2026-12-26`) and the raised counts in `tests/ci_support/test_selection_check.py` line 1697, in the same commit. This plan adds no test to such a module (Task 7 checks it).
- A generated record of more than 1000 lines is not committed; Task 7 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. The pull request text says "Refs #1765 (part 05)" and uses no closing word.

## Phase 1: The exit code reports the run's status

## Task 1: Add the status-to-code table and use it for new runs

In `src/superclaude/cli/swarm/commands.py`. Source: Reference 1 items 1 and 2; Reference 2 section D5, design decision items 1 to 3; finding C-0467; the failing-first rows for `test_commands_run.py` (reused folder) and `test_done_sentinel.py` (order) (review finding F1).

- Next to `EXIT_OK`, `EXIT_INVALID`, `EXIT_USAGE` (lines 222 to 224) add `EXIT_PARTIAL: int = 3` and one table `RUN_STATUS_EXIT_CODES` with exactly one entry per value of `ResultStatus` (`src/superclaude/cli/swarm/models.py` line 68): `success` gives `EXIT_OK`, `partial` gives `EXIT_PARTIAL`, `failed` gives `EXIT_INVALID`.
- Add one helper, `_exit_run(contract, output_dir)`. With a result it looks the code up in the table; for a code other than 0 it prints on the error output exactly `swarm run: status=<status> succeeded=<M>/<N>; see <contract path>`, where M is `contract.workers_succeeded`, N is `contract.workers_requested` and the path is `(output_dir / RESULT_CONTRACT_FILENAME).resolve()`; then it raises `click.exceptions.Exit(code)`. With no result (`contract is None`) it prints nothing and exits with `EXIT_OK`, as today: that case is not reachable for an accepted run since part 04 (line 2467) and the helper never names a result file that was not written.
- The new run uses the helper in place of `raise click.exceptions.Exit(EXIT_OK)` at line 2594, with `result_contract` and `state_output_dir`. The line on the standard output (`swarm run: dispatched job (...)`, lines 2589 to 2593) stays as it is and is still printed for every status.

Write the tests first, in `tests/swarm/test_commands_run.py`, with a patched `dispatch_wave1` that returns three workers of chosen statuses (the way `test_completion_uses_reduced_status_and_order`, line 1000, builds them).

- Default status rule, three requested workers: 3 succeeded gives exit 0 and no `status=` line on the error output; 2 succeeded gives exit 3; 1 succeeded and 0 succeeded give exit 1. For 3 and 1 the error output holds the exact line with the right status, M, N and the path of `return-contract.yaml` in the run's folder; that file exists and its `job_id` is the job of this run. The standard output line is present in every case. The 3-of-3 case passes today and is its own case; the others fail today (exit 0, no line).
- The table: its keys equal `typing.get_args(ResultStatus)`, its values are 0, 3 and 1, and `EXIT_PARTIAL == 3`. Fails today (the names do not exist).
- A custom status rule: a job whose `status_policy` has `floor` 1 and `partial_threshold` 1 (`determine_status`, `src/superclaude/cli/swarm/reduce.py` line 157, uses the larger of the two at line 212), with 1 of 3 workers succeeded, exits 3 and its result file says `partial`; the same workers under the default rule exit 1. Fails today (exit 0).
- `tests/swarm/test_commands_run.py`, reused folder: the folder already holds a result file and a `done.json` of an older job (another `job_id`, status `success`). A new run there that ends success, partial or failed exits 0, 3 or 1; for 3 and 1 the error line names the result file in that folder and that file's `job_id` is the new job; for 0 there is no `status=` line; `done.json` afterwards holds the new run's status. The partial and failed cases fail today (exit 0); the success case passes today and is its own case. (review finding F1)
- `tests/swarm/test_done_sentinel.py`, order: for a partial run and a failed run (patched dispatch), the result file is written first, then the `terminal` state, then `done.json`, and the exit code is 3 or 1. The order is recorded by wrapping `emit_contract`, `_write_swarm_state` and `emit_done_sentinel`. The order part holds today; the test fails today on the exit code. (review finding F1)

Existing tests that pin exit 0 for a new run that did not succeed, each changed here (rule R4):

- `tests/swarm/test_commands_run.py` line 333 (`test_run_cmd_spec_file_mode_invokes_preflight_and_dispatch`) and line 430 (`test_run_cmd_target_override_propagates_to_preflight`): the fake dispatch returns one successful worker per requested worker; the assertion on exit 0 stays.
- `tests/swarm/test_commands_run.py` line 579 (`test_refactor_find_partial_handoff`): the expected code follows the case's status (1 for the two failed cases, 3 for the partial case).
- `tests/swarm/test_commands_run.py` line 1000 (`test_completion_uses_reduced_status_and_order`): 3 for `2-partial`, 1 for `0-failed`.
- `tests/swarm/test_swarm_run_inputs.py`: the fake dispatch at line 185 returns one successful worker per requested worker (tests at lines 275, 303, 352 and 428 keep their assertion).
- `tests/swarm/test_tmux_fallback.py`: the fake dispatch at line 228 returns one successful worker per requested worker (test at line 237 keeps its assertion).
- `tests/swarm/test_raw_retention.py` line 90: the expected code follows the case's worker status (1 for the three `parse-error` cases, whose one worker fails).
- `tests/swarm/test_parse_error_salvage.py` line 403 (helper `_run_job_with_one_parse_error`): with the salvage switched off the run is partial and exits 3; with it switched on the run exits 0.
- `tests/swarm/test_bare_review_parity.py` line 272 (helper `_run_cli`): the scenario `partial-with-timeout` exits 3; every other scenario exits 0.

Acceptance criteria:
- The new tests fail before the change (`./artifacts/t1-fail.md`, which names the 3-of-3 case and the reused-folder success case (review finding F1) as passing) and pass after it (`./artifacts/t1-pass.md`).
- After the change these files pass: `tests/swarm/test_commands_run.py`, `tests/swarm/test_swarm_run_inputs.py`, `tests/swarm/test_tmux_fallback.py`, `tests/swarm/test_raw_retention.py`, `tests/swarm/test_parse_error_salvage.py`, `tests/swarm/test_bare_review_parity.py`, `tests/swarm/test_done_sentinel.py` (review finding F1).
- `RUN_STATUS_EXIT_CODES` is the only place in `commands.py` that maps a run status to an exit code for `swarm run`; `swarm status` (lines 3513 to 3514) is unchanged.
- A refusal before any model is called still exits 1 or 2 with its own message and prints no `status=` line (`tests/swarm/test_preflight.py` and `tests/swarm/test_e2e_user_guide.py` pass unchanged).
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1768

## Task 2: Use the table for resumed runs

Depends on: Task 1

In `_run_resume_branch` (`src/superclaude/cli/swarm/commands.py`, definition at line 2820), the ending `raise click.exceptions.Exit(EXIT_OK)` at line 3359 is replaced by the helper `_exit_run` of Task 1, with `result_contract` and `output_path`. The line on the standard output (`swarm run --resume: ...`, lines 3353 to 3358) stays as it is. The error line has the same form as for a new run (it starts `swarm run: status=`). Source: Reference 1 item 1 ("used by new and resumed runs"); Reference 2 section D5, design decision item 1.

Write the tests first, in `tests/swarm/test_resume_crash_recovery.py`, the way `test_resume_completion_policy_status_and_order` (line 693) sets up a resume with a patched dispatch.

- A resume that ends with 3 of 3 workers succeeded exits 0 with no `status=` line; 2 of 3 exits 3; 1 of 3 and 0 of 3 exit 1. For 3 and 1 the error output holds the exact line, and the path it names is the result file this resume wrote (its `job_id` is the resumed job). The 3-of-3 case passes today and is its own case; the others fail today (exit 0).

Existing tests that pin the old behaviour for a resume, each changed here (rule R4):

- `tests/swarm/test_resume_crash_recovery.py` line 693: 1 for the cases `False-0-*`, 3 for the cases `False-2-*`; the other cases keep exit 0.
- `tests/swarm/test_battle_resume_20261120.py` lines 188 and 354: the accepted codes become `(0, 1, 3)` (source: "accept `(0, 1)`; add 3").
- `tests/swarm/test_parse_error_salvage.py`, `test_resume_with_salvage_off_keeps_the_parse_error` (line 451 on): the code expected from its resume follows the status of the resumed result.

Acceptance criteria:
- The new tests fail before the change (`./artifacts/t2-fail.md`, which names the 3-of-3 case as passing) and pass after it (`./artifacts/t2-pass.md`).
- After the change these files pass: `tests/swarm/test_resume_crash_recovery.py`, `tests/swarm/test_battle_resume_20261120.py`, `tests/swarm/test_parse_error_salvage.py`, `tests/swarm/test_resume_context.py`, `tests/swarm/test_force_relens.py`.
- A resume that is refused before it starts still exits 1 or 2 with its own message and no `status=` line.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:2820

## Task 3: The failed-start endings print the line

Depends on: Task 2

In `src/superclaude/cli/swarm/commands.py`. Source: Reference 1 item 2 and the acceptance check "The error line never names a result file that this attempt did not write"; Reference 2 section D5, design decision item 3.

- `_finish_failed_start` (line 880) returns the result it built (today it returns nothing). Its one caller is `run_cmd`, at two places.
- The empty-model-list ending (call at line 2098): right after the call, inside the same `if` block, the run ends through `_exit_run` with that result and the folder `ended_dir`. The exit line at 2135 stays for a plain refusal, which wrote no result and prints no `status=` line.
- The failed transport ending (call at line 2261): right after the call, inside `if state_output_dir is not None:`, the run ends through `_exit_run` with that result and `state_output_dir`. The exit at line 2281 stays for the case with no folder.
- Both endings therefore exit 1 as today and add the line `swarm run: status=failed succeeded=0/<N>; see <path>` after their own message.

Write the tests first.

- `tests/swarm/test_done_sentinel.py`, failed starts: `test_failed_transport_build_ends_with_a_failed_result` (line 290) and a case for the empty model list also assert the `status=failed succeeded=0/<N>` line and that the named file exists. Fails today (no line).

Acceptance criteria:
- The new tests fail before the change (`./artifacts/t3-fail.md`) and pass after it (`./artifacts/t3-pass.md`).
- After the change these files pass: `tests/swarm/test_commands_run.py`, `tests/swarm/test_done_sentinel.py`, `tests/swarm/test_inv007_empty_pool.py`, `tests/swarm/test_tmux_detached.py`, `tests/swarm/test_e2e_user_guide.py`.
- The error output of a failed start holds no proxy key and no proxy address (`test_failed_start_for_too_few_models_writes_no_key_and_no_address`, `tests/swarm/test_done_sentinel.py` line 381, passes unchanged).
- No new test is added to `tests/swarm/test_inv007_empty_pool.py` (it is marked `inv`); the empty-model-list case of this task lives in `tests/swarm/test_done_sentinel.py`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1768

## Phase 2: The result file holds real times

## Task 4: Pass start, finish and elapsed time to every result-writing call

Depends on: Task 3

In `src/superclaude/cli/swarm/commands.py`. Source: Reference 1 item 3; Reference 2 section D5, design decision item 5; finding C-0466. `reduce_wave3` (`src/superclaude/cli/swarm/reduce.py` line 536) already accepts `started`, `finished` and `elapsed_ms` and is not changed.

- Import `_utc_now_iso` from `superclaude.cli.swarm.state` at module level (`state.py` line 127; it imports only `models`, so there is no import cycle) and add a module-level name `_monotonic = time.monotonic`. Only the code of this task uses the two names, so a test can replace them without touching the dispatch clock.
- One helper, `_attempt_times(started, started_clock)`, returns the three values: `started` unchanged, `finished` from `_utc_now_iso()` (never earlier than `started`: when the wall clock went back it is set to `started`), and `elapsed_ms` as a whole number of milliseconds from `_monotonic()`, never below 0.
- New run: the start values are recorded in `run_cmd` right after the folder is claimed (line 2046) and before the first checks run, so the two failed-start endings and the normal ending share them. The `reduce_wave3` call at line 2556 gets the three values. `_finish_failed_start` takes the start values and passes the three values to its `reduce_wave3` call (line 914); both of its call sites (lines 2098 and 2261) pass them.
- Resume: the start values are recorded as the first statement of `_run_resume_branch` (line 2820) and the `reduce_wave3` call at line 3326 gets the three values. They describe the resumed attempt only; the first attempt's times are not reused.
- The launching process of a background run records nothing: its child runs `run_cmd` again and records its own times.

Write the tests first, in `tests/swarm/test_contract_emission.py`, with `commands._utc_now_iso` and `commands._monotonic` replaced by fixed sequences (for example start `2026-01-01T00:00:00Z` at clock 100.0, finish `2026-01-01T00:00:03Z` at clock 102.5).

- A new run (stub transport): the result file holds exactly those start and finish values and `elapsed_ms` 2500.
- A resumed run: the first run is made with one pair of values and the resume with another; the result file after the resume holds the resume's values.
- A failed start, in both forms (the transport cannot be built; the model list is empty): the result file holds the patched values.
- With the real clock (nothing replaced), a new run's result file has non-empty `started` and `finished`, `finished` is not before `started`, and `elapsed_ms` is a whole number of 0 or more.
- All of these fail today (`started` and `finished` are empty strings).

Acceptance criteria:
- The new tests fail before the change (`./artifacts/t4-fail.md`) and pass after it (`./artifacts/t4-pass.md`).
- After the change these files pass: `tests/swarm/test_contract_emission.py`, `tests/swarm/test_commands_run.py`, `tests/swarm/test_done_sentinel.py`, `tests/swarm/test_resume_crash_recovery.py`, `tests/swarm/test_bare_review_parity.py` and `tests/swarm/test_bare_review_golden_regen.py` (the frozen expected output is compared without being re-recorded; if a comparison there reads the three time fields, the test is named in `./artifacts/pr-notes.md` and the comparison is not loosened without that note).
- All three production calls of `reduce_wave3` in `commands.py` (lines 914, 2556, 3326) pass `started`, `finished` and `elapsed_ms`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1768

## Phase 3: The callers that read the exit code

## Task 5: Correct the bare-review skill and the wizard's code list

Depends on: Task 1

Source: Reference 1 item 4; Reference 2 section D5, "Skill text, same pull request" (the replacement text is quoted there and is used word for word).

- `src/superclaude/skills/sc-bare-review/SKILL.md`: the bullet at lines 41 to 42 ("Non-zero exit → STOP ...") is replaced by the three bullets of the source: exit 3 (partial) is not a stop; exit 0 does not promise a merged report; any other non-zero exit is a stop. The next bullet (line 43) then starts "On exit 0 or 3, `Read` ..." and is otherwise unchanged.
- `src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md` line 10: the list of codes gains "**3** partial result (`swarm run` only)". The wizard's own success check (a stub run that must exit 0) is not changed.
- After the edit run `make sync-dev` and `make verify-sync`. Neither skill has a copy under `plugins/superclaude/skills/`.

Write the test first, in `tests/swarm/test_bare_review_parity.py`: the skill file `src/superclaude/skills/sc-bare-review/SKILL.md` holds the sentence "**Exit 3 (partial) is not a stop.**" and the bullet that starts "On exit 0 or 3,", and the wizard file holds "**3** partial result". Fails today (the text is not there). The partial scenario exiting 3 is already asserted through the helper changed in Task 1.

Acceptance criteria:
- The new test fails before the edit (`./artifacts/t5-fail.md`) and passes after it (`./artifacts/t5-pass.md`).
- `make verify-sync` reports no difference; only the two files under `src/superclaude/skills/` are changed for this task, and nothing under `.claude/` is staged.
- These files pass: `tests/swarm/test_bare_review_parity.py`, `tests/cli/test_install_retired_files.py`, `tests/unit/test_cli_install.py`.
- `grep -n 'src/superclaude' src/superclaude/skills/sc-bare-review/SKILL.md src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md` shows no line added by this task.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-bare-review/SKILL.md:38

## Phase 4: Documents and notes

## Task 6: Correct the listed document lines

Depends on: Task 4

Source: Reference 1, "Document lines to correct"; rule R6. Each passage is read at its current line number before it is edited, and is edited only when the code change makes it wrong.

- `docs/swarm/command-reference.md` lines 7 to 8 (global exit-code convention): add that `swarm run` also uses `3` for a partial result.
- `docs/swarm/command-reference.md` lines 65 to 72 (the exit code table of `swarm run`): the row for `0` says the run finished with status `success` (and still covers a launched background job; exit 0 does not promise a merged report); the row for `1` also covers a run that finished with status `failed`; a new row for `3` says enough workers succeeded but not all; rows `2` and `130` stay. The table names the error line `swarm run: status=<status> succeeded=<M>/<N>; see <contract path>`.
- `docs/swarm/operator-runbook.md` line 28 (global exit-code convention): the same addition as in the command reference.
- `docs/swarm/README.md` lines 126 to 137 (the passage the source lists as 128 to 136): checked against the new behaviour; a sentence is edited only if it is then wrong. At planning time no sentence there states an exit code that changes; the result of the check is written in `./artifacts/pr-notes.md`.

Acceptance criteria:
- The three edited passages state the codes 0, 1, 2, 3 and 130 as the table of Reference 1 gives them, and no line of `docs/swarm` outside the listed passages is changed (`git diff --stat -- docs/swarm` shows only `command-reference.md`, `operator-runbook.md` and, only if a sentence was wrong, `README.md`).
- The test that follows the user guide passes: `tests/swarm/test_e2e_user_guide.py` (no test file under `tests/docs` reads `docs/swarm`).
- `./artifacts/pr-notes.md` holds the result of the README check.

## Task 7: Write the pull request notes, and check the ledger and the long records

Depends on: Task 6

Write `./artifacts/pr-notes.md` and `./artifacts/raw-records.md`. Source: Reference 1 "Risks"; rules R4 and R6; Reference 3, the coordinator's orders.

`./artifacts/pr-notes.md` holds:

- The notice for callers: exit 3 is new; a caller that treats every non-zero code as failure now stops on a partial run; the two known callers (the bare-review skill and the wizard's code list) are corrected in this change; `scripts/run_swarm_real_e2e.sh` runs under `set -euo pipefail` and stops on exit 3 (it spends real tokens, was not run and is not changed: follow-up).
- Every existing test changed under rule R4, by file and test name, with the reason (the 38 measured tests of Reference 3 and any other the suite showed).
- What is left as it is, on purpose: `swarm status` keeps its own rule; the background launcher exits 0 for "launched"; the branch with no result exits 0 and is not reachable for an accepted run; on resume the times describe the resumed attempt only; a failed start now prints the `status=` line after its own message.
- The follow-up list: each passage under `docs/swarm` outside the listed lines that the change makes wrong, found with `grep -n -i -E 'exit' docs/swarm/*.md` and read one by one; and the result of the README check of Task 6.
- The index of the failing and passing evidence files of Tasks 1 to 5.

The ledger check: list the test modules this work changed (`git diff --name-only -- tests/swarm`) and, for each, whether it carries the `imm` or `inv` marker (`grep -n -E 'pytestmark|pytest\.mark\.(imm|inv)'`). If a new test id sits in a marked module, add one keep row per id to `tests/ci_support/ledger.yaml` in the form of the existing rows (approver `COORD-IronClaude, 2026-12-26`) and raise the counts in `tests/ci_support/test_selection_check.py` line 1697. Run `make ci-check` either way.

`./artifacts/raw-records.md` lists every generated record of this work with more than 1000 lines, with its path and sha256, or says that there is none.

Acceptance criteria:
- `./artifacts/pr-notes.md` holds the five parts above, and each changed existing test is named with its reason.
- `make ci-check` passes, and `./artifacts/pr-notes.md` states whether any new test id is collected by two lanes and, if so, names the keep rows added.
- `./artifacts/raw-records.md` exists, and no file it lists is staged.
