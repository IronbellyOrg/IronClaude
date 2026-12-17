d6077307bb7b30248a0c9d6d4712c79f6bdf97ac
Review one task for spec compliance.

Task brief: ## Task 3: Extend `stub` and `finish` with the anchor fields and the carry rule, and update both templates

Depends on: Task 2

Sections 4.2 and 6, test group 7.1 (anchor file, cases 4 and 5). In `resolve.py` extend `cmd_stub` with the optional flags `--anchor <sha>` and `--since <sha>`: with `--anchor` it writes `anchor_kind: commit`, `anchor_commit` and `since` and keeps `tag` equal to the version; without it `anchor_kind: tag`; on the tag route, when a complete same-version manifest stands in `--dir` (the `.new` pair path), it copies that manifest's `anchor_commit` into the new pair. The strict `_parse` helper requires every listed flag once, so parse the optional flags in a small second loop; an unknown flag still exits 2. Extend `cmd_finish` with two refusals: `manifest-anchor-dropped` (a tag-route `.new` pair lacks the `anchor_commit` of the complete manifest beside it) and `manifest-anchor-invalid` (an anchor-route `anchor_commit` that is not 40 hex); every existing refusal keeps its behavior. Update the module docstring for the new `stub` flags. Edit `src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json` (new keys `anchor_kind`, `anchor_commit`, `since`, `workstreams.C_install_deploy.e2e.note`, and one sentence in `_comment`; `schema_version` stays 2) and `templates/post-release-report.md` (the `Version / tag` line becomes `Version / anchor: <version> at <anchor_commit> (tag: <tag or "untagged">)`, the baseline line says "diff base: the stored anchor, `--since`, or the tag", a new `Needs the tag:` line, the Workstream C result option "n-a: proof owned by release testing (anchor route)", and the suggested-next-step line for the anchor route); `stub` fills the new placeholders. Update `tests/skills/post_release_fixtures.py`, `tests/skills/test_post_release_manifest.py` and add the cases to `tests/skills/test_post_release_anchor.py`.

Acceptance criteria:
- `stub --anchor <sha> --since <sha>` writes the three keys with `tag` equal to the version before any tag exists; `stub` without `--anchor` writes `anchor_kind: tag`; the tag-route stub beside a complete same-version manifest with an anchor copies the anchor into the `.new` pair.
- `finish` prints `REFUSED reason=manifest-anchor-dropped` and `reason=manifest-anchor-invalid` in the two cases above, leaves the pair `incomplete`, and still finishes an anchor-route manifest whose `tag` equals the version with `DONE`; every earlier refusal test of `tests/skills/test_post_release_manifest.py` still passes (labelled regression guards).
- The manifest template parses as JSON and holds the new keys; a manifest without them is still a valid baseline; the report template names the exact commit scanned and has the `Needs the tag:` line.
- The new cases fail on the unchanged code and pass after the change.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:649

AC ids (in source order):
T3.AC1: `stub --anchor <sha> --since <sha>` writes the three keys with `tag` equal to the version before any tag exists; `stub` 
T3.AC2: `finish` prints `REFUSED reason=manifest-anchor-dropped` and `reason=manifest-anchor-invalid` in the two cases above, le
T3.AC3: The manifest template parses as JSON and holds the new keys; a manifest without them is still a valid baseline; the repo
T3.AC4: The new cases fail on the unchanged code and pass after the change.
T3.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:649
Global constraints: - `./source.md` is the spec: sections 0 to 11 of the design plus a "Revision 1" section at its end that wins where it differs. A reference such as "section 5.2" means a section of that file. Line numbers in it are from `origin/integration` at acc38359b and are re-read in the live file before any edit relies on them.
- Edit only tracked repository files: skills, commands, refs, templates and scripts under `src/superclaude/`, `scripts/release_prep.py`, `docs/`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `README.md`, `CHANGELOG.md`, and tests under `tests/`. Never edit or stage a generated `.claude/` copy, except Task 1's one retry, restored with `make sync-dev` (finding N3): after editing `src/superclaude/` run `make sync-dev`, then `make verify-sync`. Never edit anything under the user's `~/.claude/` folder.
- Installed skill and command text never types a literal branch name (`integration`, `master`, `main`), never names a `src/superclaude/...` path (the prep skill's two pinned paths are the only exception), and prints no command for a person to run post-release. New or edited lines hold no em dash or en dash; untouched lines of the post-release command, skill, refs and templates keep theirs, and the staging guardrail line of the post-release skill is a worker-contract key (`tests/skills/test_worker_contract.py:3869-3871`) kept word for word.
- Every test of a new behavior is run first on the unchanged code and seen to fail (save the failing output under `./artifacts/t<N>-red.log`). A case that already passes on today's code (for example a usage error argparse already gives) is a regression guard: it is labelled as one and is not recorded as failing first. A new test reads only files tracked in the pull request, never `.dev/`. No test or text adds a size, line-count or file-count limit.
- Read each existing test file named in a task before editing it; a test that pins old wording changes deliberately with the new contract.
- Use UV for Python (`uv run pytest ...`). Do not use `rm`. Python helper scripts keep the read-only rules they have today (the same git read verbs).
- Text written for people names things by what they are and never by a bare issue or pull request number.
- Nothing in this build is a real release run, and nobody merges the pull request. The model run of `/sc:release-prep` on a scratch repository is an after-merge handoff: the build records it as a handoff in `.dev/issues/1374/progress.md` and does not run it. The final report and the pull request body list what is not proven: nested helper agents beyond the dry run, run time and permission prompts, install by tag name, and real install evidence (which only release testing's own rows give).
- End gates, run once after the last task and compared against a clean checkout of `origin/integration` made with `git worktree add` under a `mktemp -d` folder: `uv run pytest tests/release_prep tests/skills/test_release_prep_protocol.py tests/skills/test_post_release_base_branch.py tests/commands/test_release_prep_command.py tests/docs/test_release_procedure.py -v`, `uv run pytest tests/skills/test_release_testing_e2e_install.py -v` (report skips; never call it a real install proof), `make test`, `make lint`, `make sync-dev` then `make verify-sync`, `make verify-deps`, `make lint-architecture`, and `git diff --check`.
- One pull request into the development branch through `/sc:pr-submit --monitor 3`, never a hand-made `gh pr create`, never stacked on another pull request.
- Task 10 removed 17 Dec 9:45 AM Central by the coordinator: its scratch-clone setup failed review twice (R1, then F1 and F2); the two script changes it proved are covered by the unit tests of Tasks 7 and 8, and stage 6 runs the real /sc:release-prep on a scratch repository after the merge. Later tasks were renumbered down by one (the release-testing task is now Task 10).
Start sha: d6077307bb7b30248a0c9d6d4712c79f6bdf97ac
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-green.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-green.log
new file mode 100644
index 000000000..6b6b1bd3a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-green.log
@@ -0,0 +1,158 @@
+# T3 green run: after the code and template change
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collecting ... collected 147 items
+
+tests/skills/test_post_release_anchor.py::test_anchor_on_an_untagged_commit_that_holds_the_default_branch_tip_passes PASSED [  0%]
+tests/skills/test_post_release_anchor.py::test_anchor_whose_history_lacks_the_default_branch_tip_is_failed PASSED [  1%]
+tests/skills/test_post_release_anchor.py::test_anchor_is_unverified_when_the_fetch_fails PASSED [  2%]
+tests/skills/test_post_release_anchor.py::test_anchor_that_is_not_a_commit_is_bad_ref PASSED [  2%]
+tests/skills/test_post_release_anchor.py::test_anchor_holding_another_version_is_wrong_version PASSED [  3%]
+tests/skills/test_post_release_anchor.py::test_anchor_with_no_package_metadata_is_version_unknown PASSED [  4%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[package.json-{"name": "x", "version": "2.0.0"}] PASSED [  4%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[Cargo.toml-[package]\nname = "x"\nversion = "2.0.0"\n] PASSED [  5%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[pyproject.toml-[project]\nname = "x"\nversion = "2.0.0"\n] PASSED [  6%]
+tests/skills/test_post_release_anchor.py::test_anchor_without_arguments_is_a_usage_error PASSED [  6%]
+tests/skills/test_post_release_anchor.py::test_anchor_writes_nothing_but_the_tracking_ref PASSED [  7%]
+tests/skills/test_post_release_anchor.py::test_baseline_prints_the_stored_anchor_and_that_its_object_exists PASSED [  8%]
+tests/skills/test_post_release_anchor.py::test_baseline_says_when_the_stored_anchor_object_is_missing PASSED [  8%]
+tests/skills/test_post_release_anchor.py::test_baseline_of_a_manifest_without_an_anchor_prints_neither_key PASSED [  9%]
+tests/skills/test_post_release_anchor.py::test_baseline_ignores_a_stored_anchor_that_is_not_40_hex PASSED [ 10%]
+tests/skills/test_post_release_anchor.py::test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists PASSED [ 10%]
+tests/skills/test_post_release_anchor.py::test_stub_without_an_anchor_is_the_tag_route PASSED [ 11%]
+tests/skills/test_post_release_anchor.py::test_stub_takes_a_starting_commit_without_an_anchor PASSED [ 12%]
+tests/skills/test_post_release_anchor.py::test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor PASSED [ 12%]
+tests/skills/test_post_release_anchor.py::test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag PASSED [ 13%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra0] PASSED [ 14%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra1] PASSED [ 14%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra2] PASSED [ 15%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra3] PASSED [ 16%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor PASSED [ 17%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor PASSED [ 17%]
+tests/skills/test_post_release_anchor.py::test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own PASSED [ 18%]
+tests/skills/test_post_release_anchor.py::test_finish_keeps_the_carried_anchor_of_a_repair_run PASSED [ 19%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[abc123] PASSED [ 19%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ] PASSED [ 20%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] PASSED [ 21%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] PASSED [ 21%]
+tests/skills/test_post_release_anchor.py::test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes PASSED [ 22%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_is_schema_two_and_starts_incomplete PASSED [ 23%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_comment_names_the_allowed_values PASSED [ 23%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_workstreams_are_still_only_a_b_c PASSED [ 24%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_holds_the_anchor_keys_and_stays_schema_two PASSED [ 25%]
+tests/skills/test_post_release_manifest.py::test_report_template_names_the_anchor_the_tag_need_and_the_install_owner PASSED [ 25%]
+tests/skills/test_post_release_manifest.py::test_report_template_first_line_is_the_run_status PASSED [ 26%]
+tests/skills/test_post_release_manifest.py::test_report_template_keeps_the_never_assume_an_owner_line PASSED [ 27%]
+tests/skills/test_post_release_manifest.py::test_incomplete_manifest_is_refused_as_a_baseline PASSED [ 27%]
+tests/skills/test_post_release_manifest.py::test_complete_manifest_with_red_install_and_open_gaps_is_accepted PASSED [ 28%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[published-and-local] PASSED [ 29%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[origin-only] PASSED [ 29%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[local-moved] PASSED [ 30%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[local-only] PASSED [ 31%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[origin-unreachable] PASSED [ 31%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[nowhere] PASSED [ 32%]
+tests/skills/test_post_release_manifest.py::test_baseline_gives_both_commits_when_the_local_baseline_tag_differs PASSED [ 33%]
+tests/skills/test_post_release_manifest.py::test_lineage_of_the_baseline_tag_makes_an_origin_only_tag_local PASSED [ 34%]
+tests/skills/test_post_release_manifest.py::test_a_baseline_tag_that_exists_nowhere_cannot_be_fetched PASSED [ 34%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_no_manifest_prints_no_tag_check PASSED [ 35%]
+tests/skills/test_post_release_manifest.py::test_schema_one_manifest_with_no_status_is_accepted PASSED [ 36%]
+tests/skills/test_post_release_manifest.py::test_manifest_without_status_and_not_schema_one_is_not_a_baseline PASSED [ 36%]
+tests/skills/test_post_release_manifest.py::test_two_manifests_with_one_tag_pick_the_later_generated_at PASSED [ 37%]
+tests/skills/test_post_release_manifest.py::test_same_tag_and_same_time_falls_back_to_the_path_in_text_order PASSED [ 38%]
+tests/skills/test_post_release_manifest.py::test_generated_at_is_compared_as_a_point_in_time_not_as_text PASSED [ 38%]
+tests/skills/test_post_release_manifest.py::test_one_instant_written_in_two_zones_is_a_tie_and_path_order_decides PASSED [ 39%]
+tests/skills/test_post_release_manifest.py::test_a_time_that_cannot_be_read_loses_to_one_that_can PASSED [ 40%]
+tests/skills/test_post_release_manifest.py::test_prerelease_sorts_below_its_release_and_above_the_release_before PASSED [ 40%]
+tests/skills/test_post_release_manifest.py::test_a_release_is_not_a_baseline_for_its_own_prerelease PASSED [ 41%]
+tests/skills/test_post_release_manifest.py::test_tags_are_ordered_as_numbers_not_as_text PASSED [ 42%]
+tests/skills/test_post_release_manifest.py::test_manifest_only_in_a_custom_output_directory_is_found PASSED [ 42%]
+tests/skills/test_post_release_manifest.py::test_no_tag_and_broken_json_are_skipped_and_counted PASSED [ 43%]
+tests/skills/test_post_release_manifest.py::test_a_version_equal_to_a_manifest_tag_is_not_a_baseline_for_itself PASSED [ 44%]
+tests/skills/test_post_release_manifest.py::test_nothing_found_says_so_with_a_reason PASSED [ 44%]
+tests/skills/test_post_release_manifest.py::test_a_version_that_is_not_a_version_number_is_reported PASSED [ 45%]
+tests/skills/test_post_release_manifest.py::test_behind_counts_origin_commits_the_checkout_lacks PASSED [ 46%]
+tests/skills/test_post_release_manifest.py::test_baseline_writes_nothing PASSED [ 46%]
+tests/skills/test_post_release_manifest.py::test_behind_is_unknown_without_a_default_branch_or_a_tracking_ref PASSED [ 47%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args0] PASSED [ 48%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args1] PASSED [ 48%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args2] PASSED [ 49%]
+tests/skills/test_post_release_manifest.py::test_stub_writes_an_incomplete_pair_with_version_and_tag_filled_in PASSED [ 50%]
+tests/skills/test_post_release_manifest.py::test_a_stub_left_by_an_aborted_run_is_not_a_baseline PASSED [ 51%]
+tests/skills/test_post_release_manifest.py::test_finish_turns_the_stub_into_the_baseline_of_the_next_version PASSED [ 51%]
+tests/skills/test_post_release_manifest.py::test_a_rerun_of_a_finished_version_keeps_the_finished_manifest_until_finish PASSED [ 52%]
+tests/skills/test_post_release_manifest.py::test_stub_leaves_an_earlier_incomplete_stub_replaceable PASSED [ 53%]
+tests/skills/test_post_release_manifest.py::test_finish_writes_the_report_before_the_manifest_becomes_complete[inplace] PASSED [ 53%]
+tests/skills/test_post_release_manifest.py::test_finish_writes_the_report_before_the_manifest_becomes_complete[beside] PASSED [ 54%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for[{ broken] PASSED [ 55%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for[{"version": "v1.0.0", "tag": "v1.0.0", "status": "complete"}] PASSED [ 55%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_when_a_template_is_missing PASSED [ 56%]
+tests/skills/test_post_release_manifest.py::test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken PASSED [ 57%]
+tests/skills/test_post_release_manifest.py::test_finish_refuses_a_manifest_whose_tag_differs_from_the_version PASSED [ 57%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-manifest.json-existing] PASSED [ 58%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-manifest.json-dangling] PASSED [ 59%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-report.md-existing] PASSED [ 59%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-report.md-dangling] PASSED [ 60%]
+tests/skills/test_post_release_manifest.py::test_stub_and_finish_refuse_an_output_folder_reached_through_a_symlink PASSED [ 61%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_a_manifest_or_report_that_is_itself_a_symlink PASSED [ 61%]
+tests/skills/test_post_release_manifest.py::test_an_output_folder_outside_the_repository_is_refused_through_a_linked_ancestor PASSED [ 62%]
+tests/skills/test_post_release_manifest.py::test_a_folder_with_spaces_round_trips_through_stub_finish_and_baseline PASSED [ 63%]
+tests/skills/test_post_release_manifest.py::test_a_free_text_value_still_shows_its_spaces_as_underscores PASSED [ 63%]
+tests/skills/test_post_release_manifest.py::test_finish_with_an_unknown_lineage_is_a_usage_error PASSED [ 64%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[tag-ok] PASSED [ 65%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[tag-bad-name] PASSED [ 65%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[lineage-passed] PASSED [ 66%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[lineage-missing] PASSED [ 67%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[anchor-bad-ref-regression-guard] PASSED [ 68%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[anchor-version-unknown-regression-guard] PASSED [ 68%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[baseline-none] PASSED [ 69%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[baseline-found] PASSED [ 70%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created] PASSED [ 70%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created-anchor] PASSED [ 71%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-refused] PASSED [ 72%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[finish-done] PASSED [ 72%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[finish-refused] PASSED [ 73%]
+tests/skills/test_post_release_resolve.py::test_same_commit_annotated_origin_and_lightweight_local_is_ok PASSED [ 74%]
+tests/skills/test_post_release_resolve.py::test_annotated_on_both_sides_compares_commits_not_tag_objects PASSED [ 74%]
+tests/skills/test_post_release_resolve.py::test_same_name_at_different_commits_is_tag_differs[True] PASSED [ 75%]
+tests/skills/test_post_release_resolve.py::test_same_name_at_different_commits_is_tag_differs[False] PASSED [ 76%]
+tests/skills/test_post_release_resolve.py::test_mixed_tag_kinds_at_different_commits_is_tag_differs[True] PASSED [ 76%]
+tests/skills/test_post_release_resolve.py::test_mixed_tag_kinds_at_different_commits_is_tag_differs[False] PASSED [ 77%]
+tests/skills/test_post_release_resolve.py::test_local_tag_only_is_reported_as_local_only PASSED [ 78%]
+tests/skills/test_post_release_resolve.py::test_origin_only_tag_is_reported_so_the_fetch_can_bring_it PASSED [ 78%]
+tests/skills/test_post_release_resolve.py::test_missing_tag_is_reported_as_missing PASSED [ 79%]
+tests/skills/test_post_release_resolve.py::test_only_a_longer_name_exists_is_missing_and_lists_it PASSED [ 80%]
+tests/skills/test_post_release_resolve.py::test_nested_tail_names_are_not_the_tag PASSED [ 80%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[v1.*] PASSED [ 81%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[v1.[0-9]] PASSED [ 82%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[v1?] PASSED [ 82%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[v1..2] PASSED [ 83%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[] PASSED [ 84%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[v1 2] PASSED [ 85%]
+tests/skills/test_post_release_resolve.py::test_unreachable_origin_and_no_local_tag_is_unreachable PASSED [ 85%]
+tests/skills/test_post_release_resolve.py::test_unreachable_origin_with_a_local_tag_is_local_unverified PASSED [ 86%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[ok] PASSED [ 87%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[differs] PASSED [ 87%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[local-only] PASSED [ 88%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[origin-only] PASSED [ 89%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[missing] PASSED [ 89%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[unreachable] PASSED [ 90%]
+tests/skills/test_post_release_resolve.py::test_default_branch_left_out_of_the_fetch_settings_still_passes PASSED [ 91%]
+tests/skills/test_post_release_resolve.py::test_a_failed_fetch_is_shown_and_is_never_a_pass PASSED [ 91%]
+tests/skills/test_post_release_resolve.py::test_a_tag_off_the_default_branch_fails_and_names_the_branches_that_hold_it PASSED [ 92%]
+tests/skills/test_post_release_resolve.py::test_lineage_compares_with_the_remote_branch_when_the_local_branch_is_stale PASSED [ 93%]
+tests/skills/test_post_release_resolve.py::test_a_tag_no_remote_branch_holds_says_so PASSED [ 93%]
+tests/skills/test_post_release_resolve.py::test_a_dangling_origin_head_falls_back_and_is_never_a_pass PASSED [ 94%]
+tests/skills/test_post_release_resolve.py::test_a_diverged_local_tag_stops_before_any_fetch PASSED [ 95%]
+tests/skills/test_post_release_resolve.py::test_the_pruning_refresh_never_deletes_a_local_tag_the_remote_lacks PASSED [ 95%]
+tests/skills/test_post_release_resolve.py::test_refresh_flag_lists_the_branches_even_when_the_check_passes PASSED [ 96%]
+tests/skills/test_post_release_resolve.py::test_lineage_passes_the_stop_words_of_the_tag_check_through[TAG_MISSING] PASSED [ 97%]
+tests/skills/test_post_release_resolve.py::test_lineage_passes_the_stop_words_of_the_tag_check_through[TAG_LOCAL_ONLY] PASSED [ 97%]
+tests/skills/test_post_release_resolve.py::test_lineage_passes_the_stop_words_of_the_tag_check_through[TAG_BAD_NAME] PASSED [ 98%]
+tests/skills/test_post_release_resolve.py::test_a_tag_that_is_not_local_after_the_fetch_stops_the_run PASSED [ 99%]
+tests/skills/test_post_release_resolve.py::test_script_builds_no_shell_string_and_names_no_branch PASSED [100%]
+
+============================= 147 passed in 22.23s =============================
diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log
new file mode 100644
index 000000000..3edd06d1f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log
@@ -0,0 +1,262 @@
+# T3 red run: start code d6077307, new tests only, no source or template edit
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collecting ... collected 108 items
+
+tests/skills/test_post_release_anchor.py::test_anchor_on_an_untagged_commit_that_holds_the_default_branch_tip_passes PASSED [  0%]
+tests/skills/test_post_release_anchor.py::test_anchor_whose_history_lacks_the_default_branch_tip_is_failed PASSED [  1%]
+tests/skills/test_post_release_anchor.py::test_anchor_is_unverified_when_the_fetch_fails PASSED [  2%]
+tests/skills/test_post_release_anchor.py::test_anchor_that_is_not_a_commit_is_bad_ref PASSED [  3%]
+tests/skills/test_post_release_anchor.py::test_anchor_holding_another_version_is_wrong_version PASSED [  4%]
+tests/skills/test_post_release_anchor.py::test_anchor_with_no_package_metadata_is_version_unknown PASSED [  5%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[package.json-{"name": "x", "version": "2.0.0"}] PASSED [  6%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[Cargo.toml-[package]\nname = "x"\nversion = "2.0.0"\n] PASSED [  7%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[pyproject.toml-[project]\nname = "x"\nversion = "2.0.0"\n] PASSED [  8%]
+tests/skills/test_post_release_anchor.py::test_anchor_without_arguments_is_a_usage_error PASSED [  9%]
+tests/skills/test_post_release_anchor.py::test_anchor_writes_nothing_but_the_tracking_ref PASSED [ 10%]
+tests/skills/test_post_release_anchor.py::test_baseline_prints_the_stored_anchor_and_that_its_object_exists PASSED [ 11%]
+tests/skills/test_post_release_anchor.py::test_baseline_says_when_the_stored_anchor_object_is_missing PASSED [ 12%]
+tests/skills/test_post_release_anchor.py::test_baseline_of_a_manifest_without_an_anchor_prints_neither_key PASSED [ 12%]
+tests/skills/test_post_release_anchor.py::test_baseline_ignores_a_stored_anchor_that_is_not_40_hex PASSED [ 13%]
+tests/skills/test_post_release_anchor.py::test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists FAILED [ 14%]
+tests/skills/test_post_release_anchor.py::test_stub_without_an_anchor_is_the_tag_route FAILED [ 15%]
+tests/skills/test_post_release_anchor.py::test_stub_takes_a_starting_commit_without_an_anchor FAILED [ 16%]
+tests/skills/test_post_release_anchor.py::test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor FAILED [ 17%]
+tests/skills/test_post_release_anchor.py::test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag FAILED [ 18%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra0] PASSED [ 19%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra1] PASSED [ 20%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra2] PASSED [ 21%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra3] PASSED [ 22%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor FAILED [ 23%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor FAILED [ 24%]
+tests/skills/test_post_release_anchor.py::test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own FAILED [ 25%]
+tests/skills/test_post_release_anchor.py::test_finish_keeps_the_carried_anchor_of_a_repair_run FAILED [ 25%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[abc123] FAILED [ 26%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ] FAILED [ 27%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] FAILED [ 28%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] FAILED [ 29%]
+tests/skills/test_post_release_anchor.py::test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes FAILED [ 30%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_is_schema_two_and_starts_incomplete PASSED [ 31%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_comment_names_the_allowed_values PASSED [ 32%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_workstreams_are_still_only_a_b_c PASSED [ 33%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_holds_the_anchor_keys_and_stays_schema_two FAILED [ 34%]
+tests/skills/test_post_release_manifest.py::test_report_template_names_the_anchor_the_tag_need_and_the_install_owner FAILED [ 35%]
+tests/skills/test_post_release_manifest.py::test_report_template_first_line_is_the_run_status PASSED [ 36%]
+tests/skills/test_post_release_manifest.py::test_report_template_keeps_the_never_assume_an_owner_line PASSED [ 37%]
+tests/skills/test_post_release_manifest.py::test_incomplete_manifest_is_refused_as_a_baseline PASSED [ 37%]
+tests/skills/test_post_release_manifest.py::test_complete_manifest_with_red_install_and_open_gaps_is_accepted PASSED [ 38%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[published-and-local] PASSED [ 39%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[origin-only] PASSED [ 40%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[local-moved] PASSED [ 41%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[local-only] PASSED [ 42%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[origin-unreachable] PASSED [ 43%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[nowhere] PASSED [ 44%]
+tests/skills/test_post_release_manifest.py::test_baseline_gives_both_commits_when_the_local_baseline_tag_differs PASSED [ 45%]
+tests/skills/test_post_release_manifest.py::test_lineage_of_the_baseline_tag_makes_an_origin_only_tag_local PASSED [ 46%]
+tests/skills/test_post_release_manifest.py::test_a_baseline_tag_that_exists_nowhere_cannot_be_fetched PASSED [ 47%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_no_manifest_prints_no_tag_check PASSED [ 48%]
+tests/skills/test_post_release_manifest.py::test_schema_one_manifest_with_no_status_is_accepted PASSED [ 49%]
+tests/skills/test_post_release_manifest.py::test_manifest_without_status_and_not_schema_one_is_not_a_baseline PASSED [ 50%]
+tests/skills/test_post_release_manifest.py::test_two_manifests_with_one_tag_pick_the_later_generated_at PASSED [ 50%]
+tests/skills/test_post_release_manifest.py::test_same_tag_and_same_time_falls_back_to_the_path_in_text_order PASSED [ 51%]
+tests/skills/test_post_release_manifest.py::test_generated_at_is_compared_as_a_point_in_time_not_as_text PASSED [ 52%]
+tests/skills/test_post_release_manifest.py::test_one_instant_written_in_two_zones_is_a_tie_and_path_order_decides PASSED [ 53%]
+tests/skills/test_post_release_manifest.py::test_a_time_that_cannot_be_read_loses_to_one_that_can PASSED [ 54%]
+tests/skills/test_post_release_manifest.py::test_prerelease_sorts_below_its_release_and_above_the_release_before PASSED [ 55%]
+tests/skills/test_post_release_manifest.py::test_a_release_is_not_a_baseline_for_its_own_prerelease PASSED [ 56%]
+tests/skills/test_post_release_manifest.py::test_tags_are_ordered_as_numbers_not_as_text PASSED [ 57%]
+tests/skills/test_post_release_manifest.py::test_manifest_only_in_a_custom_output_directory_is_found PASSED [ 58%]
+tests/skills/test_post_release_manifest.py::test_no_tag_and_broken_json_are_skipped_and_counted PASSED [ 59%]
+tests/skills/test_post_release_manifest.py::test_a_version_equal_to_a_manifest_tag_is_not_a_baseline_for_itself PASSED [ 60%]
+tests/skills/test_post_release_manifest.py::test_nothing_found_says_so_with_a_reason PASSED [ 61%]
+tests/skills/test_post_release_manifest.py::test_a_version_that_is_not_a_version_number_is_reported PASSED [ 62%]
+tests/skills/test_post_release_manifest.py::test_behind_counts_origin_commits_the_checkout_lacks PASSED [ 62%]
+tests/skills/test_post_release_manifest.py::test_baseline_writes_nothing PASSED [ 63%]
+tests/skills/test_post_release_manifest.py::test_behind_is_unknown_without_a_default_branch_or_a_tracking_ref PASSED [ 64%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args0] PASSED [ 65%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args1] PASSED [ 66%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args2] PASSED [ 67%]
+tests/skills/test_post_release_manifest.py::test_stub_writes_an_incomplete_pair_with_version_and_tag_filled_in PASSED [ 68%]
+tests/skills/test_post_release_manifest.py::test_a_stub_left_by_an_aborted_run_is_not_a_baseline PASSED [ 69%]
+tests/skills/test_post_release_manifest.py::test_finish_turns_the_stub_into_the_baseline_of_the_next_version PASSED [ 70%]
+tests/skills/test_post_release_manifest.py::test_a_rerun_of_a_finished_version_keeps_the_finished_manifest_until_finish PASSED [ 71%]
+tests/skills/test_post_release_manifest.py::test_stub_leaves_an_earlier_incomplete_stub_replaceable PASSED [ 72%]
+tests/skills/test_post_release_manifest.py::test_finish_writes_the_report_before_the_manifest_becomes_complete[inplace] PASSED [ 73%]
+tests/skills/test_post_release_manifest.py::test_finish_writes_the_report_before_the_manifest_becomes_complete[beside] PASSED [ 74%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for[{ broken] PASSED [ 75%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for[{"version": "v1.0.0", "tag": "v1.0.0", "status": "complete"}] PASSED [ 75%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_when_a_template_is_missing PASSED [ 76%]
+tests/skills/test_post_release_manifest.py::test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken PASSED [ 77%]
+tests/skills/test_post_release_manifest.py::test_finish_refuses_a_manifest_whose_tag_differs_from_the_version PASSED [ 78%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-manifest.json-existing] PASSED [ 79%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-manifest.json-dangling] PASSED [ 80%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-report.md-existing] PASSED [ 81%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-report.md-dangling] PASSED [ 82%]
+tests/skills/test_post_release_manifest.py::test_stub_and_finish_refuse_an_output_folder_reached_through_a_symlink PASSED [ 83%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_a_manifest_or_report_that_is_itself_a_symlink PASSED [ 84%]
+tests/skills/test_post_release_manifest.py::test_an_output_folder_outside_the_repository_is_refused_through_a_linked_ancestor PASSED [ 85%]
+tests/skills/test_post_release_manifest.py::test_a_folder_with_spaces_round_trips_through_stub_finish_and_baseline PASSED [ 86%]
+tests/skills/test_post_release_manifest.py::test_a_free_text_value_still_shows_its_spaces_as_underscores PASSED [ 87%]
+tests/skills/test_post_release_manifest.py::test_finish_with_an_unknown_lineage_is_a_usage_error PASSED [ 87%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[tag-ok] PASSED [ 88%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[tag-bad-name] PASSED [ 89%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[lineage-passed] PASSED [ 90%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[lineage-missing] PASSED [ 91%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[anchor-bad-ref-regression-guard] PASSED [ 92%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[anchor-version-unknown-regression-guard] PASSED [ 93%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[baseline-none] PASSED [ 94%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[baseline-found] PASSED [ 95%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created] PASSED [ 96%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created-anchor] FAILED [ 97%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-refused] PASSED [ 98%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[finish-done] PASSED [ 99%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[finish-refused] PASSED [100%]
+
+=================================== FAILURES ===================================
+_____ test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists _____
+tests/skills/test_post_release_anchor.py:230: in test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists
+    word, fields = _stub(repos, "v2.0.0", "out", "--anchor", SHA_A, "--since", SHA_B)
+tests/skills/test_post_release_anchor.py:211: in _stub
+    sub, word, fields, code = run_resolve(repos.work, *args)
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+_________________ test_stub_without_an_anchor_is_the_tag_route _________________
+tests/skills/test_post_release_anchor.py:247: in test_stub_without_an_anchor_is_the_tag_route
+    assert data["anchor_kind"] == "tag"
+E   KeyError: 'anchor_kind'
+_____________ test_stub_takes_a_starting_commit_without_an_anchor ______________
+tests/skills/test_post_release_anchor.py:254: in test_stub_takes_a_starting_commit_without_an_anchor
+    _stub(repos, "v2.0.0", "out", "--since", SHA_B)
+tests/skills/test_post_release_anchor.py:211: in _stub
+    sub, word, fields, code = run_resolve(repos.work, *args)
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+____ test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor _____
+tests/skills/test_post_release_anchor.py:268: in test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor
+    assert _load(repos, rel, MANIFEST + ".new")["anchor_commit"] == SHA_A
+E   KeyError: 'anchor_commit'
+_____ test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag _____
+tests/skills/test_post_release_anchor.py:275: in test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag
+    _stub(repos, "v2.0.0", "out", "--anchor", SHA_A)
+tests/skills/test_post_release_anchor.py:211: in _stub
+    sub, word, fields, code = run_resolve(repos.work, *args)
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+_____ test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor ______
+tests/skills/test_post_release_anchor.py:336: in test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor
+    assert word == "REFUSED" and fields["reason"] == "manifest-anchor-dropped"
+E   AssertionError: assert ('DONE' == 'REFUSED'
+E     
+E     - REFUSED
+E     + DONE)
+_____ test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor _____
+tests/skills/test_post_release_anchor.py:359: in test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor
+    assert word == "REFUSED" and fields["reason"] == "manifest-anchor-dropped"
+E   AssertionError: assert ('DONE' == 'REFUSED'
+E     
+E     - REFUSED
+E     + DONE)
+______ test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own _______
+tests/skills/test_post_release_anchor.py:371: in test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own
+    _stub(repos, "v2.0.0", rel, "--anchor", SHA_B)
+tests/skills/test_post_release_anchor.py:211: in _stub
+    sub, word, fields, code = run_resolve(repos.work, *args)
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+_____________ test_finish_keeps_the_carried_anchor_of_a_repair_run _____________
+tests/skills/test_post_release_anchor.py:388: in test_finish_keeps_the_carried_anchor_of_a_repair_run
+    assert data["status"] == "complete" and data["anchor_commit"] == SHA_A
+E   KeyError: 'anchor_commit'
+____ test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[abc123] _____
+tests/skills/test_post_release_anchor.py:394: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
+    _stub(repos, "v2.0.0", "out", "--anchor", bad)
+tests/skills/test_post_release_anchor.py:211: in _stub
+    sub, word, fields, code = run_resolve(repos.work, *args)
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+_ test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ] _
+tests/skills/test_post_release_anchor.py:394: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
+    _stub(repos, "v2.0.0", "out", "--anchor", bad)
+tests/skills/test_post_release_anchor.py:211: in _stub
+    sub, word, fields, code = run_resolve(repos.work, *args)
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+_ test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] _
+tests/skills/test_post_release_anchor.py:394: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
+    _stub(repos, "v2.0.0", "out", "--anchor", bad)
+tests/skills/test_post_release_anchor.py:211: in _stub
+    sub, word, fields, code = run_resolve(repos.work, *args)
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+_ test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] _
+tests/skills/test_post_release_anchor.py:394: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
+    _stub(repos, "v2.0.0", "out", "--anchor", bad)
+tests/skills/test_post_release_anchor.py:211: in _stub
+    sub, word, fields, code = run_resolve(repos.work, *args)
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+_____ test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes _____
+tests/skills/test_post_release_anchor.py:404: in test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes
+    _stub(repos, "v2.0.0", "out", "--anchor", SHA_A)
+tests/skills/test_post_release_anchor.py:211: in _stub
+    sub, word, fields, code = run_resolve(repos.work, *args)
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+______ test_manifest_template_holds_the_anchor_keys_and_stays_schema_two _______
+tests/skills/test_post_release_manifest.py:72: in test_manifest_template_holds_the_anchor_keys_and_stays_schema_two
+    assert key in data, key
+E   AssertionError: anchor_kind
+E   assert 'anchor_kind' in {'schema_version': 2, 'status': 'incomplete', 'lineage': 'unverified', '_comment': "Machine-readable record of a release's external-surface pass. The NEXT run diffs against this to stay incremental. Carry forward unchanged entries so this stays a complete picture of the surface, not just one release's delta. Fill every field from real evidence; leave arrays empty rather than inventing entries. status is incomplete while the run is still working (a stub left by an aborted run) and complete only after the run recorded every workstream, honest red results and open gaps included; only a complete manifest can be the next run's baseline. lineage is passed, failed or unverified: the result of the tag-on-mainline check. schema_version 2 added status and lineage; a manifest of schema_version 1 has neither key and was written once at the end of its run, so it counts as complete.", 'repo': '<repo-name>', 'version': '<version, e.g. v1.4.1>', 'tag': '<git tag>', 'previous_version': None, 'previous_tag': None, 'run_mode': 'ground-up', 'generated_at': '<ISO-8601 timestamp>', 'install_surface_class': '<vm-e2e | local-deploy | package | no-install-surface>', 'feature_inventory': [{'id': '<slug>', 'name': '<capability name>', 'audience': ['user'], 'source': '<file:line or command>', 'added_in': '<version>', 'status': 'current'}], 'coverage_checklist': [{'capability': '<slug>', 'user_doc': 'present-and-current', 'tech_doc': 'n/a', 'install': 'n/a'}], 'workstreams': {'A_user_docs': {'scanned': [], 'updated': [], 'created': [], 'gaps': []}, 'B_tech_docs': {'scanned': [], 'updated': [], 'created': [], 'gaps': []}, 'C_install_deploy': {'class': '<vm-e2e | local-deploy | package | no-install-surface>', 'scanned': [], 'updated': [], 'created': [], 'gaps': [], 'e2e': {'ran': False, 'result': 'not-applicable', 'target': '<vm coords (no secrets) | clean-container | fresh-venv | none>', 'transcript': '<path or null>', 'carried_forward_from': None}}}}
+___ test_report_template_names_the_anchor_the_tag_need_and_the_install_owner ___
+tests/skills/test_post_release_manifest.py:82: in test_report_template_names_the_anchor_the_tag_need_and_the_install_owner
+    assert "**Version / anchor:**" in text
+E   assert '**Version / anchor:**' in 'Status: incomplete\n\n<!--\nTemplate: post-release-report.md\nFill every section from real evidence. Gaps and red results are correct outcomes \u2014 report them, don\'t hide them (see refs/golden-rule-evidence.md).\nReplace <bracketed> placeholders. Delete these comment blocks in the final file.\nThe first line is the run status. The run writes this file as a stub when the RUN header is emitted, and `scripts/resolve.py finish` replaces the line with `Status: complete` at the end of Wave 5. The SC:POST-RELEASE:RESULT header stays the first HTML-comment block of the finished report.\n-->\n\n# Post-Release Report \u2014 `<version>`\n\n- **Version / tag:** `<version>` (`<tag>`)\n- **Baseline (last post-released tag):** `<prev_tag>` (or `none, ground-up run`)\n- **Run mode:** `<ground-up | additive>` \u2014 evidence: `<manifest path found, or "no prior manifest \u2192 ground-up">`\n- **Install-surface class:** `<vm-e2e | local-deploy | package | no-install-surface>`\n- **Date:** `<YYYY-MM-DD>`\n- **Branch:** `<feature-branch>`\n\n## Summary\n\n<2\u20134 sentences: what shipped in this version\'s surface work, the headline coverage number, and the honest bottom line (e.g. "all user docs current; 1 install issue found and reported").>\n\n## Coverage matrix (headline)\n\n| Capability | User doc (A) | Tech doc (B) | Install (C) |\n|---|---|---|---|\n| `<capability>` | \u2705/\u26a0\ufe0f/\u274c | \u2705/\u26a0\ufe0f/\u274c | \u2705/\u26a0\ufe0f/\u274c/n-a |\n\n<\u2705 present-and-current \xb7 \u26a0\ufe0f present-but-stale (updated this run) \xb7 \u274c missing (created / gap) \xb7 n-a not applicable>\n\n---\n\n## Workstream A \u2014 User documentation\n\n- **Scanned:** `<files/dirs>`\n- **Updated:** `<files + one-line reason each>`\n- **Gaps found:** `<capability \u2192 missing doc, with evidence>`\n- **Created:** `<new files>`\n- **Verification:** `<reflection/verification gate result / acceptance check>`\n\n## Workstream B \u2014 Technical documentation\n\n- **Scanned:** `<files/dirs>`\n- **Stale claims reconciled:** `<[CODE-CONTRADICTED] \u2192 fix>`\n- **Updated:** `<files>`\n- **Gaps found:** `<missing ADR/runbook/reference, with evidence>`\n- **Created:** `<new files>`\n- **Verification:** `<result>`\n\n## Workstream C \u2014 Install & deploy (e2e-validated)\n\n- **Surface class:** `<class>` \u2014 evidence: `<what was found>`\n- **E2E target:** `<VM coordinates (no secrets) / clean container / fresh venv / n-a>`\n- **Result:** `<GREEN | RED | carried-forward | n-a>`\n- **Transcript:** `<path to saved transcript (secrets scrubbed)>`\n- **Updated/created scripts:** `<files + re-validation note>`\n\n<!-- If RED: state exactly where it failed, the error, and the suspected cause. Do NOT mark C complete. -->\n<!-- If carried-forward (additive): "install surface unchanged since <prev_tag>; prior green carried forward, not re-run." -->\n\n### E2E transcript\n\n```text\n<paste the real transcript, or link the saved file. Secrets scrubbed.>\n```\n\n---\n\n## Honest gap list (all workstreams)\n\n| # | Workstream | Gap | Evidence | Proposed remedy |\n|---|---|---|---|---|\n| 1 | `<A-C>` | `<what\'s missing/broken>` | `<file:line / transcript>` | `<what to do>` |\n\n## Artifacts\n\n- Report: `<path>`\n- Manifest: `<path>`\n- E2E transcript(s): `<path(s)>`\n\n## Suggested next step\n\n<Paste-ready commit/PR command, or "review the gap list before committing." Follow the skill\'s guardrails for THIS repo: feature branch off the auto-detected default branch; PR to the repo\'s own origin (resolve from `git remote -v`, never assume an owner/name); respect the host repo\'s own staging conventions for generated/vendored dirs; commit only when asked.>\n'
+___ test_every_output_line_has_the_one_documented_shape[stub-created-anchor] ___
+tests/skills/test_post_release_manifest.py:846: in test_every_output_line_has_the_one_documented_shape
+    assert result.returncode == 0, result.stderr
+E   AssertionError: usage error: stub <version> --dir <output-dir> --templates <skill base>/templates
+E     
+E   assert 2 == 0
+E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python', '/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py', 'stub', 'v1.1.0', '--dir', 'o', '--templates', '/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/src/superclaude/skills/sc-post-release-protocol/templates', '--anchor', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', '--since', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'], returncode=2, stdout='', stderr='usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n').returncode
+=========================== short test summary info ============================
+FAILED tests/skills/test_post_release_anchor.py::test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_stub_without_an_anchor_is_the_tag_route - KeyError: 'anchor_kind'
+FAILED tests/skills/test_post_release_anchor.py::test_stub_takes_a_starting_commit_without_an_anchor - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor - KeyError: 'anchor_commit'
+FAILED tests/skills/test_post_release_anchor.py::test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor - AssertionError: assert ('DONE' == 'REFUSED'
+  
+  - REFUSED
+  + DONE)
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor - AssertionError: assert ('DONE' == 'REFUSED'
+  
+  - REFUSED
+  + DONE)
+FAILED tests/skills/test_post_release_anchor.py::test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_keeps_the_carried_anchor_of_a_repair_run - KeyError: 'anchor_commit'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[abc123] - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ] - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_manifest.py::test_manifest_template_holds_the_anchor_keys_and_stays_schema_two - AssertionError: anchor_kind
+assert 'anchor_kind' in {'schema_version': 2, 'status': 'incomplete', 'lineage': 'unverified', '_comment': "Machine-readable record of a release's external-surface pass. The NEXT run diffs against this to stay incremental. Carry forward unchanged entries so this stays a complete picture of the surface, not just one release's delta. Fill every field from real evidence; leave arrays empty rather than inventing entries. status is incomplete while the run is still working (a stub left by an aborted run) and complete only after the run recorded every workstream, honest red results and open gaps included; only a complete manifest can be the next run's baseline. lineage is passed, failed or unverified: the result of the tag-on-mainline check. schema_version 2 added status and lineage; a manifest of schema_version 1 has neither key and was written once at the end of its run, so it counts as complete.", 'repo': '<repo-name>', 'version': '<version, e.g. v1.4.1>', 'tag': '<git tag>', 'previous_version': None, 'previous_tag': None, 'run_mode': 'ground-up', 'generated_at': '<ISO-8601 timestamp>', 'install_surface_class': '<vm-e2e | local-deploy | package | no-install-surface>', 'feature_inventory': [{'id': '<slug>', 'name': '<capability name>', 'audience': ['user'], 'source': '<file:line or command>', 'added_in': '<version>', 'status': 'current'}], 'coverage_checklist': [{'capability': '<slug>', 'user_doc': 'present-and-current', 'tech_doc': 'n/a', 'install': 'n/a'}], 'workstreams': {'A_user_docs': {'scanned': [], 'updated': [], 'created': [], 'gaps': []}, 'B_tech_docs': {'scanned': [], 'updated': [], 'created': [], 'gaps': []}, 'C_install_deploy': {'class': '<vm-e2e | local-deploy | package | no-install-surface>', 'scanned': [], 'updated': [], 'created': [], 'gaps': [], 'e2e': {'ran': False, 'result': 'not-applicable', 'target': '<vm coords (no secrets) | clean-container | fresh-venv | none>', 'transcript': '<path or null>', 'carried_forward_from': None}}}}
+FAILED tests/skills/test_post_release_manifest.py::test_report_template_names_the_anchor_the_tag_need_and_the_install_owner - assert '**Version / anchor:**' in 'Status: incomplete\n\n<!--\nTemplate: post-release-report.md\nFill every section from real evidence. Gaps and red results are correct outcomes \u2014 report them, don\'t hide them (see refs/golden-rule-evidence.md).\nReplace <bracketed> placeholders. Delete these comment blocks in the final file.\nThe first line is the run status. The run writes this file as a stub when the RUN header is emitted, and `scripts/resolve.py finish` replaces the line with `Status: complete` at the end of Wave 5. The SC:POST-RELEASE:RESULT header stays the first HTML-comment block of the finished report.\n-->\n\n# Post-Release Report \u2014 `<version>`\n\n- **Version / tag:** `<version>` (`<tag>`)\n- **Baseline (last post-released tag):** `<prev_tag>` (or `none, ground-up run`)\n- **Run mode:** `<ground-up | additive>` \u2014 evidence: `<manifest path found, or "no prior manifest \u2192 ground-up">`\n- **Install-surface class:** `<vm-e2e | local-deploy | package | no-install-surface>`\n- **Date:** `<YYYY-MM-DD>`\n- **Branch:** `<feature-branch>`\n\n## Summary\n\n<2\u20134 sentences: what shipped in this version\'s surface work, the headline coverage number, and the honest bottom line (e.g. "all user docs current; 1 install issue found and reported").>\n\n## Coverage matrix (headline)\n\n| Capability | User doc (A) | Tech doc (B) | Install (C) |\n|---|---|---|---|\n| `<capability>` | \u2705/\u26a0\ufe0f/\u274c | \u2705/\u26a0\ufe0f/\u274c | \u2705/\u26a0\ufe0f/\u274c/n-a |\n\n<\u2705 present-and-current \xb7 \u26a0\ufe0f present-but-stale (updated this run) \xb7 \u274c missing (created / gap) \xb7 n-a not applicable>\n\n---\n\n## Workstream A \u2014 User documentation\n\n- **Scanned:** `<files/dirs>`\n- **Updated:** `<files + one-line reason each>`\n- **Gaps found:** `<capability \u2192 missing doc, with evidence>`\n- **Created:** `<new files>`\n- **Verification:** `<reflection/verification gate result / acceptance check>`\n\n## Workstream B \u2014 Technical documentation\n\n- **Scanned:** `<files/dirs>`\n- **Stale claims reconciled:** `<[CODE-CONTRADICTED] \u2192 fix>`\n- **Updated:** `<files>`\n- **Gaps found:** `<missing ADR/runbook/reference, with evidence>`\n- **Created:** `<new files>`\n- **Verification:** `<result>`\n\n## Workstream C \u2014 Install & deploy (e2e-validated)\n\n- **Surface class:** `<class>` \u2014 evidence: `<what was found>`\n- **E2E target:** `<VM coordinates (no secrets) / clean container / fresh venv / n-a>`\n- **Result:** `<GREEN | RED | carried-forward | n-a>`\n- **Transcript:** `<path to saved transcript (secrets scrubbed)>`\n- **Updated/created scripts:** `<files + re-validation note>`\n\n<!-- If RED: state exactly where it failed, the error, and the suspected cause. Do NOT mark C complete. -->\n<!-- If carried-forward (additive): "install surface unchanged since <prev_tag>; prior green carried forward, not re-run." -->\n\n### E2E transcript\n\n```text\n<paste the real transcript, or link the saved file. Secrets scrubbed.>\n```\n\n---\n\n## Honest gap list (all workstreams)\n\n| # | Workstream | Gap | Evidence | Proposed remedy |\n|---|---|---|---|---|\n| 1 | `<A-C>` | `<what\'s missing/broken>` | `<file:line / transcript>` | `<what to do>` |\n\n## Artifacts\n\n- Report: `<path>`\n- Manifest: `<path>`\n- E2E transcript(s): `<path(s)>`\n\n## Suggested next step\n\n<Paste-ready commit/PR command, or "review the gap list before committing." Follow the skill\'s guardrails for THIS repo: feature branch off the auto-detected default branch; PR to the repo\'s own origin (resolve from `git remote -v`, never assume an owner/name); respect the host repo\'s own staging conventions for generated/vendored dirs; commit only when asked.>\n'
+FAILED tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created-anchor] - AssertionError: usage error: stub <version> --dir <output-dir> --templates <skill base>/templates
+  
+assert 2 == 0
+ +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python', '/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py', 'stub', 'v1.1.0', '--dir', 'o', '--templates', '/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/src/superclaude/skills/sc-post-release-protocol/templates', '--anchor', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', '--since', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'], returncode=2, stdout='', stderr='usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n').returncode
+======================== 17 failed, 91 passed in 16.37s ========================
diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index 251003ecc..42786d3de 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -17,10 +17,15 @@ re-derives by hand what this script decided.
                        the highest earlier release whose manifest is a usable baseline; a FOUND
                        line also carries `anchor_commit=` and `anchor_check=` when that manifest
                        stores a 40-hex anchor commit
-  stub <version> --dir <output-dir> --templates <skill base>/templates
-                       the two output files, `incomplete`, before any scanning starts
+  stub <version> --dir <output-dir> --templates <skill base>/templates [--anchor <sha>] [--since <sha>]
+                       the two output files, `incomplete`, before any scanning starts; `--anchor`
+                       makes an anchored (before-tag) run, `--since` records where the delta starts;
+                       a tag-route stub beside a finished same-version manifest carries its anchor
   finish <version> --dir <output-dir> --lineage <passed|failed|unverified>
-                       mark the pair `complete`; a rerun's `.new` pair replaces the old pair
+                       mark the pair `complete`; a rerun's `.new` pair replaces the old pair; a pair
+                       that dropped or changed the stored anchor on the tag route, or an anchored
+                       pair whose anchor is not 40 hex, is refused (manifest-anchor-dropped,
+                       manifest-anchor-invalid)
 
 Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
 the tag is not local yet, that one tag (fetched without force, so a tag is never moved or deleted).
@@ -34,6 +39,7 @@ deleted.
 Git is always called with an argument list, never through a shell, and with prompts off.
 """
 
+import copy
 import json
 import os
 import re
@@ -584,10 +590,42 @@ def cmd_baseline(args):
 
 REPORT_NAME = "post-release-report.md"
 LINEAGE_VALUES = ("passed", "failed", "unverified")
-_STUB_USAGE = "stub <version> --dir <output-dir> --templates <skill base>/templates"
+_STUB_USAGE = (
+    "stub <version> --dir <output-dir> --templates <skill base>/templates"
+    " [--anchor <sha>] [--since <sha>]"
+)
 _FINISH_USAGE = (
     "finish <version> --dir <output-dir> --lineage <passed|failed|unverified>"
 )
+_SHA = re.compile(r"[0-9a-f]{40}")
+_E2E_NOTE = (
+    "install proof owned by release testing, rows U1 to U3 and A1 to A4, "
+    "on the commit that holds these edits"
+)
+
+
+def _optional(args, names, usage_text):
+    """(args without the optional `--flag value` pairs, {flag: value}).
+
+    A repeat, a missing value, an empty value or a value that is itself a flag is a usage error. The
+    strict `_parse` that follows still refuses every flag it does not list.
+    """
+    rest, values, i = [], {}, 0
+    while i < len(args):
+        if args[i] in names:
+            if (
+                i + 1 >= len(args)
+                or args[i] in values
+                or not args[i + 1]
+                or args[i + 1].startswith("--")
+            ):
+                usage(usage_text)
+            values[args[i]] = args[i + 1]
+            i += 2
+        else:
+            rest.append(args[i])
+            i += 1
+    return rest, values
 
 
 def _parse(args, flags, usage_text):
@@ -663,7 +701,9 @@ def _with_status(text, status):
 
 
 def cmd_stub(args):
+    args, optional = _optional(args, ("--anchor", "--since"), _STUB_USAGE)
     version, opts = _parse(args, ("--dir", "--templates"), _STUB_USAGE)
+    anchor, since = optional.get("--anchor"), optional.get("--since")
     out, templates = Path(opts["--dir"]), Path(opts["--templates"])
     manifest_template = templates / MANIFEST_NAME
     report_template = templates / REPORT_NAME
@@ -677,7 +717,7 @@ def cmd_stub(args):
     if _symlinked(out):
         emit("stub", "REFUSED", reason="output-symlink")
         return
-    mode, final = "fresh", out / MANIFEST_NAME
+    mode, final, existing = "fresh", out / MANIFEST_NAME, None
     if final.exists():
         existing = _read_manifest(final)
         if existing is None or existing.get("version") != version:
@@ -689,11 +729,24 @@ def cmd_stub(args):
             emit("stub", "REFUSED", reason="existing-manifest-not-replaceable")
             return
     suffix = ".new" if mode == "beside" else ""
-    manifest = dict(template, version=version, tag=version)
-    manifest.update(status="incomplete", lineage="unverified")
+    manifest = copy.deepcopy(template)
+    manifest.update(version=version, tag=version, status="incomplete")
+    manifest.update(lineage="unverified")
+    # The carry rule: a tag-route run beside a finished same-version manifest keeps its stored anchor,
+    # so a repair run after the tag never destroys it (`finish` refuses a pair that dropped it).
+    carried = (existing or {}).get("anchor_commit") if mode == "beside" else None
+    carried = carried if isinstance(carried, str) and carried else None
+    stored = anchor or carried
+    manifest.update(
+        anchor_kind="commit" if anchor else "tag", anchor_commit=stored, since=since
+    )
+    if anchor:
+        e2e = manifest["workstreams"]["C_install_deploy"]["e2e"]
+        e2e.update(ran=False, result="not-applicable", note=_E2E_NOTE)
     report = report_template.read_text(encoding="utf-8")
-    for placeholder in ("`<version>`", "`<tag>`"):
-        report = report.replace(placeholder, f"`{version}`")
+    report = report.replace("`<anchor_commit>`", f"`{stored or 'none (tag route)'}`")
+    report = report.replace("`<tag>`", f"`{'untagged' if anchor else version}`")
+    report = report.replace("`<version>`", f"`{version}`")
     out.mkdir(parents=True, exist_ok=True)
     manifest_path, report_path = (
         out / (MANIFEST_NAME + suffix),
@@ -742,6 +795,20 @@ def cmd_finish(args):
     if tag != version:
         emit("finish", "REFUSED", reason="manifest-other-tag")
         return
+    anchor = data.get("anchor_commit")
+    if data.get("anchor_kind") == "commit" and not (
+        isinstance(anchor, str) and _SHA.fullmatch(anchor)
+    ):
+        emit("finish", "REFUSED", reason="manifest-anchor-invalid")
+        return
+    if beside and data.get("anchor_kind") != "commit":
+        # A tag-route rerun carries the anchor of the finished manifest beside it unchanged: a pair
+        # that lost it, or holds another value, would make the next release diff from somewhere else.
+        old = _read_manifest(out / MANIFEST_NAME)
+        stored = old.get("anchor_commit") if old and _is_complete(old) else None
+        if stored and anchor != stored:
+            emit("finish", "REFUSED", reason="manifest-anchor-dropped")
+            return
     if not report_path.is_file():
         emit("finish", "REFUSED", reason="report-missing")
         return
diff --git a/src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json b/src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json
index d2933170a..630614934 100644
--- a/src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json
+++ b/src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json
@@ -2,10 +2,13 @@
   "schema_version": 2,
   "status": "incomplete",
   "lineage": "unverified",
-  "_comment": "Machine-readable record of a release's external-surface pass. The NEXT run diffs against this to stay incremental. Carry forward unchanged entries so this stays a complete picture of the surface, not just one release's delta. Fill every field from real evidence; leave arrays empty rather than inventing entries. status is incomplete while the run is still working (a stub left by an aborted run) and complete only after the run recorded every workstream, honest red results and open gaps included; only a complete manifest can be the next run's baseline. lineage is passed, failed or unverified: the result of the tag-on-mainline check. schema_version 2 added status and lineage; a manifest of schema_version 1 has neither key and was written once at the end of its run, so it counts as complete.",
+  "_comment": "Machine-readable record of a release's external-surface pass. The NEXT run diffs against this to stay incremental. Carry forward unchanged entries so this stays a complete picture of the surface, not just one release's delta. Fill every field from real evidence; leave arrays empty rather than inventing entries. status is incomplete while the run is still working (a stub left by an aborted run) and complete only after the run recorded every workstream, honest red results and open gaps included; only a complete manifest can be the next run's baseline. lineage is passed, failed or unverified: the result of the tag-on-mainline check. schema_version 2 added status and lineage; a manifest of schema_version 1 has neither key and was written once at the end of its run, so it counts as complete. anchor_kind is commit for a run anchored to a commit before any tag exists and tag for a run anchored to the release tag; anchor_commit is the 40-hex commit scanned (the next run's diff base, or null when none is stored); since is the commit a run was told to start its delta from, or null. These three only add: schema_version stays 2, and a manifest without them is read as no stored anchor, so its tag is the diff base.",
   "repo": "<repo-name>",
   "version": "<version, e.g. v1.4.1>",
   "tag": "<git tag>",
+  "anchor_kind": "<commit | tag>",
+  "anchor_commit": null,
+  "since": null,
   "previous_version": null,
   "previous_tag": null,
   "run_mode": "ground-up",
@@ -53,7 +56,8 @@
         "result": "not-applicable",
         "target": "<vm coords (no secrets) | clean-container | fresh-venv | none>",
         "transcript": "<path or null>",
-        "carried_forward_from": null
+        "carried_forward_from": null,
+        "note": null
       }
     }
   }
diff --git a/src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md b/src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md
index 4296b8145..5789ab1f4 100644
--- a/src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md
+++ b/src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md
@@ -9,9 +9,10 @@ The first line is the run status. The run writes this file as a stub when the RU
 
 # Post-Release Report — `<version>`
 
-- **Version / tag:** `<version>` (`<tag>`)
-- **Baseline (last post-released tag):** `<prev_tag>` (or `none, ground-up run`)
+- **Version / anchor:** `<version>` at `<anchor_commit>` (tag: `<tag>`)
+- **Baseline (diff base: the stored anchor, `--since`, or the tag):** `<prev_tag>` (or `none, ground-up run`)
 - **Run mode:** `<ground-up | additive>` — evidence: `<manifest path found, or "no prior manifest → ground-up">`
+- **Needs the tag:** `<what this run could not prove before a tag exists, or none>`
 - **Install-surface class:** `<vm-e2e | local-deploy | package | no-install-surface>`
 - **Date:** `<YYYY-MM-DD>`
 - **Branch:** `<feature-branch>`
@@ -51,7 +52,7 @@ The first line is the run status. The run writes this file as a stub when the RU
 
 - **Surface class:** `<class>` — evidence: `<what was found>`
 - **E2E target:** `<VM coordinates (no secrets) / clean container / fresh venv / n-a>`
-- **Result:** `<GREEN | RED | carried-forward | n-a>`
+- **Result:** `<GREEN | RED | carried-forward | n-a | n-a: proof owned by release testing (anchor route)>`
 - **Transcript:** `<path to saved transcript (secrets scrubbed)>`
 - **Updated/created scripts:** `<files + re-validation note>`
 
@@ -80,4 +81,6 @@ The first line is the run status. The run writes this file as a stub when the RU
 
 ## Suggested next step
 
+On the anchor route: Nothing to run: the caller commits these edits.
+
 <Paste-ready commit/PR command, or "review the gap list before committing." Follow the skill's guardrails for THIS repo: feature branch off the auto-detected default branch; PR to the repo's own origin (resolve from `git remote -v`, never assume an owner/name); respect the host repo's own staging conventions for generated/vendored dirs; commit only when asked.>
diff --git a/tests/skills/test_post_release_anchor.py b/tests/skills/test_post_release_anchor.py
index 666e4d6d0..20098090f 100644
--- a/tests/skills/test_post_release_anchor.py
+++ b/tests/skills/test_post_release_anchor.py
@@ -14,6 +14,7 @@ import pytest
 
 from tests.skills.post_release_fixtures import (
     SCRIPT,
+    TEMPLATES,
     env,
     git,
     make_repos,
@@ -196,3 +197,218 @@ def test_baseline_ignores_a_stored_anchor_that_is_not_40_hex(tmp_path):
     word, fields = _baseline(repos, "v2.0.0")
     assert word == "FOUND"
     assert "anchor_commit" not in fields
+
+
+# --- stub: the anchor fields and the carry rule (case 4) -------------------------------------------
+
+MANIFEST = "post-release-manifest.json"
+REPORT = "post-release-report.md"
+SHA_B = "b" * 40
+
+
+def _stub(repos, version, rel, *extra):
+    args = ("stub", version, "--dir", rel, "--templates", str(TEMPLATES), *extra)
+    sub, word, fields, code = run_resolve(repos.work, *args)
+    assert sub == "stub" and code == 0
+    return word, fields
+
+
+def _finish(repos, version, rel, lineage="passed"):
+    args = ("finish", version, "--dir", rel, "--lineage", lineage)
+    sub, word, fields, code = run_resolve(repos.work, *args)
+    assert sub == "finish" and code == 0
+    return word, fields
+
+
+def _load(repos, rel, name=MANIFEST):
+    return json.loads((repos.work / rel / name).read_text(encoding="utf-8"))
+
+
+def test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists(tmp_path):
+    repos = make_repos(tmp_path)
+    assert git(repos.work, "tag", "--list") == ""
+    word, fields = _stub(repos, "v2.0.0", "out", "--anchor", SHA_A, "--since", SHA_B)
+    assert word == "CREATED" and fields["mode"] == "fresh"
+    data = _load(repos, "out")
+    assert data["anchor_kind"] == "commit"
+    assert data["anchor_commit"] == SHA_A
+    assert data["since"] == SHA_B
+    assert data["version"] == data["tag"] == "v2.0.0"
+    assert data["status"] == "incomplete"
+    e2e = data["workstreams"]["C_install_deploy"]["e2e"]
+    assert e2e["ran"] is False and e2e["result"] == "not-applicable"
+    assert "release testing" in e2e["note"]
+
+
+def test_stub_without_an_anchor_is_the_tag_route(tmp_path):
+    repos = make_repos(tmp_path)
+    _stub(repos, "v2.0.0", "out")
+    data = _load(repos, "out")
+    assert data["anchor_kind"] == "tag"
+    assert data["anchor_commit"] is None and data["since"] is None
+    assert data["workstreams"]["C_install_deploy"]["e2e"]["note"] is None
+
+
+def test_stub_takes_a_starting_commit_without_an_anchor(tmp_path):
+    repos = make_repos(tmp_path)
+    _stub(repos, "v2.0.0", "out", "--since", SHA_B)
+    data = _load(repos, "out")
+    assert data["anchor_kind"] == "tag" and data["since"] == SHA_B
+
+
+def test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor(tmp_path):
+    repos = make_repos(tmp_path)
+    rel = "docs/testing/v2.0.0"
+    _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
+    (repos.work / rel / REPORT).write_text(
+        "Status: complete\n\nold\n", encoding="utf-8"
+    )
+    word, fields = _stub(repos, "v2.0.0", rel)
+    assert word == "CREATED" and fields["mode"] == "beside"
+    assert _load(repos, rel, MANIFEST + ".new")["anchor_commit"] == SHA_A
+    # the finished pair beside it is untouched
+    assert _load(repos, rel)["anchor_commit"] == SHA_A
+
+
+def test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag(tmp_path):
+    repos = make_repos(tmp_path)
+    _stub(repos, "v2.0.0", "out", "--anchor", SHA_A)
+    report = (repos.work / "out" / REPORT).read_text(encoding="utf-8")
+    body = report.split("-->", 1)[1]
+    assert f"`v2.0.0` at `{SHA_A}`" in body
+    assert "untagged" in body
+    assert "Needs the tag:" in body
+    assert "<anchor_commit>" not in body
+
+
+@pytest.mark.parametrize(
+    "extra",
+    [
+        ("--bogus", "x"),
+        ("--anchor",),
+        ("--anchor", SHA_A, "--anchor", SHA_B),
+        ("--since",),
+    ],
+)
+def test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat(
+    tmp_path, extra
+):
+    """Regression guard for the strict parser: the optional flags must not loosen it."""
+    repos = make_repos(tmp_path)
+    result = subprocess.run(
+        [
+            sys.executable,
+            str(SCRIPT),
+            "stub",
+            "v2.0.0",
+            "--dir",
+            "out",
+            "--templates",
+            str(TEMPLATES),
+            *extra,
+        ],
+        cwd=repos.work,
+        env=env(),
+        text=True,
+        capture_output=True,
+    )
+    assert result.returncode == 2
+    assert not (repos.work / "out").exists()
+
+
+# --- finish: the anchor refusals and the anchored finish (case 5) ----------------------------------
+
+
+def test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor(tmp_path):
+    repos = make_repos(tmp_path)
+    rel = "docs/testing/v2.0.0"
+    _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
+    (repos.work / rel / REPORT).write_text(
+        "Status: complete\n\nold\n", encoding="utf-8"
+    )
+    _stub(repos, "v2.0.0", rel)
+    new = _load(repos, rel, MANIFEST + ".new")
+    new["anchor_commit"] = None
+    (repos.work / rel / (MANIFEST + ".new")).write_text(
+        json.dumps(new), encoding="utf-8"
+    )
+    word, fields = _finish(repos, "v2.0.0", rel)
+    assert word == "REFUSED" and fields["reason"] == "manifest-anchor-dropped"
+    assert _load(repos, rel, MANIFEST + ".new")["status"] == "incomplete"
+    assert (
+        _load(repos, rel)["anchor_commit"] == SHA_A
+    )  # the old pair is still the finished one
+
+
+def test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor(tmp_path):
+    repos = make_repos(tmp_path)
+    rel = "docs/testing/v2.0.0"
+    _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
+    (repos.work / rel / REPORT).write_text(
+        "Status: complete\n\nold\n", encoding="utf-8"
+    )
+    _stub(repos, "v2.0.0", rel)
+    new = _load(repos, rel, MANIFEST + ".new")
+    new["anchor_commit"] = (
+        SHA_B  # for example the tagged commit instead of the stored anchor
+    )
+    (repos.work / rel / (MANIFEST + ".new")).write_text(
+        json.dumps(new), encoding="utf-8"
+    )
+    word, fields = _finish(repos, "v2.0.0", rel)
+    assert word == "REFUSED" and fields["reason"] == "manifest-anchor-dropped"
+    assert _load(repos, rel)["anchor_commit"] == SHA_A
+
+
+def test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own(tmp_path):
+    """The carry rule is for the tag route: an anchored rerun stores its own new anchor."""
+    repos = make_repos(tmp_path)
+    rel = "docs/testing/v2.0.0"
+    _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
+    (repos.work / rel / REPORT).write_text(
+        "Status: complete\n\nold\n", encoding="utf-8"
+    )
+    _stub(repos, "v2.0.0", rel, "--anchor", SHA_B)
+    word, fields = _finish(repos, "v2.0.0", rel)
+    assert word == "DONE" and fields["mode"] == "beside"
+    assert _load(repos, rel)["anchor_commit"] == SHA_B
+
+
+def test_finish_keeps_the_carried_anchor_of_a_repair_run(tmp_path):
+    repos = make_repos(tmp_path)
+    rel = "docs/testing/v2.0.0"
+    _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
+    (repos.work / rel / REPORT).write_text(
+        "Status: complete\n\nold\n", encoding="utf-8"
+    )
+    _stub(repos, "v2.0.0", rel)
+    word, fields = _finish(repos, "v2.0.0", rel)
+    assert word == "DONE" and fields["mode"] == "beside"
+    data = _load(repos, rel)
+    assert data["status"] == "complete" and data["anchor_commit"] == SHA_A
+
+
+@pytest.mark.parametrize("bad", ["abc123", "Z" * 40, SHA_A[:-1], SHA_A + "a"])
+def test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex(tmp_path, bad):
+    repos = make_repos(tmp_path)
+    _stub(repos, "v2.0.0", "out", "--anchor", bad)
+    word, fields = _finish(repos, "v2.0.0", "out")
+    assert word == "REFUSED" and fields["reason"] == "manifest-anchor-invalid"
+    assert _load(repos, "out")["status"] == "incomplete"
+    first_line = (repos.work / "out" / REPORT).read_text().splitlines()[0]
+    assert first_line == "Status: incomplete"
+
+
+def test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes(tmp_path):
+    repos = make_repos(tmp_path)
+    _stub(repos, "v2.0.0", "out", "--anchor", SHA_A)
+    word, fields = _finish(repos, "v2.0.0", "out", "unverified")
+    assert word == "DONE" and fields["mode"] == "inplace"
+    data = _load(repos, "out")
+    assert data["status"] == "complete" and data["lineage"] == "unverified"
+    assert data["anchor_commit"] == SHA_A and data["tag"] == "v2.0.0"
+    # and it is the baseline of the next release, with its stored anchor
+    sub, word, fields, code = run_resolve(
+        repos.work, "baseline", "v2.1.0", "--output", "out"
+    )
+    assert word == "FOUND" and fields["anchor_commit"] == SHA_A
diff --git a/tests/skills/test_post_release_manifest.py b/tests/skills/test_post_release_manifest.py
index b60fc59c8..2b0d392df 100644
--- a/tests/skills/test_post_release_manifest.py
+++ b/tests/skills/test_post_release_manifest.py
@@ -65,6 +65,28 @@ def test_manifest_template_workstreams_are_still_only_a_b_c():
         assert not [key for key in row if "guide" in key], row
 
 
+def test_manifest_template_holds_the_anchor_keys_and_stays_schema_two():
+    data = _template()
+    assert data["schema_version"] == 2
+    for key in ("anchor_kind", "anchor_commit", "since"):
+        assert key in data, key
+    assert data["anchor_commit"] is None and data["since"] is None
+    assert "note" in data["workstreams"]["C_install_deploy"]["e2e"]
+    comment = data["_comment"]
+    for word in ("anchor_kind", "anchor_commit", "since"):
+        assert word in comment, word
+
+
+def test_report_template_names_the_anchor_the_tag_need_and_the_install_owner():
+    text = _REPORT.read_text(encoding="utf-8")
+    assert "**Version / anchor:**" in text
+    assert "**Version / tag:**" not in text
+    assert "diff base: the stored anchor, `--since`, or the tag" in text
+    assert "**Needs the tag:**" in text
+    assert "n-a: proof owned by release testing (anchor route)" in text
+    assert "Nothing to run: the caller commits these edits" in text
+
+
 def test_report_template_first_line_is_the_run_status():
     first = _REPORT.read_text(encoding="utf-8").splitlines()[0]
     assert first == "Status: incomplete"
@@ -557,6 +579,7 @@ def test_finish_writes_the_report_before_the_manifest_becomes_complete(
     ],
 )
 def test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for(tmp_path, existing):
+    """Regression guard: an earlier refusal kept unchanged."""
     repos = make_repos(tmp_path)
     _put_raw(repos, "out", existing)
     word, fields = _stub(repos, "v1.1.0", "out")
@@ -566,6 +589,7 @@ def test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for(tmp_path, existi
 
 
 def test_stub_refuses_when_a_template_is_missing(tmp_path):
+    """Regression guard: an earlier refusal kept unchanged."""
     repos = make_repos(tmp_path)
     word, fields = _stub(repos, "v1.1.0", "out", templates=repos.work / "no-templates")
     assert word == "REFUSED" and fields["reason"] == "template-missing"
@@ -575,6 +599,7 @@ def test_stub_refuses_when_a_template_is_missing(tmp_path):
 def test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken(
     tmp_path,
 ):
+    """Regression guard: the earlier finish refusals kept unchanged."""
     repos = make_repos(tmp_path)
     word, fields = _finish(repos, "v1.1.0", "none-here")
     assert word == "REFUSED" and fields["reason"] == "manifest-missing"
@@ -596,6 +621,7 @@ def test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken
 
 
 def test_finish_refuses_a_manifest_whose_tag_differs_from_the_version(tmp_path):
+    """Regression guard: an earlier refusal kept unchanged."""
     # PR 1389 review: `baseline` orders releases by the manifest tag, so a manifest finished for
     # one version under another tag would be taken as that other release.
     repos = make_repos(tmp_path)
@@ -644,6 +670,7 @@ def test_a_planted_symlink_at_the_old_temp_name_is_never_written_through(
 
 
 def test_stub_and_finish_refuse_an_output_folder_reached_through_a_symlink(tmp_path):
+    """Regression guard: an earlier refusal kept unchanged."""
     repos = make_repos(tmp_path)
     (repos.work / "real").mkdir()
     (repos.work / "link").symlink_to(repos.work / "real")
@@ -656,6 +683,7 @@ def test_stub_and_finish_refuse_an_output_folder_reached_through_a_symlink(tmp_p
 
 
 def test_stub_refuses_a_manifest_or_report_that_is_itself_a_symlink(tmp_path):
+    """Regression guard: an earlier refusal kept unchanged."""
     repos = make_repos(tmp_path)
     other = tmp_path / "other"
     other.mkdir()
@@ -729,7 +757,7 @@ def test_finish_with_an_unknown_lineage_is_a_usage_error(tmp_path):
 
 # A value is plain text or a shell-quoted word (a folder name with spaces is printed quoted).
 _LINE = re.compile(
-    r"^RESOLVE (tag|lineage|baseline|stub|finish) [A-Z_]+( [a-z_]+=(?:[^\s']|'[^']*')*)*$"
+    r"^RESOLVE (tag|lineage|anchor|baseline|stub|finish) [A-Z_]+( [a-z_]+=(?:[^\s']|'[^']*')*)*$"
 )
 
 
@@ -754,6 +782,20 @@ _SHAPE_CASES = [
     pytest.param(None, ("tag", "bad..name"), "TAG_BAD_NAME", id="tag-bad-name"),
     pytest.param(_prep_tag, ("lineage", "v1.1.0"), "PASSED", id="lineage-passed"),
     pytest.param(None, ("lineage", "v9.9.9"), "TAG_MISSING", id="lineage-missing"),
+    # Regression guards: the two `anchor` cases below already hold on the code before this task
+    # (the subcommand came in the task before); they keep its lines in the one documented shape.
+    pytest.param(
+        None,
+        ("anchor", "v1.1.0", "--commit", "no-such-ref"),
+        "ANCHOR_BAD_REF",
+        id="anchor-bad-ref-regression-guard",
+    ),
+    pytest.param(
+        None,
+        ("anchor", "v1.1.0", "--commit", "HEAD"),
+        "ANCHOR_VERSION_UNKNOWN",
+        id="anchor-version-unknown-regression-guard",
+    ),
     pytest.param(None, ("baseline", "v1.1.0"), "NONE", id="baseline-none"),
     pytest.param(
         _prep_finished,
@@ -762,6 +804,12 @@ _SHAPE_CASES = [
         id="baseline-found",
     ),
     pytest.param(None, _STUB, "CREATED", id="stub-created"),
+    pytest.param(
+        None,
+        (*_STUB, "--anchor", "a" * 40, "--since", "b" * 40),
+        "CREATED",
+        id="stub-created-anchor",
+    ),
     pytest.param(
         None,
         ("stub", "v1.1.0", "--dir", "o", "--templates", "nowhere"),

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-green.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-green.log
index a57e761a9..6b6b1bd3a 100644
--- a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-green.log
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-green.log
@@ -1,45 +1,158 @@
-# green run, Task 3 (after the fix pass)
+# T3 green run: after the code and template change
 ============================= test session starts ==============================
-platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python
 SuperClaude: 6.4.1
 rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
 configfile: pyproject.toml
 plugins: anyio-4.16.0, superclaude-6.4.1
-collected 1887 items
+collecting ... collected 147 items
 
-tests/skills/test_post_release_anchor.py ............................... [  1%]
-..                                                                       [  1%]
-tests/skills/test_post_release_manifest.py ............................. [  3%]
-..............................................                           [  5%]
-tests/skills/test_post_release_resolve.py .............................. [  7%]
-.........                                                                [  7%]
-tests/skills/test_post_release_contract.py ............................. [  9%]
-...........................................................              [ 12%]
-tests/skills/test_post_release_base_branch.py ........                   [ 12%]
-tests/commands/test_post_release_command.py ........                     [ 13%]
-tests/skills/test_worker_contract.py ................................... [ 15%]
-........................................................................ [ 18%]
-........................................................................ [ 22%]
-........................................................................ [ 26%]
-........................................................................ [ 30%]
-........................................................................ [ 34%]
-........................................................................ [ 38%]
-........................................................................ [ 41%]
-........................................................................ [ 45%]
-........................................................................ [ 49%]
-........................................................................ [ 53%]
-........................................................................ [ 57%]
-........................................................................ [ 60%]
-........................................................................ [ 64%]
-........................................................................ [ 68%]
-........................................................................ [ 72%]
-........................................................................ [ 76%]
-........................................................................ [ 80%]
-........................................................................ [ 83%]
-........................................................................ [ 87%]
-........................................................................ [ 91%]
-...................................................................      [ 95%]
-tests/unit/test_cli_install.py ......................................... [ 97%]
-.....................................................                    [100%]
+tests/skills/test_post_release_anchor.py::test_anchor_on_an_untagged_commit_that_holds_the_default_branch_tip_passes PASSED [  0%]
+tests/skills/test_post_release_anchor.py::test_anchor_whose_history_lacks_the_default_branch_tip_is_failed PASSED [  1%]
+tests/skills/test_post_release_anchor.py::test_anchor_is_unverified_when_the_fetch_fails PASSED [  2%]
+tests/skills/test_post_release_anchor.py::test_anchor_that_is_not_a_commit_is_bad_ref PASSED [  2%]
+tests/skills/test_post_release_anchor.py::test_anchor_holding_another_version_is_wrong_version PASSED [  3%]
+tests/skills/test_post_release_anchor.py::test_anchor_with_no_package_metadata_is_version_unknown PASSED [  4%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[package.json-{"name": "x", "version": "2.0.0"}] PASSED [  4%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[Cargo.toml-[package]\nname = "x"\nversion = "2.0.0"\n] PASSED [  5%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[pyproject.toml-[project]\nname = "x"\nversion = "2.0.0"\n] PASSED [  6%]
+tests/skills/test_post_release_anchor.py::test_anchor_without_arguments_is_a_usage_error PASSED [  6%]
+tests/skills/test_post_release_anchor.py::test_anchor_writes_nothing_but_the_tracking_ref PASSED [  7%]
+tests/skills/test_post_release_anchor.py::test_baseline_prints_the_stored_anchor_and_that_its_object_exists PASSED [  8%]
+tests/skills/test_post_release_anchor.py::test_baseline_says_when_the_stored_anchor_object_is_missing PASSED [  8%]
+tests/skills/test_post_release_anchor.py::test_baseline_of_a_manifest_without_an_anchor_prints_neither_key PASSED [  9%]
+tests/skills/test_post_release_anchor.py::test_baseline_ignores_a_stored_anchor_that_is_not_40_hex PASSED [ 10%]
+tests/skills/test_post_release_anchor.py::test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists PASSED [ 10%]
+tests/skills/test_post_release_anchor.py::test_stub_without_an_anchor_is_the_tag_route PASSED [ 11%]
+tests/skills/test_post_release_anchor.py::test_stub_takes_a_starting_commit_without_an_anchor PASSED [ 12%]
+tests/skills/test_post_release_anchor.py::test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor PASSED [ 12%]
+tests/skills/test_post_release_anchor.py::test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag PASSED [ 13%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra0] PASSED [ 14%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra1] PASSED [ 14%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra2] PASSED [ 15%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra3] PASSED [ 16%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor PASSED [ 17%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor PASSED [ 17%]
+tests/skills/test_post_release_anchor.py::test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own PASSED [ 18%]
+tests/skills/test_post_release_anchor.py::test_finish_keeps_the_carried_anchor_of_a_repair_run PASSED [ 19%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[abc123] PASSED [ 19%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ] PASSED [ 20%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] PASSED [ 21%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] PASSED [ 21%]
+tests/skills/test_post_release_anchor.py::test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes PASSED [ 22%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_is_schema_two_and_starts_incomplete PASSED [ 23%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_comment_names_the_allowed_values PASSED [ 23%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_workstreams_are_still_only_a_b_c PASSED [ 24%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_holds_the_anchor_keys_and_stays_schema_two PASSED [ 25%]
+tests/skills/test_post_release_manifest.py::test_report_template_names_the_anchor_the_tag_need_and_the_install_owner PASSED [ 25%]
+tests/skills/test_post_release_manifest.py::test_report_template_first_line_is_the_run_status PASSED [ 26%]
+tests/skills/test_post_release_manifest.py::test_report_template_keeps_the_never_assume_an_owner_line PASSED [ 27%]
+tests/skills/test_post_release_manifest.py::test_incomplete_manifest_is_refused_as_a_baseline PASSED [ 27%]
+tests/skills/test_post_release_manifest.py::test_complete_manifest_with_red_install_and_open_gaps_is_accepted PASSED [ 28%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[published-and-local] PASSED [ 29%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[origin-only] PASSED [ 29%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[local-moved] PASSED [ 30%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[local-only] PASSED [ 31%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[origin-unreachable] PASSED [ 31%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[nowhere] PASSED [ 32%]
+tests/skills/test_post_release_manifest.py::test_baseline_gives_both_commits_when_the_local_baseline_tag_differs PASSED [ 33%]
+tests/skills/test_post_release_manifest.py::test_lineage_of_the_baseline_tag_makes_an_origin_only_tag_local PASSED [ 34%]
+tests/skills/test_post_release_manifest.py::test_a_baseline_tag_that_exists_nowhere_cannot_be_fetched PASSED [ 34%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_no_manifest_prints_no_tag_check PASSED [ 35%]
+tests/skills/test_post_release_manifest.py::test_schema_one_manifest_with_no_status_is_accepted PASSED [ 36%]
+tests/skills/test_post_release_manifest.py::test_manifest_without_status_and_not_schema_one_is_not_a_baseline PASSED [ 36%]
+tests/skills/test_post_release_manifest.py::test_two_manifests_with_one_tag_pick_the_later_generated_at PASSED [ 37%]
+tests/skills/test_post_release_manifest.py::test_same_tag_and_same_time_falls_back_to_the_path_in_text_order PASSED [ 38%]
+tests/skills/test_post_release_manifest.py::test_generated_at_is_compared_as_a_point_in_time_not_as_text PASSED [ 38%]
+tests/skills/test_post_release_manifest.py::test_one_instant_written_in_two_zones_is_a_tie_and_path_order_decides PASSED [ 39%]
+tests/skills/test_post_release_manifest.py::test_a_time_that_cannot_be_read_loses_to_one_that_can PASSED [ 40%]
+tests/skills/test_post_release_manifest.py::test_prerelease_sorts_below_its_release_and_above_the_release_before PASSED [ 40%]
+tests/skills/test_post_release_manifest.py::test_a_release_is_not_a_baseline_for_its_own_prerelease PASSED [ 41%]
+tests/skills/test_post_release_manifest.py::test_tags_are_ordered_as_numbers_not_as_text PASSED [ 42%]
+tests/skills/test_post_release_manifest.py::test_manifest_only_in_a_custom_output_directory_is_found PASSED [ 42%]
+tests/skills/test_post_release_manifest.py::test_no_tag_and_broken_json_are_skipped_and_counted PASSED [ 43%]
+tests/skills/test_post_release_manifest.py::test_a_version_equal_to_a_manifest_tag_is_not_a_baseline_for_itself PASSED [ 44%]
+tests/skills/test_post_release_manifest.py::test_nothing_found_says_so_with_a_reason PASSED [ 44%]
+tests/skills/test_post_release_manifest.py::test_a_version_that_is_not_a_version_number_is_reported PASSED [ 45%]
+tests/skills/test_post_release_manifest.py::test_behind_counts_origin_commits_the_checkout_lacks PASSED [ 46%]
+tests/skills/test_post_release_manifest.py::test_baseline_writes_nothing PASSED [ 46%]
+tests/skills/test_post_release_manifest.py::test_behind_is_unknown_without_a_default_branch_or_a_tracking_ref PASSED [ 47%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args0] PASSED [ 48%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args1] PASSED [ 48%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args2] PASSED [ 49%]
+tests/skills/test_post_release_manifest.py::test_stub_writes_an_incomplete_pair_with_version_and_tag_filled_in PASSED [ 50%]
+tests/skills/test_post_release_manifest.py::test_a_stub_left_by_an_aborted_run_is_not_a_baseline PASSED [ 51%]
+tests/skills/test_post_release_manifest.py::test_finish_turns_the_stub_into_the_baseline_of_the_next_version PASSED [ 51%]
+tests/skills/test_post_release_manifest.py::test_a_rerun_of_a_finished_version_keeps_the_finished_manifest_until_finish PASSED [ 52%]
+tests/skills/test_post_release_manifest.py::test_stub_leaves_an_earlier_incomplete_stub_replaceable PASSED [ 53%]
+tests/skills/test_post_release_manifest.py::test_finish_writes_the_report_before_the_manifest_becomes_complete[inplace] PASSED [ 53%]
+tests/skills/test_post_release_manifest.py::test_finish_writes_the_report_before_the_manifest_becomes_complete[beside] PASSED [ 54%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for[{ broken] PASSED [ 55%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for[{"version": "v1.0.0", "tag": "v1.0.0", "status": "complete"}] PASSED [ 55%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_when_a_template_is_missing PASSED [ 56%]
+tests/skills/test_post_release_manifest.py::test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken PASSED [ 57%]
+tests/skills/test_post_release_manifest.py::test_finish_refuses_a_manifest_whose_tag_differs_from_the_version PASSED [ 57%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-manifest.json-existing] PASSED [ 58%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-manifest.json-dangling] PASSED [ 59%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-report.md-existing] PASSED [ 59%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-report.md-dangling] PASSED [ 60%]
+tests/skills/test_post_release_manifest.py::test_stub_and_finish_refuse_an_output_folder_reached_through_a_symlink PASSED [ 61%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_a_manifest_or_report_that_is_itself_a_symlink PASSED [ 61%]
+tests/skills/test_post_release_manifest.py::test_an_output_folder_outside_the_repository_is_refused_through_a_linked_ancestor PASSED [ 62%]
+tests/skills/test_post_release_manifest.py::test_a_folder_with_spaces_round_trips_through_stub_finish_and_baseline PASSED [ 63%]
+tests/skills/test_post_release_manifest.py::test_a_free_text_value_still_shows_its_spaces_as_underscores PASSED [ 63%]
+tests/skills/test_post_release_manifest.py::test_finish_with_an_unknown_lineage_is_a_usage_error PASSED [ 64%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[tag-ok] PASSED [ 65%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[tag-bad-name] PASSED [ 65%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[lineage-passed] PASSED [ 66%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[lineage-missing] PASSED [ 67%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[anchor-bad-ref-regression-guard] PASSED [ 68%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[anchor-version-unknown-regression-guard] PASSED [ 68%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[baseline-none] PASSED [ 69%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[baseline-found] PASSED [ 70%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created] PASSED [ 70%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created-anchor] PASSED [ 71%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-refused] PASSED [ 72%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[finish-done] PASSED [ 72%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[finish-refused] PASSED [ 73%]
+tests/skills/test_post_release_resolve.py::test_same_commit_annotated_origin_and_lightweight_local_is_ok PASSED [ 74%]
+tests/skills/test_post_release_resolve.py::test_annotated_on_both_sides_compares_commits_not_tag_objects PASSED [ 74%]
+tests/skills/test_post_release_resolve.py::test_same_name_at_different_commits_is_tag_differs[True] PASSED [ 75%]
+tests/skills/test_post_release_resolve.py::test_same_name_at_different_commits_is_tag_differs[False] PASSED [ 76%]
+tests/skills/test_post_release_resolve.py::test_mixed_tag_kinds_at_different_commits_is_tag_differs[True] PASSED [ 76%]
+tests/skills/test_post_release_resolve.py::test_mixed_tag_kinds_at_different_commits_is_tag_differs[False] PASSED [ 77%]
+tests/skills/test_post_release_resolve.py::test_local_tag_only_is_reported_as_local_only PASSED [ 78%]
+tests/skills/test_post_release_resolve.py::test_origin_only_tag_is_reported_so_the_fetch_can_bring_it PASSED [ 78%]
+tests/skills/test_post_release_resolve.py::test_missing_tag_is_reported_as_missing PASSED [ 79%]
+tests/skills/test_post_release_resolve.py::test_only_a_longer_name_exists_is_missing_and_lists_it PASSED [ 80%]
+tests/skills/test_post_release_resolve.py::test_nested_tail_names_are_not_the_tag PASSED [ 80%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[v1.*] PASSED [ 81%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[v1.[0-9]] PASSED [ 82%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[v1?] PASSED [ 82%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[v1..2] PASSED [ 83%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[] PASSED [ 84%]
+tests/skills/test_post_release_resolve.py::test_a_name_git_refuses_is_a_bad_name[v1 2] PASSED [ 85%]
+tests/skills/test_post_release_resolve.py::test_unreachable_origin_and_no_local_tag_is_unreachable PASSED [ 85%]
+tests/skills/test_post_release_resolve.py::test_unreachable_origin_with_a_local_tag_is_local_unverified PASSED [ 86%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[ok] PASSED [ 87%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[differs] PASSED [ 87%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[local-only] PASSED [ 88%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[origin-only] PASSED [ 89%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[missing] PASSED [ 89%]
+tests/skills/test_post_release_resolve.py::test_tag_subcommand_leaves_every_ref_and_tag_alone[unreachable] PASSED [ 90%]
+tests/skills/test_post_release_resolve.py::test_default_branch_left_out_of_the_fetch_settings_still_passes PASSED [ 91%]
+tests/skills/test_post_release_resolve.py::test_a_failed_fetch_is_shown_and_is_never_a_pass PASSED [ 91%]
+tests/skills/test_post_release_resolve.py::test_a_tag_off_the_default_branch_fails_and_names_the_branches_that_hold_it PASSED [ 92%]
+tests/skills/test_post_release_resolve.py::test_lineage_compares_with_the_remote_branch_when_the_local_branch_is_stale PASSED [ 93%]
+tests/skills/test_post_release_resolve.py::test_a_tag_no_remote_branch_holds_says_so PASSED [ 93%]
+tests/skills/test_post_release_resolve.py::test_a_dangling_origin_head_falls_back_and_is_never_a_pass PASSED [ 94%]
+tests/skills/test_post_release_resolve.py::test_a_diverged_local_tag_stops_before_any_fetch PASSED [ 95%]
+tests/skills/test_post_release_resolve.py::test_the_pruning_refresh_never_deletes_a_local_tag_the_remote_lacks PASSED [ 95%]
+tests/skills/test_post_release_resolve.py::test_refresh_flag_lists_the_branches_even_when_the_check_passes PASSED [ 96%]
+tests/skills/test_post_release_resolve.py::test_lineage_passes_the_stop_words_of_the_tag_check_through[TAG_MISSING] PASSED [ 97%]
+tests/skills/test_post_release_resolve.py::test_lineage_passes_the_stop_words_of_the_tag_check_through[TAG_LOCAL_ONLY] PASSED [ 97%]
+tests/skills/test_post_release_resolve.py::test_lineage_passes_the_stop_words_of_the_tag_check_through[TAG_BAD_NAME] PASSED [ 98%]
+tests/skills/test_post_release_resolve.py::test_a_tag_that_is_not_local_after_the_fetch_stops_the_run PASSED [ 99%]
+tests/skills/test_post_release_resolve.py::test_script_builds_no_shell_string_and_names_no_branch PASSED [100%]
 
-============================ 1887 passed in 27.36s =============================
+============================= 147 passed in 22.23s =============================
diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log
index 83157f563..3edd06d1f 100644
--- a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log
@@ -1,16 +1,120 @@
-# red run, Task 3: stub, finish and template cases on the unchanged stub, finish and templates
+# T3 red run: start code d6077307, new tests only, no source or template edit
 ============================= test session starts ==============================
-platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python
 SuperClaude: 6.4.1
 rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
 configfile: pyproject.toml
 plugins: anyio-4.16.0, superclaude-6.4.1
-collected 106 items
+collecting ... collected 108 items
 
-tests/skills/test_post_release_anchor.py ...............FFFFF....FFFFFFF [ 29%]
-                                                                         [ 29%]
-tests/skills/test_post_release_manifest.py ...FF........................ [ 56%]
-..........................................F...                           [100%]
+tests/skills/test_post_release_anchor.py::test_anchor_on_an_untagged_commit_that_holds_the_default_branch_tip_passes PASSED [  0%]
+tests/skills/test_post_release_anchor.py::test_anchor_whose_history_lacks_the_default_branch_tip_is_failed PASSED [  1%]
+tests/skills/test_post_release_anchor.py::test_anchor_is_unverified_when_the_fetch_fails PASSED [  2%]
+tests/skills/test_post_release_anchor.py::test_anchor_that_is_not_a_commit_is_bad_ref PASSED [  3%]
+tests/skills/test_post_release_anchor.py::test_anchor_holding_another_version_is_wrong_version PASSED [  4%]
+tests/skills/test_post_release_anchor.py::test_anchor_with_no_package_metadata_is_version_unknown PASSED [  5%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[package.json-{"name": "x", "version": "2.0.0"}] PASSED [  6%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[Cargo.toml-[package]\nname = "x"\nversion = "2.0.0"\n] PASSED [  7%]
+tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[pyproject.toml-[project]\nname = "x"\nversion = "2.0.0"\n] PASSED [  8%]
+tests/skills/test_post_release_anchor.py::test_anchor_without_arguments_is_a_usage_error PASSED [  9%]
+tests/skills/test_post_release_anchor.py::test_anchor_writes_nothing_but_the_tracking_ref PASSED [ 10%]
+tests/skills/test_post_release_anchor.py::test_baseline_prints_the_stored_anchor_and_that_its_object_exists PASSED [ 11%]
+tests/skills/test_post_release_anchor.py::test_baseline_says_when_the_stored_anchor_object_is_missing PASSED [ 12%]
+tests/skills/test_post_release_anchor.py::test_baseline_of_a_manifest_without_an_anchor_prints_neither_key PASSED [ 12%]
+tests/skills/test_post_release_anchor.py::test_baseline_ignores_a_stored_anchor_that_is_not_40_hex PASSED [ 13%]
+tests/skills/test_post_release_anchor.py::test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists FAILED [ 14%]
+tests/skills/test_post_release_anchor.py::test_stub_without_an_anchor_is_the_tag_route FAILED [ 15%]
+tests/skills/test_post_release_anchor.py::test_stub_takes_a_starting_commit_without_an_anchor FAILED [ 16%]
+tests/skills/test_post_release_anchor.py::test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor FAILED [ 17%]
+tests/skills/test_post_release_anchor.py::test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag FAILED [ 18%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra0] PASSED [ 19%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra1] PASSED [ 20%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra2] PASSED [ 21%]
+tests/skills/test_post_release_anchor.py::test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat[extra3] PASSED [ 22%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor FAILED [ 23%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor FAILED [ 24%]
+tests/skills/test_post_release_anchor.py::test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own FAILED [ 25%]
+tests/skills/test_post_release_anchor.py::test_finish_keeps_the_carried_anchor_of_a_repair_run FAILED [ 25%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[abc123] FAILED [ 26%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ] FAILED [ 27%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] FAILED [ 28%]
+tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] FAILED [ 29%]
+tests/skills/test_post_release_anchor.py::test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes FAILED [ 30%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_is_schema_two_and_starts_incomplete PASSED [ 31%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_comment_names_the_allowed_values PASSED [ 32%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_workstreams_are_still_only_a_b_c PASSED [ 33%]
+tests/skills/test_post_release_manifest.py::test_manifest_template_holds_the_anchor_keys_and_stays_schema_two FAILED [ 34%]
+tests/skills/test_post_release_manifest.py::test_report_template_names_the_anchor_the_tag_need_and_the_install_owner FAILED [ 35%]
+tests/skills/test_post_release_manifest.py::test_report_template_first_line_is_the_run_status PASSED [ 36%]
+tests/skills/test_post_release_manifest.py::test_report_template_keeps_the_never_assume_an_owner_line PASSED [ 37%]
+tests/skills/test_post_release_manifest.py::test_incomplete_manifest_is_refused_as_a_baseline PASSED [ 37%]
+tests/skills/test_post_release_manifest.py::test_complete_manifest_with_red_install_and_open_gaps_is_accepted PASSED [ 38%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[published-and-local] PASSED [ 39%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[origin-only] PASSED [ 40%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[local-moved] PASSED [ 41%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[local-only] PASSED [ 42%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[origin-unreachable] PASSED [ 43%]
+tests/skills/test_post_release_manifest.py::test_baseline_names_the_state_of_the_baseline_tag[nowhere] PASSED [ 44%]
+tests/skills/test_post_release_manifest.py::test_baseline_gives_both_commits_when_the_local_baseline_tag_differs PASSED [ 45%]
+tests/skills/test_post_release_manifest.py::test_lineage_of_the_baseline_tag_makes_an_origin_only_tag_local PASSED [ 46%]
+tests/skills/test_post_release_manifest.py::test_a_baseline_tag_that_exists_nowhere_cannot_be_fetched PASSED [ 47%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_no_manifest_prints_no_tag_check PASSED [ 48%]
+tests/skills/test_post_release_manifest.py::test_schema_one_manifest_with_no_status_is_accepted PASSED [ 49%]
+tests/skills/test_post_release_manifest.py::test_manifest_without_status_and_not_schema_one_is_not_a_baseline PASSED [ 50%]
+tests/skills/test_post_release_manifest.py::test_two_manifests_with_one_tag_pick_the_later_generated_at PASSED [ 50%]
+tests/skills/test_post_release_manifest.py::test_same_tag_and_same_time_falls_back_to_the_path_in_text_order PASSED [ 51%]
+tests/skills/test_post_release_manifest.py::test_generated_at_is_compared_as_a_point_in_time_not_as_text PASSED [ 52%]
+tests/skills/test_post_release_manifest.py::test_one_instant_written_in_two_zones_is_a_tie_and_path_order_decides PASSED [ 53%]
+tests/skills/test_post_release_manifest.py::test_a_time_that_cannot_be_read_loses_to_one_that_can PASSED [ 54%]
+tests/skills/test_post_release_manifest.py::test_prerelease_sorts_below_its_release_and_above_the_release_before PASSED [ 55%]
+tests/skills/test_post_release_manifest.py::test_a_release_is_not_a_baseline_for_its_own_prerelease PASSED [ 56%]
+tests/skills/test_post_release_manifest.py::test_tags_are_ordered_as_numbers_not_as_text PASSED [ 57%]
+tests/skills/test_post_release_manifest.py::test_manifest_only_in_a_custom_output_directory_is_found PASSED [ 58%]
+tests/skills/test_post_release_manifest.py::test_no_tag_and_broken_json_are_skipped_and_counted PASSED [ 59%]
+tests/skills/test_post_release_manifest.py::test_a_version_equal_to_a_manifest_tag_is_not_a_baseline_for_itself PASSED [ 60%]
+tests/skills/test_post_release_manifest.py::test_nothing_found_says_so_with_a_reason PASSED [ 61%]
+tests/skills/test_post_release_manifest.py::test_a_version_that_is_not_a_version_number_is_reported PASSED [ 62%]
+tests/skills/test_post_release_manifest.py::test_behind_counts_origin_commits_the_checkout_lacks PASSED [ 62%]
+tests/skills/test_post_release_manifest.py::test_baseline_writes_nothing PASSED [ 63%]
+tests/skills/test_post_release_manifest.py::test_behind_is_unknown_without_a_default_branch_or_a_tracking_ref PASSED [ 64%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args0] PASSED [ 65%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args1] PASSED [ 66%]
+tests/skills/test_post_release_manifest.py::test_baseline_with_a_wrong_argument_list_is_a_usage_error[args2] PASSED [ 67%]
+tests/skills/test_post_release_manifest.py::test_stub_writes_an_incomplete_pair_with_version_and_tag_filled_in PASSED [ 68%]
+tests/skills/test_post_release_manifest.py::test_a_stub_left_by_an_aborted_run_is_not_a_baseline PASSED [ 69%]
+tests/skills/test_post_release_manifest.py::test_finish_turns_the_stub_into_the_baseline_of_the_next_version PASSED [ 70%]
+tests/skills/test_post_release_manifest.py::test_a_rerun_of_a_finished_version_keeps_the_finished_manifest_until_finish PASSED [ 71%]
+tests/skills/test_post_release_manifest.py::test_stub_leaves_an_earlier_incomplete_stub_replaceable PASSED [ 72%]
+tests/skills/test_post_release_manifest.py::test_finish_writes_the_report_before_the_manifest_becomes_complete[inplace] PASSED [ 73%]
+tests/skills/test_post_release_manifest.py::test_finish_writes_the_report_before_the_manifest_becomes_complete[beside] PASSED [ 74%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for[{ broken] PASSED [ 75%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for[{"version": "v1.0.0", "tag": "v1.0.0", "status": "complete"}] PASSED [ 75%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_when_a_template_is_missing PASSED [ 76%]
+tests/skills/test_post_release_manifest.py::test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken PASSED [ 77%]
+tests/skills/test_post_release_manifest.py::test_finish_refuses_a_manifest_whose_tag_differs_from_the_version PASSED [ 78%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-manifest.json-existing] PASSED [ 79%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-manifest.json-dangling] PASSED [ 80%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-report.md-existing] PASSED [ 81%]
+tests/skills/test_post_release_manifest.py::test_a_planted_symlink_at_the_old_temp_name_is_never_written_through[post-release-report.md-dangling] PASSED [ 82%]
+tests/skills/test_post_release_manifest.py::test_stub_and_finish_refuse_an_output_folder_reached_through_a_symlink PASSED [ 83%]
+tests/skills/test_post_release_manifest.py::test_stub_refuses_a_manifest_or_report_that_is_itself_a_symlink PASSED [ 84%]
+tests/skills/test_post_release_manifest.py::test_an_output_folder_outside_the_repository_is_refused_through_a_linked_ancestor PASSED [ 85%]
+tests/skills/test_post_release_manifest.py::test_a_folder_with_spaces_round_trips_through_stub_finish_and_baseline PASSED [ 86%]
+tests/skills/test_post_release_manifest.py::test_a_free_text_value_still_shows_its_spaces_as_underscores PASSED [ 87%]
+tests/skills/test_post_release_manifest.py::test_finish_with_an_unknown_lineage_is_a_usage_error PASSED [ 87%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[tag-ok] PASSED [ 88%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[tag-bad-name] PASSED [ 89%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[lineage-passed] PASSED [ 90%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[lineage-missing] PASSED [ 91%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[anchor-bad-ref-regression-guard] PASSED [ 92%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[anchor-version-unknown-regression-guard] PASSED [ 93%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[baseline-none] PASSED [ 94%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[baseline-found] PASSED [ 95%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created] PASSED [ 96%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created-anchor] FAILED [ 97%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-refused] PASSED [ 98%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[finish-done] PASSED [ 99%]
+tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[finish-refused] PASSED [100%]
 
 =================================== FAILURES ===================================
 _____ test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists _____
@@ -35,10 +139,10 @@ tests/skills/post_release_fixtures.py:119: in run_resolve
 E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
 ____ test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor _____
 tests/skills/test_post_release_anchor.py:268: in test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor
-    _load(repos, "docs/testing/v2.0.0", MANIFEST + ".new")["anchor_commit"] == SHA_A
+    assert _load(repos, rel, MANIFEST + ".new")["anchor_commit"] == SHA_A
 E   KeyError: 'anchor_commit'
 _____ test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag _____
-tests/skills/test_post_release_anchor.py:276: in test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag
+tests/skills/test_post_release_anchor.py:275: in test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag
     _stub(repos, "v2.0.0", "out", "--anchor", SHA_A)
 tests/skills/test_post_release_anchor.py:211: in _stub
     sub, word, fields, code = run_resolve(repos.work, *args)
@@ -46,18 +150,33 @@ tests/skills/post_release_fixtures.py:119: in run_resolve
     assert len(lines) == 1, (
 E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
 _____ test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor ______
-tests/skills/test_post_release_anchor.py:337: in test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor
+tests/skills/test_post_release_anchor.py:336: in test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor
     assert word == "REFUSED" and fields["reason"] == "manifest-anchor-dropped"
 E   AssertionError: assert ('DONE' == 'REFUSED'
 E     
 E     - REFUSED
 E     + DONE)
+_____ test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor _____
+tests/skills/test_post_release_anchor.py:359: in test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor
+    assert word == "REFUSED" and fields["reason"] == "manifest-anchor-dropped"
+E   AssertionError: assert ('DONE' == 'REFUSED'
+E     
+E     - REFUSED
+E     + DONE)
+______ test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own _______
+tests/skills/test_post_release_anchor.py:371: in test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own
+    _stub(repos, "v2.0.0", rel, "--anchor", SHA_B)
+tests/skills/test_post_release_anchor.py:211: in _stub
+    sub, word, fields, code = run_resolve(repos.work, *args)
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
 _____________ test_finish_keeps_the_carried_anchor_of_a_repair_run _____________
-tests/skills/test_post_release_anchor.py:355: in test_finish_keeps_the_carried_anchor_of_a_repair_run
+tests/skills/test_post_release_anchor.py:388: in test_finish_keeps_the_carried_anchor_of_a_repair_run
     assert data["status"] == "complete" and data["anchor_commit"] == SHA_A
 E   KeyError: 'anchor_commit'
 ____ test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[abc123] _____
-tests/skills/test_post_release_anchor.py:361: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
+tests/skills/test_post_release_anchor.py:394: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
     _stub(repos, "v2.0.0", "out", "--anchor", bad)
 tests/skills/test_post_release_anchor.py:211: in _stub
     sub, word, fields, code = run_resolve(repos.work, *args)
@@ -65,7 +184,7 @@ tests/skills/post_release_fixtures.py:119: in run_resolve
     assert len(lines) == 1, (
 E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
 _ test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ] _
-tests/skills/test_post_release_anchor.py:361: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
+tests/skills/test_post_release_anchor.py:394: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
     _stub(repos, "v2.0.0", "out", "--anchor", bad)
 tests/skills/test_post_release_anchor.py:211: in _stub
     sub, word, fields, code = run_resolve(repos.work, *args)
@@ -73,7 +192,7 @@ tests/skills/post_release_fixtures.py:119: in run_resolve
     assert len(lines) == 1, (
 E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
 _ test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] _
-tests/skills/test_post_release_anchor.py:361: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
+tests/skills/test_post_release_anchor.py:394: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
     _stub(repos, "v2.0.0", "out", "--anchor", bad)
 tests/skills/test_post_release_anchor.py:211: in _stub
     sub, word, fields, code = run_resolve(repos.work, *args)
@@ -81,7 +200,7 @@ tests/skills/post_release_fixtures.py:119: in run_resolve
     assert len(lines) == 1, (
 E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
 _ test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] _
-tests/skills/test_post_release_anchor.py:361: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
+tests/skills/test_post_release_anchor.py:394: in test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex
     _stub(repos, "v2.0.0", "out", "--anchor", bad)
 tests/skills/test_post_release_anchor.py:211: in _stub
     sub, word, fields, code = run_resolve(repos.work, *args)
@@ -89,7 +208,7 @@ tests/skills/post_release_fixtures.py:119: in run_resolve
     assert len(lines) == 1, (
 E   AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
 _____ test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes _____
-tests/skills/test_post_release_anchor.py:372: in test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes
+tests/skills/test_post_release_anchor.py:404: in test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes
     _stub(repos, "v2.0.0", "out", "--anchor", SHA_A)
 tests/skills/test_post_release_anchor.py:211: in _stub
     sub, word, fields, code = run_resolve(repos.work, *args)
@@ -100,32 +219,44 @@ ______ test_manifest_template_holds_the_anchor_keys_and_stays_schema_two _______
 tests/skills/test_post_release_manifest.py:72: in test_manifest_template_holds_the_anchor_keys_and_stays_schema_two
     assert key in data, key
 E   AssertionError: anchor_kind
-E   assert 'anchor_kind' in {'schema_version': 2, 'status': 'incomplete', 'lineage': 'unverified', '_comment': "Machine-readable record of a relea...nifest of schema_version 1 has neither key and was written once at the end of its run, so it counts as complete.", ...}
+E   assert 'anchor_kind' in {'schema_version': 2, 'status': 'incomplete', 'lineage': 'unverified', '_comment': "Machine-readable record of a release's external-surface pass. The NEXT run diffs against this to stay incremental. Carry forward unchanged entries so this stays a complete picture of the surface, not just one release's delta. Fill every field from real evidence; leave arrays empty rather than inventing entries. status is incomplete while the run is still working (a stub left by an aborted run) and complete only after the run recorded every workstream, honest red results and open gaps included; only a complete manifest can be the next run's baseline. lineage is passed, failed or unverified: the result of the tag-on-mainline check. schema_version 2 added status and lineage; a manifest of schema_version 1 has neither key and was written once at the end of its run, so it counts as complete.", 'repo': '<repo-name>', 'version': '<version, e.g. v1.4.1>', 'tag': '<git tag>', 'previous_version': None, 'previous_tag': None, 'run_mode': 'ground-up', 'generated_at': '<ISO-8601 timestamp>', 'install_surface_class': '<vm-e2e | local-deploy | package | no-install-surface>', 'feature_inventory': [{'id': '<slug>', 'name': '<capability name>', 'audience': ['user'], 'source': '<file:line or command>', 'added_in': '<version>', 'status': 'current'}], 'coverage_checklist': [{'capability': '<slug>', 'user_doc': 'present-and-current', 'tech_doc': 'n/a', 'install': 'n/a'}], 'workstreams': {'A_user_docs': {'scanned': [], 'updated': [], 'created': [], 'gaps': []}, 'B_tech_docs': {'scanned': [], 'updated': [], 'created': [], 'gaps': []}, 'C_install_deploy': {'class': '<vm-e2e | local-deploy | package | no-install-surface>', 'scanned': [], 'updated': [], 'created': [], 'gaps': [], 'e2e': {'ran': False, 'result': 'not-applicable', 'target': '<vm coords (no secrets) | clean-container | fresh-venv | none>', 'transcript': '<path or null>', 'carried_forward_from': None}}}}
 ___ test_report_template_names_the_anchor_the_tag_need_and_the_install_owner ___
 tests/skills/test_post_release_manifest.py:82: in test_report_template_names_the_anchor_the_tag_need_and_the_install_owner
     assert "**Version / anchor:**" in text
-E   assert '**Version / anchor:**' in "Status: incomplete\n\n<!--\nTemplate: post-release-report.md\nFill every section from real evidence. Gaps and red res...n owner/name); respect the host repo's own staging conventions for generated/vendored dirs; commit only when asked.>\n"
+E   assert '**Version / anchor:**' in 'Status: incomplete\n\n<!--\nTemplate: post-release-report.md\nFill every section from real evidence. Gaps and red results are correct outcomes \u2014 report them, don\'t hide them (see refs/golden-rule-evidence.md).\nReplace <bracketed> placeholders. Delete these comment blocks in the final file.\nThe first line is the run status. The run writes this file as a stub when the RUN header is emitted, and `scripts/resolve.py finish` replaces the line with `Status: complete` at the end of Wave 5. The SC:POST-RELEASE:RESULT header stays the first HTML-comment block of the finished report.\n-->\n\n# Post-Release Report \u2014 `<version>`\n\n- **Version / tag:** `<version>` (`<tag>`)\n- **Baseline (last post-released tag):** `<prev_tag>` (or `none, ground-up run`)\n- **Run mode:** `<ground-up | additive>` \u2014 evidence: `<manifest path found, or "no prior manifest \u2192 ground-up">`\n- **Install-surface class:** `<vm-e2e | local-deploy | package | no-install-surface>`\n- **Date:** `<YYYY-MM-DD>`\n- **Branch:** `<feature-branch>`\n\n## Summary\n\n<2\u20134 sentences: what shipped in this version\'s surface work, the headline coverage number, and the honest bottom line (e.g. "all user docs current; 1 install issue found and reported").>\n\n## Coverage matrix (headline)\n\n| Capability | User doc (A) | Tech doc (B) | Install (C) |\n|---|---|---|---|\n| `<capability>` | \u2705/\u26a0\ufe0f/\u274c | \u2705/\u26a0\ufe0f/\u274c | \u2705/\u26a0\ufe0f/\u274c/n-a |\n\n<\u2705 present-and-current \xb7 \u26a0\ufe0f present-but-stale (updated this run) \xb7 \u274c missing (created / gap) \xb7 n-a not applicable>\n\n---\n\n## Workstream A \u2014 User documentation\n\n- **Scanned:** `<files/dirs>`\n- **Updated:** `<files + one-line reason each>`\n- **Gaps found:** `<capability \u2192 missing doc, with evidence>`\n- **Created:** `<new files>`\n- **Verification:** `<reflection/verification gate result / acceptance check>`\n\n## Workstream B \u2014 Technical documentation\n\n- **Scanned:** `<files/dirs>`\n- **Stale claims reconciled:** `<[CODE-CONTRADICTED] \u2192 fix>`\n- **Updated:** `<files>`\n- **Gaps found:** `<missing ADR/runbook/reference, with evidence>`\n- **Created:** `<new files>`\n- **Verification:** `<result>`\n\n## Workstream C \u2014 Install & deploy (e2e-validated)\n\n- **Surface class:** `<class>` \u2014 evidence: `<what was found>`\n- **E2E target:** `<VM coordinates (no secrets) / clean container / fresh venv / n-a>`\n- **Result:** `<GREEN | RED | carried-forward | n-a>`\n- **Transcript:** `<path to saved transcript (secrets scrubbed)>`\n- **Updated/created scripts:** `<files + re-validation note>`\n\n<!-- If RED: state exactly where it failed, the error, and the suspected cause. Do NOT mark C complete. -->\n<!-- If carried-forward (additive): "install surface unchanged since <prev_tag>; prior green carried forward, not re-run." -->\n\n### E2E transcript\n\n```text\n<paste the real transcript, or link the saved file. Secrets scrubbed.>\n```\n\n---\n\n## Honest gap list (all workstreams)\n\n| # | Workstream | Gap | Evidence | Proposed remedy |\n|---|---|---|---|---|\n| 1 | `<A-C>` | `<what\'s missing/broken>` | `<file:line / transcript>` | `<what to do>` |\n\n## Artifacts\n\n- Report: `<path>`\n- Manifest: `<path>`\n- E2E transcript(s): `<path(s)>`\n\n## Suggested next step\n\n<Paste-ready commit/PR command, or "review the gap list before committing." Follow the skill\'s guardrails for THIS repo: feature branch off the auto-detected default branch; PR to the repo\'s own origin (resolve from `git remote -v`, never assume an owner/name); respect the host repo\'s own staging conventions for generated/vendored dirs; commit only when asked.>\n'
 ___ test_every_output_line_has_the_one_documented_shape[stub-created-anchor] ___
-tests/skills/test_post_release_manifest.py:838: in test_every_output_line_has_the_one_documented_shape
+tests/skills/test_post_release_manifest.py:846: in test_every_output_line_has_the_one_documented_shape
     assert result.returncode == 0, result.stderr
 E   AssertionError: usage error: stub <version> --dir <output-dir> --templates <skill base>/templates
 E     
 E   assert 2 == 0
-E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python... returncode=2, stdout='', stderr='usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n').returncode
+E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python', '/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py', 'stub', 'v1.1.0', '--dir', 'o', '--templates', '/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/src/superclaude/skills/sc-post-release-protocol/templates', '--anchor', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', '--since', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'], returncode=2, stdout='', stderr='usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n').returncode
 =========================== short test summary info ============================
-FAILED tests/skills/test_post_release_anchor.py::test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists
-FAILED tests/skills/test_post_release_anchor.py::test_stub_without_an_anchor_is_the_tag_route
-FAILED tests/skills/test_post_release_anchor.py::test_stub_takes_a_starting_commit_without_an_anchor
-FAILED tests/skills/test_post_release_anchor.py::test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor
-FAILED tests/skills/test_post_release_anchor.py::test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag
-FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor
-FAILED tests/skills/test_post_release_anchor.py::test_finish_keeps_the_carried_anchor_of_a_repair_run
-FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[abc123]
-FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ]
-FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
-FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
-FAILED tests/skills/test_post_release_anchor.py::test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes
-FAILED tests/skills/test_post_release_manifest.py::test_manifest_template_holds_the_anchor_keys_and_stays_schema_two
-FAILED tests/skills/test_post_release_manifest.py::test_report_template_names_the_anchor_the_tag_need_and_the_install_owner
-FAILED tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created-anchor]
-======================== 15 failed, 91 passed in 13.57s ========================
+FAILED tests/skills/test_post_release_anchor.py::test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_stub_without_an_anchor_is_the_tag_route - KeyError: 'anchor_kind'
+FAILED tests/skills/test_post_release_anchor.py::test_stub_takes_a_starting_commit_without_an_anchor - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor - KeyError: 'anchor_commit'
+FAILED tests/skills/test_post_release_anchor.py::test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor - AssertionError: assert ('DONE' == 'REFUSED'
+  
+  - REFUSED
+  + DONE)
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor - AssertionError: assert ('DONE' == 'REFUSED'
+  
+  - REFUSED
+  + DONE)
+FAILED tests/skills/test_post_release_anchor.py::test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_keeps_the_carried_anchor_of_a_repair_run - KeyError: 'anchor_commit'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[abc123] - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZ] - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa] - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_anchor.py::test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes - AssertionError: expected one result line, got '' / 'usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n'
+FAILED tests/skills/test_post_release_manifest.py::test_manifest_template_holds_the_anchor_keys_and_stays_schema_two - AssertionError: anchor_kind
+assert 'anchor_kind' in {'schema_version': 2, 'status': 'incomplete', 'lineage': 'unverified', '_comment': "Machine-readable record of a release's external-surface pass. The NEXT run diffs against this to stay incremental. Carry forward unchanged entries so this stays a complete picture of the surface, not just one release's delta. Fill every field from real evidence; leave arrays empty rather than inventing entries. status is incomplete while the run is still working (a stub left by an aborted run) and complete only after the run recorded every workstream, honest red results and open gaps included; only a complete manifest can be the next run's baseline. lineage is passed, failed or unverified: the result of the tag-on-mainline check. schema_version 2 added status and lineage; a manifest of schema_version 1 has neither key and was written once at the end of its run, so it counts as complete.", 'repo': '<repo-name>', 'version': '<version, e.g. v1.4.1>', 'tag': '<git tag>', 'previous_version': None, 'previous_tag': None, 'run_mode': 'ground-up', 'generated_at': '<ISO-8601 timestamp>', 'install_surface_class': '<vm-e2e | local-deploy | package | no-install-surface>', 'feature_inventory': [{'id': '<slug>', 'name': '<capability name>', 'audience': ['user'], 'source': '<file:line or command>', 'added_in': '<version>', 'status': 'current'}], 'coverage_checklist': [{'capability': '<slug>', 'user_doc': 'present-and-current', 'tech_doc': 'n/a', 'install': 'n/a'}], 'workstreams': {'A_user_docs': {'scanned': [], 'updated': [], 'created': [], 'gaps': []}, 'B_tech_docs': {'scanned': [], 'updated': [], 'created': [], 'gaps': []}, 'C_install_deploy': {'class': '<vm-e2e | local-deploy | package | no-install-surface>', 'scanned': [], 'updated': [], 'created': [], 'gaps': [], 'e2e': {'ran': False, 'result': 'not-applicable', 'target': '<vm coords (no secrets) | clean-container | fresh-venv | none>', 'transcript': '<path or null>', 'carried_forward_from': None}}}}
+FAILED tests/skills/test_post_release_manifest.py::test_report_template_names_the_anchor_the_tag_need_and_the_install_owner - assert '**Version / anchor:**' in 'Status: incomplete\n\n<!--\nTemplate: post-release-report.md\nFill every section from real evidence. Gaps and red results are correct outcomes \u2014 report them, don\'t hide them (see refs/golden-rule-evidence.md).\nReplace <bracketed> placeholders. Delete these comment blocks in the final file.\nThe first line is the run status. The run writes this file as a stub when the RUN header is emitted, and `scripts/resolve.py finish` replaces the line with `Status: complete` at the end of Wave 5. The SC:POST-RELEASE:RESULT header stays the first HTML-comment block of the finished report.\n-->\n\n# Post-Release Report \u2014 `<version>`\n\n- **Version / tag:** `<version>` (`<tag>`)\n- **Baseline (last post-released tag):** `<prev_tag>` (or `none, ground-up run`)\n- **Run mode:** `<ground-up | additive>` \u2014 evidence: `<manifest path found, or "no prior manifest \u2192 ground-up">`\n- **Install-surface class:** `<vm-e2e | local-deploy | package | no-install-surface>`\n- **Date:** `<YYYY-MM-DD>`\n- **Branch:** `<feature-branch>`\n\n## Summary\n\n<2\u20134 sentences: what shipped in this version\'s surface work, the headline coverage number, and the honest bottom line (e.g. "all user docs current; 1 install issue found and reported").>\n\n## Coverage matrix (headline)\n\n| Capability | User doc (A) | Tech doc (B) | Install (C) |\n|---|---|---|---|\n| `<capability>` | \u2705/\u26a0\ufe0f/\u274c | \u2705/\u26a0\ufe0f/\u274c | \u2705/\u26a0\ufe0f/\u274c/n-a |\n\n<\u2705 present-and-current \xb7 \u26a0\ufe0f present-but-stale (updated this run) \xb7 \u274c missing (created / gap) \xb7 n-a not applicable>\n\n---\n\n## Workstream A \u2014 User documentation\n\n- **Scanned:** `<files/dirs>`\n- **Updated:** `<files + one-line reason each>`\n- **Gaps found:** `<capability \u2192 missing doc, with evidence>`\n- **Created:** `<new files>`\n- **Verification:** `<reflection/verification gate result / acceptance check>`\n\n## Workstream B \u2014 Technical documentation\n\n- **Scanned:** `<files/dirs>`\n- **Stale claims reconciled:** `<[CODE-CONTRADICTED] \u2192 fix>`\n- **Updated:** `<files>`\n- **Gaps found:** `<missing ADR/runbook/reference, with evidence>`\n- **Created:** `<new files>`\n- **Verification:** `<result>`\n\n## Workstream C \u2014 Install & deploy (e2e-validated)\n\n- **Surface class:** `<class>` \u2014 evidence: `<what was found>`\n- **E2E target:** `<VM coordinates (no secrets) / clean container / fresh venv / n-a>`\n- **Result:** `<GREEN | RED | carried-forward | n-a>`\n- **Transcript:** `<path to saved transcript (secrets scrubbed)>`\n- **Updated/created scripts:** `<files + re-validation note>`\n\n<!-- If RED: state exactly where it failed, the error, and the suspected cause. Do NOT mark C complete. -->\n<!-- If carried-forward (additive): "install surface unchanged since <prev_tag>; prior green carried forward, not re-run." -->\n\n### E2E transcript\n\n```text\n<paste the real transcript, or link the saved file. Secrets scrubbed.>\n```\n\n---\n\n## Honest gap list (all workstreams)\n\n| # | Workstream | Gap | Evidence | Proposed remedy |\n|---|---|---|---|---|\n| 1 | `<A-C>` | `<what\'s missing/broken>` | `<file:line / transcript>` | `<what to do>` |\n\n## Artifacts\n\n- Report: `<path>`\n- Manifest: `<path>`\n- E2E transcript(s): `<path(s)>`\n\n## Suggested next step\n\n<Paste-ready commit/PR command, or "review the gap list before committing." Follow the skill\'s guardrails for THIS repo: feature branch off the auto-detected default branch; PR to the repo\'s own origin (resolve from `git remote -v`, never assume an owner/name); respect the host repo\'s own staging conventions for generated/vendored dirs; commit only when asked.>\n'
+FAILED tests/skills/test_post_release_manifest.py::test_every_output_line_has_the_one_documented_shape[stub-created-anchor] - AssertionError: usage error: stub <version> --dir <output-dir> --templates <skill base>/templates
+  
+assert 2 == 0
+ +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python', '/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py', 'stub', 'v1.1.0', '--dir', 'o', '--templates', '/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/src/superclaude/skills/sc-post-release-protocol/templates', '--anchor', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', '--since', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'], returncode=2, stdout='', stderr='usage error: stub <version> --dir <output-dir> --templates <skill base>/templates\n').returncode
+======================== 17 failed, 91 passed in 16.37s ========================
diff --git a/tests/skills/test_post_release_anchor.py b/tests/skills/test_post_release_anchor.py
index 64804308b..20098090f 100644
--- a/tests/skills/test_post_release_anchor.py
+++ b/tests/skills/test_post_release_anchor.py
@@ -258,17 +258,16 @@ def test_stub_takes_a_starting_commit_without_an_anchor(tmp_path):
 
 def test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor(tmp_path):
     repos = make_repos(tmp_path)
+    rel = "docs/testing/v2.0.0"
     _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
-    (repos.work / "docs/testing/v2.0.0" / REPORT).write_text(
+    (repos.work / rel / REPORT).write_text(
         "Status: complete\n\nold\n", encoding="utf-8"
     )
-    word, fields = _stub(repos, "v2.0.0", "docs/testing/v2.0.0")
+    word, fields = _stub(repos, "v2.0.0", rel)
     assert word == "CREATED" and fields["mode"] == "beside"
-    assert (
-        _load(repos, "docs/testing/v2.0.0", MANIFEST + ".new")["anchor_commit"] == SHA_A
-    )
+    assert _load(repos, rel, MANIFEST + ".new")["anchor_commit"] == SHA_A
     # the finished pair beside it is untouched
-    assert _load(repos, "docs/testing/v2.0.0")["anchor_commit"] == SHA_A
+    assert _load(repos, rel)["anchor_commit"] == SHA_A
 
 
 def test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag(tmp_path):
@@ -362,8 +361,7 @@ def test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor(tmp_pat
 
 
 def test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own(tmp_path):
-    """Regression guard (holds on the earlier condition too): the carry rule is for the tag route,
-    an anchored rerun has a new prep commit of its own."""
+    """The carry rule is for the tag route: an anchored rerun stores its own new anchor."""
     repos = make_repos(tmp_path)
     rel = "docs/testing/v2.0.0"
     _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
@@ -397,9 +395,8 @@ def test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex(tmp_path, bad)
     word, fields = _finish(repos, "v2.0.0", "out")
     assert word == "REFUSED" and fields["reason"] == "manifest-anchor-invalid"
     assert _load(repos, "out")["status"] == "incomplete"
-    assert (repos.work / "out" / REPORT).read_text().splitlines()[
-        0
-    ] == "Status: incomplete"
+    first_line = (repos.work / "out" / REPORT).read_text().splitlines()[0]
+    assert first_line == "Status: incomplete"
 
 
 def test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes(tmp_path):
diff --git a/tests/skills/test_post_release_manifest.py b/tests/skills/test_post_release_manifest.py
index 22fc8880e..2b0d392df 100644
--- a/tests/skills/test_post_release_manifest.py
+++ b/tests/skills/test_post_release_manifest.py
@@ -579,6 +579,7 @@ def test_finish_writes_the_report_before_the_manifest_becomes_complete(
     ],
 )
 def test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for(tmp_path, existing):
+    """Regression guard: an earlier refusal kept unchanged."""
     repos = make_repos(tmp_path)
     _put_raw(repos, "out", existing)
     word, fields = _stub(repos, "v1.1.0", "out")
@@ -588,6 +589,7 @@ def test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for(tmp_path, existi
 
 
 def test_stub_refuses_when_a_template_is_missing(tmp_path):
+    """Regression guard: an earlier refusal kept unchanged."""
     repos = make_repos(tmp_path)
     word, fields = _stub(repos, "v1.1.0", "out", templates=repos.work / "no-templates")
     assert word == "REFUSED" and fields["reason"] == "template-missing"
@@ -597,6 +599,7 @@ def test_stub_refuses_when_a_template_is_missing(tmp_path):
 def test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken(
     tmp_path,
 ):
+    """Regression guard: the earlier finish refusals kept unchanged."""
     repos = make_repos(tmp_path)
     word, fields = _finish(repos, "v1.1.0", "none-here")
     assert word == "REFUSED" and fields["reason"] == "manifest-missing"
@@ -618,6 +621,7 @@ def test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken
 
 
 def test_finish_refuses_a_manifest_whose_tag_differs_from_the_version(tmp_path):
+    """Regression guard: an earlier refusal kept unchanged."""
     # PR 1389 review: `baseline` orders releases by the manifest tag, so a manifest finished for
     # one version under another tag would be taken as that other release.
     repos = make_repos(tmp_path)
@@ -666,6 +670,7 @@ def test_a_planted_symlink_at_the_old_temp_name_is_never_written_through(
 
 
 def test_stub_and_finish_refuse_an_output_folder_reached_through_a_symlink(tmp_path):
+    """Regression guard: an earlier refusal kept unchanged."""
     repos = make_repos(tmp_path)
     (repos.work / "real").mkdir()
     (repos.work / "link").symlink_to(repos.work / "real")
@@ -678,6 +683,7 @@ def test_stub_and_finish_refuse_an_output_folder_reached_through_a_symlink(tmp_p
 
 
 def test_stub_refuses_a_manifest_or_report_that_is_itself_a_symlink(tmp_path):
+    """Regression guard: an earlier refusal kept unchanged."""
     repos = make_repos(tmp_path)
     other = tmp_path / "other"
     other.mkdir()

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC2 at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:803 anchor=lacks the anchor_commit of the complete manifest beside it chk=y,n,n,y family=anchor-dropped-compares-presence-not-value fix=when the .new pair is not anchor_kind commit refuse manifest-anchor-dropped whenever its anchor_commit is not equal to the stored anchor_commit of the complete manifest beside it first=A1 origin=new: finish refuses only when the new anchor is empty, so a tag-route pair with a different anchor replaces the stored anchor
F2.1 sev=blocking trigger=B4 ac=T3.AC4 at=tests/skills/test_post_release_manifest.py:779 anchor=A case that already passes on today's code (for example a usage error argparse already gives) is a regression guard: it is labelled as one and is not recorded as failing first. chk=n,n,n,y family=unlabelled-regression-guard fix=label the anchor-bad-ref and anchor-version-unknown shape cases as regression guards covers=The new cases fail on the unchanged code and pass after the change. first=A1 origin=new: two new anchor shape cases already pass on the start code and carry no regression-guard label
F3.1 sev=blocking trigger=B2 ac=T3.AC4 at=tests/skills/test_post_release_anchor.py:365 anchor=.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log:23 chk=n,y,n,y family=mislabelled-regression-guard fix=remove the Regression guard label from test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own because it tests new behaviour, then run it on the start code and save the failing output under ./artifacts/ covers=The new cases fail on the unchanged code and pass after the change. first=A2 origin=late: the new anchored-rerun test is labelled a regression guard but fails on the start code (stub --anchor is a usage error there) and its failing run is in no red log

Saved-probe re-check hit locations (may be empty): 18:                       line also carries `anchor_commit=` and `anchor_check=` when that manifest
27:                       pair whose anchor is not 40 hex, is refused (manifest-anchor-dropped,
568:    stored = (_read_manifest(path) or {}).get("anchor_commit")
573:            "anchor_commit": stored,
737:    carried = (existing or {}).get("anchor_commit") if mode == "beside" else None
741:        anchor_kind="commit" if anchor else "tag", anchor_commit=stored, since=since
747:    report = report.replace("`<anchor_commit>`", f"`{stored or 'none (tag route)'}`")
798:    anchor = data.get("anchor_commit")
804:    if beside and data.get("anchor_kind") != "commit":
808:        stored = old.get("anchor_commit") if old and _is_complete(old) else None
810:            emit("finish", "REFUSED", reason="manifest-anchor-dropped")
tests/skills/test_post_release_manifest.py:582:    """Regression guard: an earlier refusal kept unchanged."""
tests/skills/test_post_release_manifest.py:592:    """Regression guard: an earlier refusal kept unchanged."""
tests/skills/test_post_release_manifest.py:602:    """Regression guard: the earlier finish refusals kept unchanged."""
tests/skills/test_post_release_manifest.py:624:    """Regression guard: an earlier refusal kept unchanged."""
tests/skills/test_post_release_manifest.py:673:    """Regression guard: an earlier refusal kept unchanged."""
tests/skills/test_post_release_manifest.py:686:    """Regression guard: an earlier refusal kept unchanged."""
tests/skills/test_post_release_manifest.py:785:    # Regression guards: the two `anchor` cases below already hold on the code before this task
tests/skills/test_post_release_manifest.py:791:        id="anchor-bad-ref-regression-guard",
tests/skills/test_post_release_manifest.py:797:        id="anchor-version-unknown-regression-guard",
tests/skills/test_post_release_anchor.py:6:subcommand: exit 2); a case that already holds is labelled a regression guard in its docstring.
tests/skills/test_post_release_anchor.py:130:    """Regression guard: an unknown subcommand already exits 2; this keeps `anchor` at 2 too."""
tests/skills/test_post_release_anchor.py:183:    """Regression guard for the tag fallback: the 6.4.0 and 6.4.1 manifests hold no anchor."""
tests/skills/test_post_release_anchor.py:194:    """Regression guard: holds on today's script too, and must keep holding with the new keys."""
tests/skills/test_post_release_anchor.py:296:    """Regression guard for the strict parser: the optional flags must not loosen it."""


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
