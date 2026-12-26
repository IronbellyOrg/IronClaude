# Task 4: check record before the commit

## Checks

- `uv run pytest tests/skills/test_issue_estimate_agent.py tests/agents/test_agent_frontmatter_policy.py -q` on base 60d761082: 320 passed, 2 skipped.
- `make lint`: passed. `make sync-dev` then `make verify-sync`: in sync.
- Full test run (`make test`, normal environment, once, on base 8683995c6): 10 failed, 54129 passed, 93 skipped, 10 xfailed.

## Not covered

Ruling: the nine session-settings test failures are accepted. The coordinator's question to the owner (chat, 2026-12-25 21:41 UTC): "Do you accept the nine named session-settings test failures in the full local test run, so the work can go on?" The owner's answer (chat, 2026-12-25 21:43 UTC), his own words as relayed by the coordinator: "Accept all open work". The nine tests that failed here:

- `tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases`
- `tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows`, six cases: ordinary, show-all, member-models, restricted, compact-override, individual
- `tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids`
- `tests/unit/test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows`

The tenth failure is not a Ruling but a coordinator decision on a test that passes (coordinator message of 2026-12-25, about 22:45 UTC): `tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[git-status-lines-64KB]` failed once in the full run on its time limit (slowest run 3.570 s against 3.5 s, busy machine), passed alone (4 passed in 318 s), and is untouched by this change.

- No second full run was made on base 60d761082, by the coordinator's direction; only the two named test files were rerun there.
- A real claim run on a machine was not run and has not been observed; claims on a machine change only after that machine is reinstalled.
