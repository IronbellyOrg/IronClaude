# Records kept out of git, and the gate record of the full run

## Log kept out of git (over 1000 lines)

- `.dev/eval-runs/issue-1775/plan07/full-run.log` (2088 lines; `make test`, run once on 2026-12-25 after the coordinator updated the branch to 8683995c6), sha256 `24d57a23477c930ed4b048b686a8e31f4968aafb7ca1ca552cd607894aa4ae36`. The plan names this log `./artifacts/full-run.log`; it is kept in the ignored folder because of its length.

## Result of the full run

Result line: 10 failed, 54147 passed, 93 skipped, 10 xfailed, in 4702 s (1 h 18 min). `make test` ended with an error status because of the failures. Run in the worker's normal environment.

### Nine failures covered by the owner's acceptance

Ruling: the coordinator's question to the owner (chat, 2026-12-25 21:41 UTC): "Do you accept the nine named session-settings test failures in the full local test run, so the work can go on?" The owner's answer (chat, 2026-12-25 21:43 UTC), his own words: "Accept all open work". Relayed by the coordinator in message msg_109842c10da9.

- `tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases`
- `tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows`, six cases: `ordinary`, `show-all`, `member-models`, `restricted`, `compact-override`, `individual`
- `tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids`
- `tests/unit/test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows`

### One failure NOT covered by that acceptance

- `tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[git-status-lines-64KB]`: "slowest run 3.888 s, limit 3.5 s" (full-run.log line 1907); the same line reports a mean of 915.2 ms over 100 runs. It is a timing test of the launch guard script. This part changes neither that test nor the guard script. The machine's load average was about 25 at the time.
- Rerun of that test file alone, right after the full run: 4 passed (`./artifacts/speed-test-rerun.log`).
- Sent to the coordinator before any commit. Coordinator decision (message msg_55fe66a5965a): "accept-rerun. This is a coordinator decision on a test that passes, not a Ruling: no criterion is waived." The coordinator reran the file himself in this worktree at 2026-12-25T22:41:46Z (load average about 15): 4 passed in 267 s.
- Summary: failed once in the full run on its time limit (slowest run 3.888 s against 3.5 s, load about 25), passed alone twice, file and script untouched by this part.
