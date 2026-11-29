# Codegraph grounding (TASK-WF-followupsSource-20261129-030824)

## Run state

- index_state: fresh (codegraph_status: 4426 files, 0 added, 0 modified, 0 removed since the last index, latest file indexed 2026-11-29T02:10:40Z)
- access: mcp
- checked_at: 2026-11-29T03:09:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-879
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-879
- graph tokens: graph:bash-not-indexed (the launcher `ccsession` is a bash script with no extension and is not in the graph; it was read directly with Read and Grep)

## Resolved symbols

- tests/unit/test_ccsession_tag.py: `_check_launch` (line 413), `_assert_check_failed` (463), `_models` (1318), `_key_env` (596), `_run_ccsession` (about 1497), `_orca_env` (1930), `_git_env` (3650), the autouse fixture `_offline_model_data` (39), the 28 whole-environment sites listed in `./source.md`.
- tests/unit/test_ccsession_tiers.py: `_launch_env` (398), `_defaults` (150), `_real_launch`, the autouse fixture `_isolated` (110), the 6 whole-environment sites listed in `./source.md`.
- src/superclaude/skills/ccsession-tag/ccsession: `apply_profile` (1382, the branch at 1393-1397), `apply_tier_selection` (1416, out of scope).
- src/superclaude/skills/ccsession-tag/models.py: `resolve` (850-859, returns 0 or 3), `main` (907, the `resolve` command at 915-916). Not edited.
- No symbol named `_allowed_env` exists in either file (checked with codegraph_search and Grep).

## Dependents

- `_check_launch` has 3 callers, all in tests/unit/test_ccsession_tag.py: `test_a_failed_upstream_check_is_not_a_refusal` (475), `test_a_crashing_upstream_check_is_not_a_refusal` (491), `test_a_genuine_refusal_is_still_a_refusal` (504). Adding two keyword parameters with unchanged defaults keeps all three working.
- `apply_profile` is called once from the launcher's main flow; the profile text "unknown profile" is pinned by existing tests in tests/unit/test_ccsession_tag.py around lines 265, 745-766 and 1419-1440 (live line numbers before any edit).
- The whole-environment sites are all inside test functions or test helpers (`_models`, `_key_env`, `_run_ccsession`, `_orca_env`, `_git_env`, `_launch_env`, `start`); no production code reads them.

## Pre-check

Read-only pre-check of the 7 tasks, 2026-11-29: 7 of 7 tasks name files that exist and symbols that resolve (counts by Grep and codegraph); 0 unlisted dependents found.

- Every name the plan relies on exists once: `_ephemeral_low`, `_window_binds`, `_free_port`, `_free_port_clear_of`, `_defaults`, `_launch_env` (tiers); `_key_env`, `_run_ccsession`, `_orca_env`, `_git_env`, `_models`, `_profile_result` (tag); the five named tier callers and `test_renamed_profiles_are_rejected`, `test_help_and_unknown_profile_list_data_profiles`.
- No name collision: `_allowed_env`, `_is_os_environ`, `_whole_environment_copies` and `test_ccsession_tests_never_copy_the_whole_environment` are defined in neither file.
- The literal copy count by text is 17 (tag) and 6 (tiers), as the plan says; the two dead `pop` loops are at tiers lines 439-445 and 1619-1620; the `start` function is nested at tiers line 896.
- The unknown-profile text `unknown profile 'loose'` is asserted by `test_local_addon_that_others_can_write_is_ignored` (tag line 265); Task 6's selector names it explicitly.
- `make sync-dev`, `make verify-sync` and `make lint` exist (Makefile lines 109, 166, 48). No dependent of `_check_launch` beyond its 3 callers.
