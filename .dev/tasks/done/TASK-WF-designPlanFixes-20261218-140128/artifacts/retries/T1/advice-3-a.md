model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | The three dash-value tests check only exit code 2 and an empty stdout (attempt-2.diff:214-216). The start-state code already gives exactly that, because it rejects any `--coder-*` flag as "unknown argument" (old flag list at attempt-2.diff:41). So these tests pass before the edit (review-2.md:4). Two more tests also pass before the edit, and the review did not name them. The first is `test_the_other_flags_and_scripts_keep_their_behaviour_without_no_repeat` (attempt-2.diff:270-276): last-value-wins on `--development` is the old behavior, and the new guard only runs under `NO_REPEAT=1` (attempt-2.diff:50-55). The second is `test_common_sh_gains_no_jq_check_and_no_refuse_line_for_the_new_flags` (attempt-2.diff:279-284): it reads text that the old file already satisfies, since the diff adds no `jq` or `refuse` line. That makes 3 + 2 = 5 tests that cannot go red, which matches the attempt's own "27 failed, 5 passed" red run that it called "27-fail" (approach-2.md:5). | Every test in the file must assert something only the new `common.sh` produces. The dash test asserts the message for each flag through `refused(...)`. The two tests that cannot fail are merged into a red-capable test or removed. Then the red log is taken again and must show 0 passed. |
| T1.AC2 | Not missed: met (review-2.md:3). The flag list and allowed-names check are unchanged for the existing callers (attempt-2.diff:41-48). | Keep the `common.sh` edit as it is. Rerun the four test files after the test-file edit. |
| T1.AC3 | Not missed: met (review-2.md:3, attempt-2.diff:9-14). | No change. `common.sh` is not edited again, so the lines 266, 270 and 276 stay valid. Rerun `test_release_testing_baselines.py` to confirm. |
| T1.AC4 | Not missed: met (review-2.md:3). The diff adds no `jq` line and no `REFUSE` line (attempt-2.diff:18-100). | No change to `common.sh`. The text-check test is removed under T1.AC1. AC4 is a property of the diff, not a behavior that needs a red test. |
| T1.AC5 | Not missed: met (review-2.md:3). | No change. |

differs-by: Before saving the red log, require that every test in the new file fails against the start-state `common.sh` ("0 passed"). Earlier attempts accepted a red run with 5 tests passing.

steps:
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
