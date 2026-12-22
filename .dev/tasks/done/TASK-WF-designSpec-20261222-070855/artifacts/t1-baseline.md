# T1 baseline (before any source edit)

Taken 2026-12-22 on branch ironbelly/issue-1169 at HEAD 3fd543b2c627b33b2fa808d17a6a8bef717db955. Each entry ran once with `uv run pytest <entry> -q -p no:cacheprovider`. Only the pytest summary line and failure lines are kept.

## Summary lines

| Entry | Summary line |
|---|---|
| tests/hooks/test_launch_level_pre_push.py | 267 passed, 1 skipped in 290.71s (0:04:50) |
| tests/hooks/test_launch_level_pre_push_records.py | 28 passed in 2.33s |
| tests/hooks/test_launch_level_guard.py | 4422 passed in 440.65s (0:07:20) |
| tests/hooks/test_launch_level_guard_l2_tokens.py | 139 passed in 3.58s |
| tests/skills/test_issue_l2_install.py | 56 passed, 2 skipped in 10.98s |
| tests/cli (folder) | first run: 5 failed, 2726 passed, 5 skipped, 5 warnings in 112.57s (0:01:52); after the environment fix below: 2731 passed, 5 skipped, 5 warnings in 108.85s (0:01:48) |
| tests/identity/test_staging_parity.py | 51 passed in 8.99s |
| tests/skills/test_worker_contract.py | 1562 passed in 5.27s |

## Failures of the first tests/cli run (environment, fixed before the edits start)

- tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
- tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
- tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero
- tests/cli/test_verify_sync_hooks.py::test_V2_missing_claude_hook_detected
- tests/cli/test_verify_sync_hooks.py::test_V7_regression_to_master

Cause: the first two ran `python -m ruff`, and the checkout's virtual environment had no ruff (`No module named ruff`); the other three found the gitignored `.claude/` copies missing (`MISSING in .claude/skills/...`). Fix applied as the plan's Constraints allow: `uv sync --extra dev` and `make sync-dev`. The second tests/cli run is green (line above). No source file was edited, so no failure remains before the work starts.

## Inventory of governed tests that meet the path stage (synthetic or unresolvable object ids, hook run outside a repository)

The `Hook` class of `tests/hooks/test_launch_level_pre_push_records.py` (line 53) runs the hook with `cwd=self.tmp`, which is not a git repository. Its record `OTHER` (line 28) is `refs/heads/feature <A> refs/heads/feature <Z>` with `A = "a" * 40` (line 21) and `Z = "0" * 40`, so for a governed actor it is a new-ref push of a synthetic object that git cannot read: once the stage exists it refuses `L2-PATHS-UNKNOWN`. A governed push of `PROTECTED` (refs/heads/main) refuses `L2-PROTECTED` first and is unchanged. Unknown actors, ordinary actors and released sessions never reach the stage.

| Test (file) | Expectation today | Outcome once the path stage exists |
|---|---|---|
| test_td1_actor_mapping, row GOVERNED (records, line 149; the `OTHER` assert at line 152) | governed push of `OTHER` exits 0, no output | refusal `L2-PATHS-UNKNOWN` (changes; Task 17) |
| test_td1_actor_mapping, rows ORDINARY and RELEASED (records, line 149) | exit 0 | unchanged (no git call) |
| test_td1_unknown_mapping (records, line 155) | unknown actor, `OTHER` exits 0 | unchanged (unknown actors keep today's behaviour) |
| test_td4_final_line_without_newline (records, line 208; the `OTHER.rstrip` assert at line 215) | governed push of `OTHER` without final newline exits 0 | refusal `L2-PATHS-UNKNOWN` (changes; Task 17); the later `OTHER + last` malformed case still exits 2 (unchanged) |
| test_option_named_remote_and_args_are_ignored, row (GOVERNED, OTHER) (records, line 244; the `OTHER` row at line 248) | exit 0, no output | refusal `L2-PATHS-UNKNOWN` (changes; Task 17) |
| test_td2_malformed_record (records, line 178; both asserts, `OTHER + record` included) | exit 2 malformed | unchanged (malformed stream exits before any array is used) |
| test_td5_hook_writes_no_file (records, line 230) | the listing of the temporary tree is unchanged after governed `OTHER` runs; exit codes are not asserted | unchanged (the stage runs read-only git and writes no file) |
| test_governed_session_with_an_unusable_record_pushes_nothing (records, line 105) | `OTHER` refused `L2-OFF-BRANCH` | unchanged (earlier refusal) |
| test_td3_ordinary_does_not_read_stdin (records, line 186) | exit 0, stdin never read | unchanged |
| test_t18_invalid_data_file_or_selector, stat tests (pre_push, lines 846-879) | unknown actor: protected refused, `feature` allowed | unchanged (unknown actors) |
| test_t19_t19a_malformed_stdin, T-19 `chunked` and `no_lf` cases (pre_push, lines 928-941) | governed, refused for `refs/heads/main` (protected) or malformed exit 2 | unchanged (earlier refusals) |
| test_t23_hook_sha256_pinned_with_version_line (pre_push, line 1109) | pins read from the cli install-hooks test file | fails while the hook bytes differ from the pin (digest-pin test named in the Constraints; Task 14 re-pins) |
| test_t24_no_bypass_hint_in_any_refusal (pre_push, line 1117) | governed refusals carry no bypass hint | unchanged; Task 9 extends it to the three new codes |
| test_hook_placed_by_install_l2 (pre_push, line 1162) | the installed hook equals the source hook | unchanged after Task 10 moves the version constants together with the hook line |
| test_fr101_bypass_reaches_remote_under_governed_actor (pre_push, line 1188; LEAKS at line 1174) | every bypass shape (`--no-verify`, hooksPath, send-pack) reaches the remote | unchanged (the hook is not run) |
| test_l2_full_submit_pushes_its_recorded_branch and the other `test_l2_*` tests (pre_push, lines 1228-1293) | real commits in a real repository: `feature` and `alt` pushed, off-branch and protected refs refused | unchanged (real objects, no ignored file; the stage allows) |

No other test of the eight entries pushes a synthetic or unresolvable object id as a governed actor or runs the hook outside a repository.
