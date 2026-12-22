FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_leak_in_middle_commit
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_evil_merge
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rename_to_ignored
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_new_branch_ignored
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_merge_integration_gained_ignored
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_forged_tracking_ref_on_update
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_unknown_base_oid
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_parent_dir_pattern
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_sha256_repository
FAILED tests/hooks/test_launch_level_pre_push.py::test_tag_to_blob_refused
========== 10 failed, 13 passed, 1 skipped, 284 deselected in 26.13s ===========

Passed on v4 by design: the 11 allowed tests (all `test_allowed_*` except `test_allowed_ordinary_actor_no_git`), `test_tag_to_commit_allowed`, and `test_order_protected_beats_ignored` (the protected-ref refusal already exists in v4, so it is a guard that v5 must keep, not a new refusal); skipped: `test_allowed_ordinary_actor_no_git` (the hook has no `L2_GIT=` line until Task 10).

## Task 8 rule-trust tests

```
FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[assume_unchanged]
FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[skip_worktree]
FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[sparse_omits_nested]
FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[symlink_on_disk]
FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[symlink_in_tip]
FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[untracked_bang]
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_line_removed
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_negation_added
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_file_deleted
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_untracked
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_new_branch_touched
================ 11 failed, 5 passed, 307 deselected in 20.44s =================
```

Every FAILED test fails at the `ignore_rules` exit-code assertion because the v4 hook let the push through (exit 0, remote ref moved), not in its setup. Passed on v4 by design: `test_rule_truth[touched_unchanged]`, `test_rule_truth[tool_folder_codegraph]`, `test_allowed_rules_line_added`, `test_allowed_tool_folder_rules`, and the older `test_seed_rules_leaves_the_rules_on_the_remote` (its name matches `rules_`).

## Task 9 runner, bounds, byte-safety and format tests

```
FAILED tests/hooks/test_launch_level_pre_push.py::test_t24_no_bypass_hint_in_any_refusal
FAILED tests/hooks/test_launch_level_pre_push.py::test_hostile_home_config
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_replace_ref_substitute
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_grafts_present
FAILED tests/hooks/test_launch_level_pre_push.py::test_path_named_rc0
FAILED tests/hooks/test_launch_level_pre_push.py::test_path_leading_colon
FAILED tests/hooks/test_launch_level_pre_push.py::test_path_with_newline
FAILED tests/hooks/test_launch_level_pre_push.py::test_path_below_symlinked_folder
FAILED tests/hooks/test_launch_level_pre_push.py::test_path_in_submodule
FAILED tests/hooks/test_launch_level_pre_push.py::test_no_write_no_network
========== 10 failed, 8 passed, 12 skipped, 317 deselected in 20.10s ===========
```

`test_t24_no_bypass_hint_in_any_refusal` now also covers one refusal each of L2-IGNORED, L2-IGNORE-RULES and L2-PATHS-UNKNOWN (the separate `test_no_bypass_hint_in_new_refusals` was folded into it), and fails on v4 only because the push is let through and no `L2-IGNORED` line exists; `test_path_leading_colon` now uses `:x.key` under the rule `:*.key` (a bare-name check says "not ignored", `./:x.key` says ignored) and fails on v4 only because the push exits 0. Skipped (12, the hook has no `L2_GIT=` line until Task 10): the five `test_pathcheck_*` cases, `test_budget_resets_imported_seconds`, `test_budget_shrinks_per_call`, the three `test_cap_is_complete` cases, `test_refused_grafts_present_before_the_object_stage` and the new `test_runner_flags_literal_pathspecs_only_on_the_allowance`; passing by design: the three `test_stdin_chunk_boundaries` cases (a guard on the unchanged 4096-byte reader, which v5 must keep), `test_t24_fr045_remedy_text` and the four old `test_t17_human_without_uv_on_path_and_no_store` cases that the filter also selects.
