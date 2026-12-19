pick: advice-3-a.md; runner-up: none; reason: only passing answer
## Task 1: Add the three Coder flags and the repeat guard to `parse_flags`
Acceptance criteria:
T1.AC1: The new tests in `tests/skills/test_release_testing_build_template.py` fail before the `common.sh` edit (output saved to `./artifacts/t1-red.log`) and pass after it.
T1.AC2: `uv run pytest tests/skills/test_release_testing_promote.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_baselines.py -q` passes: the existing callers `promote.sh` (lines 230, 534, 573), `file-tests.sh` (lines 372, 659, 824) and `record.sh` (lines 445, 830, 878, 966) pass their own allowed-names lists, so the new names are not options of any of their subcommands.
T1.AC3: `docs/testing/release/a6-baseline.md` lists the new `common.sh` line numbers; `test_a6_baseline_lists_only_existing_files_and_lines` passes.
T1.AC4: `common.sh` has no new line that checks for `jq` and no new `REFUSE` line.
T1.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:84
Steps:
1. In `tests/skills/test_release_testing_build_template.py`, change `test_a_value_that_starts_with_a_dash_is_refused_for_each_coder_flag` to use `refused(parse(flag, "--commit"), msg)`, with one message per flag:
   - `--coder-repo`: `"--coder-repo needs owner/repo"`
   - `--coder-workflow`: `"--coder-workflow needs a workflow file name"`
   - `--coder-ref`: `"the value of --coder-ref is not a branch name"`

   These are the texts at attempt-2.diff:63, 70 and 76. The start-state code prints "unknown argument: --coder-..." instead, so all three now fail before the edit.
2. Move the `--development a ... --development b` last-value-wins check (attempt-2.diff:271-276) into `test_a_repeated_flag_is_refused_only_when_no_repeat_is_on`, after its `--coder-ref` assertions, then delete `test_the_other_flags_and_scripts_keep_their_behaviour_without_no_repeat`. The merged test still fails at the start state, because its first `refused(... "--coder-ref is given twice")` fails.
3. Delete `test_common_sh_gains_no_jq_check_and_no_refuse_line_for_the_new_flags`. The brief's list of test cases does not include it, and it can never fail before the edit. AC4 is shown by the diff.
4. Take the red run:
   - Copy the current `common.sh` to a temporary file outside the repository.
   - Write `git show fa39b222e6d79f99aadbeb89aefc557556ba8b13:src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` over `common.sh`.
   - Run `uv run pytest tests/skills/test_release_testing_build_template.py -q`.
   - Save the full output to `t1-red.log` in the package artifacts folder.
   - Copy the saved `common.sh` back and confirm `git diff` on it matches attempt-2.diff:18-100.

   The summary line must read "N failed" with no "passed". If any test passes, fix that test before going on.
5. Run `uv run pytest tests/skills/test_release_testing_build_template.py -q` (all pass), then the four AC2 files (`test_release_testing_promote.py`, `test_release_testing_file_tests.py`, `test_release_testing_record.py`, `test_release_testing_baselines.py`), then `uv run ruff check` on the test file. Save the green output to `t1-green.log` in the same artifacts folder.
6. Run `make sync-dev`. Stage only `src/`, `tests/`, `docs/` and `.dev/tasks`, never `.claude/`.
differs-by: Before saving the red log, require that every test in the new file fails against the start-state `common.sh` ("0 passed"). Earlier attempts accepted a red run with 5 tests passing.
