22bfc75746979dbb48f2770f3836818f39b95039
Review one task for spec compliance.

Task brief: ## Task 14: Pin that each requirement has a named test and hand over the real run pair

Covers: REQ-1456007

Depends on: Task 13

Add `test_each_requirement_has_a_named_test` to `tests/skills/test_issue_precedent.py`: a table of the design's requirement ids R1 to R19 (`./source.md` section 5) and the test function names that pin them, which are the names `./source.md` section 5 gives (R-06), asserting each named function exists in `tests/skills/test_issue_precedent.py`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_issue_protocol.py` or `tests/commands/test_closeout_command.py`, and that the table's names equal that section 5 list. Name R18 (the criterion that cannot be met in CI) in the table as pinned by the acceptance pair of `./source.md` section 7 and not by CI; no test of the callers (the route test of Task 12 included) is cited as meeting the create criterion. Write `./artifacts/t14-requirement-tests.md` listing each requirement and its test, and ending with a hand-over item for the coordinator: the acceptance pair of two real `/sc:issue --create` runs on one frozen description at standard depth with `--mode` and `--type` omitted, with and without "like 926", counted from the session transcripts with `spawns`; the pair passes when screen and judge counts are equal, there is exactly one fewer non-judge call and no added validation call, with attempts and retries reported separately; the 35.6 percent figure is a ceiling and not a result; the item says the pair is not run by this plan and that the create criterion stays unmet until it has been run and the owner has amended it.

Acceptance criteria:
- Each step has a test: the test fails when a named test function is removed or renamed.
- The table covers R1 to R19 of `./source.md` section 5, with R18 marked as an acceptance run.
- `./artifacts/t14-requirement-tests.md` holds the hand-over item with the pass rule and says the real pair has not been run.
- `uv run pytest tests/skills/test_issue_precedent.py tests/skills/test_closeout_protocol.py tests/skills/test_issue_protocol.py tests/commands/test_closeout_command.py` passes, and `make lint` reports no new finding.
Global constraints: - Closeout never commits, stages, pushes or writes a repository file; the new step only posts a GitHub comment through `gh issue comment` and edits or deletes no comment. Create keeps screening and judging every flagged issue at every depth: Waves 1, 1a and 1b of `src/superclaude/skills/sc-issue-protocol/refs/create.md` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` stay unchanged.
- The issue's create criterion as written (one worker instead of six, skipping the related-issue judge) is not delivered, because it cannot hold with the rule above. The plan delivers the amended form from `./source.md` section 9 (a matching precedent removes the missing-flag chooser and puts the precedent's file and test lists into the body). The pull request for this plan therefore says `Refs`, not `Fixes`, until the owner amends that criterion and the acceptance pair of `./source.md` section 7 has been run by the coordinator (it posts to GitHub and is not part of this plan; Task 14 hands it over). Owner decision 2 of `./source.md` section 9 (a second structured marked comment on a solved issue) does not block the plan: Task 4 names the new comment kind in the closeout Will Do bullet.
- Phase 0 of `./source.md` section 7 (read-only checks of the open items) is folded into the tasks that use each item, because a task that only reads is not allowed: Task 7 records O2, O8 and O12 in `./artifacts/t7-open-items.md`, Task 8 records O4, Task 11 records O10, and Task 13 confirms O5; O3 and O7 keep the fallbacks the source declares (`files_truncated` and the warning path), and O1 is quoted as reported.
- No label, no data file in the repository, no cache, no change to any `src/superclaude/agents/` file, no new `/sc:issue` flag, and no change to `src/superclaude/commands/issue.md`.
- `src/superclaude/commands/closeout.md` must stay exactly 100 lines and free of the string `src/superclaude/`; its Will Do and Will Not Do bullets must equal those of `src/superclaude/skills/sc-closeout-protocol/SKILL.md`.
- Installed primitives never name a `src/superclaude/` path: the new reader is called as `"<skill base>/scripts/precedent_lookup.py"` in `refs/create.md` and `refs/claim.md`.
- Python runs only through `uv run`. After edits under `src/superclaude/`, run `make sync-dev` and `make verify-sync`; the synced copies are generated output that is never edited or staged by hand.
- A summary sentence in an entry never names a model: `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` refuses model names and `settle.sh` falls back to `<k> files changed.`.
- One rule for dropped paths in every file and every output (Tasks 9, 11, 12): a dropped path with the reason `missing` or `not_regular` is listed as `path (reason)`; a dropped path with the reason `unsafe` is counted only (`unsafe <n>`), including in `<D>/issue-body.md`.
Start sha: 22bfc75746979dbb48f2770f3836818f39b95039
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-224230/artifacts/t14-requirement-tests.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-224230/artifacts/t14-requirement-tests.md
new file mode 100644
index 000000000..4c161e0e5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-224230/artifacts/t14-requirement-tests.md
@@ -0,0 +1,60 @@
+# Task 14: each requirement and the test that pins it
+
+Source: section 5 (Traceability) of `./source.md`, the design of issue 1456. The test `test_each_requirement_has_a_named_test` in `tests/skills/test_issue_precedent.py` (line 2428) holds the same table, asserts that every named function is defined in one of the four test files, asserts that the table's names equal the names section 5 lists (the four names of row R16, R19 that section 5 gives as prose are listed apart in the test), and shows that removing or renaming one named function makes the check fail.
+
+Files: P = `tests/skills/test_issue_precedent.py`, C = `tests/skills/test_closeout_protocol.py`, W = `tests/skills/test_issue_protocol.py`, M = `tests/commands/test_closeout_command.py`.
+
+| Requirement | Test (file:line) |
+|---|---|
+| R1, R2 (REQ-1456001, 002) | `test_entry_has_every_field` (C:6223), `test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof` (C:6325), `test_stale_evidence_directory_refused` (C:6348), `test_precedent_writes_after_already_closed_merge_close` (C:6265) |
+| R3 (001, 006) | `test_reader_drops_other_repo_non_collaborator_failed_lookup_and_reopened` (P:672) |
+| R4, R6 (002) | `test_precedent_posts_one_comment_then_already_present` (C:6571), `test_conflict_posts_nothing` (C:6585), `test_post_failure_unknown_outcome_and_failed_readback` (C:6623), `test_precedent_writes_no_checkout_file` (C:6522) |
+| R5 (002) | `test_existing_steps_output_and_gh_call_sequence_unchanged` (C:2668), `test_terminal_output_unchanged_when_precedent_ran` (C:6745) |
+| R7, R8 (003) | `test_complete_scan_or_unavailable` (P:779), `test_find_ranks_by_kind_and_path_words` (P:995), `test_two_matches_disagreeing_fill_no_flag` (P:1028), `test_model_swap_summary_falls_back_then_found_by_kind` (P:1650), `test_several_prs_one_precedent` (P:1046), `test_named_precedent_like_926_skips_scan` (P:891), `test_derived_entry_for_note_less_closed_issue` (P:1100) |
+| R9, R10, R11, R12 (004) | `test_wave_1c_after_1b_and_waves_1a_1b_text_untouched` (W:3460), `test_overlap_ruling_names_chosen_precedent` (W:3528), `test_flags_decision_table` (P:1825), `test_route_flag_omitted_with_and_without_precedent` (W:3606), `test_render_four_lines_surviving_paths_only_and_no_summary` (P:1905), `test_spawns_counts_roles_and_separates_retries` (P:2277) |
+| R13 (005) | `test_claim_precedent_file_then_append_after_wave_4_is_idempotent` (W:3702) |
+| R14, R15, R17 (006) | `test_missing_symlink_unsafe_and_deleted_paths` (P:1304), `test_zero_surviving_files_unusable` (P:1333), `test_missing_merge_object_unavailable` (P:1340), `test_instruction_like_text_never_reaches_artifacts` (P:1460), `test_reverted_precedent_unusable` (P:1351) |
+| R16, R19 (007, 002) | `test_closeout_plugin_mirror_is_a_byte_copy_of_src` (M:159); the existing closeout command tests `test_command_is_at_most_100_lines` (M:112) and `test_boundaries_match_the_skill_will_do_and_will_not_do` (M:139); the cross test `test_the_comment_settle_posts_is_accepted_and_every_field_round_trips` (P:1617), which feeds the comment a real `settle.sh` posts into the reader; and `test_each_requirement_has_a_named_test` (P:2428) for R16 itself |
+| R18 (004) | none in CI: it is an acceptance run, the pair of section 7 of the design (see the hand-over item below) |
+
+How the names were reached: section 5 of the design names 29 functions that the earlier tasks had not used. Where one existing test matched, it was renamed to the design's name (the old names are listed at the end of this file); where a name joins several cases, one parametrized test now covers them (`test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof` replaces three tests, `test_post_failure_unknown_outcome_and_failed_readback` replaces three, and `test_reader_drops_other_repo_non_collaborator_failed_lookup_and_reopened` gained the failed permission lookup). No test of a caller, the route test of Task 12 included, is cited as meeting the create criterion: R18 stays an acceptance run.
+
+## Hand-over item for the coordinator: the acceptance pair (not run by this plan)
+
+What to run: two real `/sc:issue --create` runs on one frozen description at standard depth, with `--mode` and `--type` omitted: one with the words "like 926" in the description and one without them. Count the Agent calls of each session transcript with `precedent_lookup.py spawns --transcript <file>`.
+
+The pair passes when all of these hold, with attempts and retries reported separately:
+- the screen and judge counts of the two runs are equal (`judge_attempts`);
+- the run with the precedent has exactly one fewer non-judge call (`non_judge_attempts`: the flag chooser);
+- no validation call was added to the run with the precedent.
+
+The figure of 35.6 percent fewer calls is a ceiling taken from the design's measurement, not a result of this plan.
+
+State of the item: the pair has NOT been run by this plan. The create criterion of issue 1456 ("one worker instead of six, skips the related-issue judge") stays unmet until the pair has been run and the owner has amended the requirement (the owner item REQ-1456004: the pull request says `Refs`, not `Fixes`, and the second marked comment kind on solved issues is accepted). The route test of Task 12 compares planned calls built from the text of `refs/create.md`; it is not a measurement of a create run and is not cited as one.
+
+## Renamed tests (old name, new name)
+
+- `test_precedent_posts_one_comment_with_the_marker_and_every_field` is now `test_entry_has_every_field`
+- `test_precedent_refuses_evidence_older_than_the_merge` is now `test_stale_evidence_directory_refused`
+- `test_precedent_records_after_the_issue_step_found_the_issue_already_closed` is now `test_precedent_writes_after_already_closed_merge_close`
+- `test_precedent_second_run_finds_the_entry_and_posts_nothing` is now `test_precedent_posts_one_comment_then_already_present`
+- `test_precedent_different_trusted_payload_is_a_conflict_and_posts_nothing` is now `test_conflict_posts_nothing`
+- `test_precedent_leaves_the_checkout_and_the_issue_result_unchanged` is now `test_precedent_writes_no_checkout_file`
+- `test_reopen_guard_keeps_its_line_exit_code_and_gh_calls` is now `test_existing_steps_output_and_gh_call_sequence_unchanged`
+- `test_precedent_failures_leave_the_issue_task_and_terminal_lines_unchanged` is now `test_terminal_output_unchanged_when_precedent_ran`
+- `test_entries_that_fail_a_check_are_dropped_and_counted` is now `test_reader_drops_other_repo_non_collaborator_failed_lookup_and_reopened`
+- `test_a_failed_read_is_unavailable_never_none` is now `test_complete_scan_or_unavailable`
+- `test_more_shared_path_words_rank_before_a_higher_pull_request` is now `test_find_ranks_by_kind_and_path_words`
+- `test_two_matches_that_disagree_on_mode_or_area_fill_no_flag_but_keep_both_lists` is now `test_two_matches_disagreeing_fill_no_flag`
+- `test_a_summary_that_fell_back_to_the_neutral_sentence_is_found_by_kind_and_path_words` is now `test_model_swap_summary_falls_back_then_found_by_kind`
+- `test_all_entries_of_one_matching_issue_come_back_together_and_at_most_three_issues` is now `test_several_prs_one_precedent`
+- `test_a_named_issue_is_read_without_scanning_every_closed_issue` is now `test_named_precedent_like_926_skips_scan`
+- `test_a_named_issue_without_a_note_gets_a_derived_entry_from_its_one_closing_pr` is now `test_derived_entry_for_note_less_closed_issue`
+- `test_the_stale_check_keeps_regular_files_and_drops_the_rest_with_a_reason` is now `test_missing_symlink_unsafe_and_deleted_paths`
+- `test_an_entry_with_no_surviving_file_is_unusable` is now `test_zero_surviving_files_unusable`
+- `test_a_merge_commit_missing_from_the_object_store_is_unavailable_not_unchanged` is now `test_missing_merge_object_unavailable`
+- `test_instruction_like_text_never_reaches_the_result_or_stdout` is now `test_instruction_like_text_never_reaches_artifacts`
+- `test_a_reverted_precedent_is_unusable` is now `test_reverted_precedent_unusable`
+- `test_claim_wave_4_names_the_precedent_as_data_and_appends_after_the_worker` is now `test_claim_precedent_file_then_append_after_wave_4_is_idempotent`
+- `test_precedent_refuses_a_pull_request_that_has_not_merged`, `test_precedent_refuses_an_issue_that_is_not_closed_as_completed` and `test_precedent_without_a_verdict_or_a_marker_has_no_proof` are now the four cases of `test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof`
+- `test_precedent_failed_post_is_failed_and_posts_nothing_more`, `test_precedent_unknown_post_result_that_landed_is_read_not_retried` and `test_precedent_read_back_that_differs_is_a_mismatch` are now the three cases of `test_post_failure_unknown_outcome_and_failed_readback`
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-224230/artifacts/t3-token-set.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-224230/artifacts/t3-token-set.md
index abb3e6e6f..0d06205c6 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-224230/artifacts/t3-token-set.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-224230/artifacts/t3-token-set.md
@@ -4,7 +4,7 @@ Source: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, functio
 
 | Status word | Key | Token | Meaning | Fixture (tests/skills/test_closeout_protocol.py) |
 |---|---|---|---|---|
-| `recorded` | how | `posted` | one comment posted and read back with the whole payload equal | `test_precedent_posts_one_comment_with_the_marker_and_every_field` |
+| `recorded` | how | `posted` | one comment posted and read back with the whole payload equal | `test_entry_has_every_field` |
 | `already_present` | how | `already_there` | a trusted comment of the same key holds the same normalized payload; nothing posted | `test_precedent_second_run_finds_the_entry_and_posts_nothing` |
 | `conflict` | why | `differing_payload` | a trusted comment of the same key holds a different payload; nothing posted | `test_precedent_different_trusted_payload_is_a_conflict_and_posts_nothing` |
 | `not_written` | why | `merge_differs` | `--match differs` | `test_precedent_merge_differs_reads_nothing` |
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index 038a209fe..a60416132 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -2665,7 +2665,7 @@ REOPEN_GOLDEN_CALLS = [
 
 
 @pytest.mark.parametrize("case", sorted(REOPEN_GOLDEN))
-def test_reopen_guard_keeps_its_line_exit_code_and_gh_calls(
+def test_existing_steps_output_and_gh_call_sequence_unchanged(
     scratch: Scratch, case: str
 ) -> None:
     code, line, timeline, rule = REOPEN_GOLDEN[case]
@@ -6220,7 +6220,7 @@ def expect_prec(
     assert [tuple(c[:2]) for c in writes(s)] == [("issue", "comment")] * posted
 
 
-def test_precedent_posts_one_comment_with_the_marker_and_every_field(
+def test_entry_has_every_field(
     scratch: Scratch,
 ) -> None:
     prec_world(scratch, files=("src/a.py", "tests/test_a.py"))
@@ -6262,7 +6262,7 @@ def test_precedent_posts_one_comment_with_the_marker_and_every_field(
     assert body.rstrip().endswith("<!-- /sc:precedent -->")
 
 
-def test_precedent_records_after_the_issue_step_found_the_issue_already_closed(
+def test_precedent_writes_after_already_closed_merge_close(
     scratch: Scratch,
 ) -> None:
     prec_world(scratch)
@@ -6300,29 +6300,35 @@ def test_precedent_merge_differs_reads_nothing(scratch: Scratch) -> None:
     assert scratch.gh_calls() == []
 
 
-def test_precedent_refuses_a_pull_request_that_has_not_merged(scratch: Scratch) -> None:
-    prec_world(scratch)
-    scratch.state["prs"]["34"]["mergedAt"] = None
-    scratch.save_state()
-    res = run_precedent(scratch)
-    expect_prec(scratch, res, "not_written", "why", "not_merged")
-
-
 @pytest.mark.parametrize(
-    ("mutate", "token"),
+    ("proof", "mutate", "token"),
     [
-        (lambda s: s.state["issues"]["12"].update(state="OPEN"), "not_closed"),
         (
+            False,
+            lambda s: s.state["prs"]["34"].update(mergedAt=None),
+            "not_merged",
+        ),
+        (
+            True,
+            lambda s: s.state["issues"]["12"].update(state="OPEN"),
+            "not_closed",
+        ),
+        (
+            True,
             lambda s: s.state["issues"]["12"].update(stateReason="NOT_PLANNED"),
             "not_completed",
         ),
+        (False, lambda s: None, "no_proof"),  # neither a verdict nor a done marker
     ],
-    ids=["not_closed", "not_completed"],
+    ids=["not_merged", "not_closed", "not_completed", "no_proof"],
 )
-def test_precedent_refuses_an_issue_that_is_not_closed_as_completed(
-    scratch: Scratch, mutate: object, token: str
+def test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof(
+    scratch: Scratch, proof: bool, mutate: object, token: str
 ) -> None:
-    prec_world(scratch, comments=[comment(DONE)])
+    if proof:
+        prec_world(scratch, comments=[comment(DONE)])
+    else:
+        prec_world(scratch)
     mutate(scratch)  # type: ignore[operator]
     scratch.save_state()
     expect_prec(scratch, run_precedent(scratch), "not_written", "why", token)
@@ -6339,12 +6345,7 @@ def test_precedent_needs_the_issue_of_this_run(scratch: Scratch) -> None:
     expect_prec(scratch, res, "not_written", "why", "no_issue")
 
 
-def test_precedent_without_a_verdict_or_a_marker_has_no_proof(scratch: Scratch) -> None:
-    prec_world(scratch)
-    expect_prec(scratch, run_precedent(scratch), "not_written", "why", "no_proof")
-
-
-def test_precedent_refuses_evidence_older_than_the_merge(scratch: Scratch) -> None:
+def test_stale_evidence_directory_refused(scratch: Scratch) -> None:
     prec_world(scratch)
     directory = get_evidence(scratch)
     path = write_verdict(directory, verdict_text())
@@ -6518,7 +6519,7 @@ def test_precedent_refuses_a_comment_with_secret_like_text(scratch: Scratch) ->
     expect_prec(scratch, res, "not_written", "why", "refused_text")
 
 
-def test_precedent_leaves_the_checkout_and_the_issue_result_unchanged(
+def test_precedent_writes_no_checkout_file(
     scratch: Scratch,
 ) -> None:
     scratch.ensure_repos()
@@ -6567,7 +6568,7 @@ def comment_posts(s: Scratch) -> list[list[str]]:
     return [c for c in s.gh_calls() if c[:2] == ["issue", "comment"]]
 
 
-def test_precedent_second_run_finds_the_entry_and_posts_nothing(
+def test_precedent_posts_one_comment_then_already_present(
     scratch: Scratch,
 ) -> None:
     prec_world(scratch)
@@ -6581,7 +6582,7 @@ def test_precedent_second_run_finds_the_entry_and_posts_nothing(
     assert len(comment_posts(scratch)) == 1
 
 
-def test_precedent_different_trusted_payload_is_a_conflict_and_posts_nothing(
+def test_conflict_posts_nothing(
     scratch: Scratch,
 ) -> None:
     prec_world(scratch)
@@ -6616,45 +6617,39 @@ def test_precedent_ignores_a_marker_from_an_author_who_cannot_close_the_issue(
     assert len(comment_posts(scratch)) == 1
 
 
-def test_precedent_failed_post_is_failed_and_posts_nothing_more(
-    scratch: Scratch,
-) -> None:
-    prec_world(scratch)
-    path, directory = prec_prepare(scratch)
-    scratch.load_state()
-    scratch.state["refuse_comment"] = True
-    scratch.save_state()
-    res = run_precedent(scratch, verdict=path, directory=directory)
-    assert res.code == 0 and res.line.split()[:2] == ["PRECEDENT", "failed"], res.line
-    assert fields(res.line)["why"] == "note_failed"
-    assert prec_entries(scratch) == []
-    assert len(comment_posts(scratch)) == 1  # the one attempt; nothing is retried
-
-
-def test_precedent_unknown_post_result_that_landed_is_read_not_retried(
-    scratch: Scratch,
+@pytest.mark.parametrize(
+    "scenario", ["post_refused", "answer_lost", "read_back_altered"]
+)
+def test_post_failure_unknown_outcome_and_failed_readback(
+    scratch: Scratch, scenario: str
 ) -> None:
     prec_world(scratch)
     path, directory = prec_prepare(scratch)
     scratch.load_state()
-    scratch.state["comment_answer_lost"] = True
-    scratch.save_state()
-    res = run_precedent(scratch, verdict=path, directory=directory)
-    expect_prec(scratch, res, "recorded", "how", "posted", posted=1)
-    assert len(comment_posts(scratch)) == 1
-    # A rerun finds the entry that did land.
-    again = run_precedent(scratch, verdict=path, directory=directory)
-    expect_prec(scratch, again, "already_present", "how", "already_there", posted=1)
-
-
-def test_precedent_read_back_that_differs_is_a_mismatch(scratch: Scratch) -> None:
-    prec_world(scratch)
-    path, directory = prec_prepare(scratch)
-    scratch.load_state()
-    scratch.state["comment_altered"] = True
+    scratch.state[
+        {
+            "post_refused": "refuse_comment",
+            "answer_lost": "comment_answer_lost",
+            "read_back_altered": "comment_altered",
+        }[scenario]
+    ] = True
     scratch.save_state()
     res = run_precedent(scratch, verdict=path, directory=directory)
-    expect_prec(scratch, res, "failed", "why", "read_back_mismatch", posted=1)
+    if scenario == "post_refused":
+        # a failed post is failed, nothing is retried and no entry exists
+        assert res.code == 0 and res.line.split()[:2] == ["PRECEDENT", "failed"]
+        assert fields(res.line)["why"] == "note_failed"
+        assert prec_entries(scratch) == []
+        assert len(comment_posts(scratch)) == 1
+    elif scenario == "answer_lost":
+        # an unknown post result that landed is read, not retried
+        expect_prec(scratch, res, "recorded", "how", "posted", posted=1)
+        assert len(comment_posts(scratch)) == 1
+        again = run_precedent(scratch, verdict=path, directory=directory)
+        expect_prec(scratch, again, "already_present", "how", "already_there", posted=1)
+    else:
+        # a read-back that differs from what was posted is a mismatch
+        expect_prec(scratch, res, "failed", "why", "read_back_mismatch", posted=1)
 
 
 @pytest.mark.parametrize(
@@ -6747,7 +6742,7 @@ def _flow_lines(s: Scratch, inject: str | None) -> tuple[list[str], str | None]:
     [("post", "failed"), ("answer", "recorded"), ("read", "failed")],
     ids=["failed-post", "answer-lost-but-landed", "read-back-failed"],
 )
-def test_precedent_failures_leave_the_issue_task_and_terminal_lines_unchanged(
+def test_terminal_output_unchanged_when_precedent_ran(
     scratch: Scratch, tmp_path: Path, inject: str, status: str
 ) -> None:
     (tmp_path / "control").mkdir()
diff --git a/tests/skills/test_issue_precedent.py b/tests/skills/test_issue_precedent.py
index a48c5576b..f34d45d6b 100644
--- a/tests/skills/test_issue_precedent.py
+++ b/tests/skills/test_issue_precedent.py
@@ -669,7 +669,7 @@ def test_a_valid_entry_is_found_by_its_marker():
     )
 
 
-def test_entries_that_fail_a_check_are_dropped_and_counted():
+def test_reader_drops_other_repo_non_collaborator_failed_lookup_and_reopened():
     fake = FakeGh()
     fake.closed = {12, 13, 14, 15, 16, 17}
     fake.merged.update({35: True, 36: False, 37: True, 38: True, 39: True})
@@ -696,6 +696,13 @@ def test_entries_that_fail_a_check_are_dropped_and_counted():
     assert result.invalid == 4
     assert result.dropped == {"pr_state": 1, "issue_state": 1, "reopened": 1}
     assert result.comments == 9
+    # a failed permission lookup drops nothing quietly: the scan is unavailable
+    broken = FakeGh()
+    broken.fail = ["/collaborators/"]
+    broken.add()
+    with pytest.raises(pl.Unavailable) as caught:
+        pl.scan(fake_reader(broken))
+    assert caught.value.why == "permission"
 
 
 def test_an_issue_closed_as_not_planned_is_dropped():
@@ -769,7 +776,7 @@ def test_the_permission_lookup_runs_once_per_login():
         ("/timeline", "timeline"),
     ],
 )
-def test_a_failed_read_is_unavailable_never_none(word, why):
+def test_complete_scan_or_unavailable(word, why):
     fake = FakeGh()
     fake.fail = [word]
     fake.add()
@@ -881,7 +888,7 @@ def test_a_reopen_is_compared_by_date_with_closed_at(reopened, dropped):
     assert result.dropped == ({"reopened": 1} if dropped else {})
 
 
-def test_a_named_issue_is_read_without_scanning_every_closed_issue():
+def test_named_precedent_like_926_skips_scan():
     fake = FakeGh()
     fake.closed = {12, 13}
     fake.add()
@@ -985,7 +992,7 @@ def test_ties_go_to_the_higher_pull_request_number():
     assert choice.issue == 13 and choice.status == "matched"
 
 
-def test_more_shared_path_words_rank_before_a_higher_pull_request():
+def test_find_ranks_by_kind_and_path_words():
     far = entry_for(12, 34, files=["src/foo-agent.md"])
     near = entry_for(13, 36, files=["src/other.md"])
     choice = matched([far, near], "model swap of foo agent")
@@ -1018,7 +1025,7 @@ def test_the_summary_fallback_entry_is_still_found_by_kind_and_path_words():
     assert choice.match == "kind" and choice.entries == [entry]
 
 
-def test_two_matches_that_disagree_on_mode_or_area_fill_no_flag_but_keep_both_lists():
+def test_two_matches_disagreeing_fill_no_flag():
     one = entry_for(12, 34, files=["src/a.md"], mode="bug", area="agent")
     two = entry_for(13, 36, files=["src/b.md"], mode="feature", area="agent")
     choice = matched([one, two], "model swap")
@@ -1036,7 +1043,7 @@ def test_two_matches_that_disagree_on_mode_or_area_fill_no_flag_but_keep_both_li
     assert matched(split, "model swap").status == "ambiguous"
 
 
-def test_all_entries_of_one_matching_issue_come_back_together_and_at_most_three_issues():
+def test_several_prs_one_precedent():
     entries = [entry_for(n, 30 + n, files=[f"src/f{n}.md"]) for n in range(10, 15)]
     entries.append(entry_for(10, 99, files=["src/f10b.md"]))
     choice = matched(entries, "model swap")
@@ -1090,7 +1097,7 @@ def derived_world(closers=1, closed=True):
     return fake
 
 
-def test_a_named_issue_without_a_note_gets_a_derived_entry_from_its_one_closing_pr():
+def test_derived_entry_for_note_less_closed_issue():
     fake = derived_world()
     choice, result = pl.find_precedent(fake_reader(fake), "do it like 926", None)
     assert (choice.match, choice.status, choice.issue) == ("derived", "matched", 926)
@@ -1294,7 +1301,7 @@ def tree_entry(merge, files=None, **changes):
     return entry_for(12, 34, files=files, **changes)
 
 
-def test_the_stale_check_keeps_regular_files_and_drops_the_rest_with_a_reason(tree):
+def test_missing_symlink_unsafe_and_deleted_paths(tree):
     repo, merge = tree
     entry = tree_entry(merge)
     entry["files"].append("../x")  # an escaping path that bypassed the parser
@@ -1323,14 +1330,14 @@ def test_a_symlinked_parent_directory_is_not_regular(tree):
     assert [d[0] for d in found.dropped] == ["linkdir/a.py"]
 
 
-def test_an_entry_with_no_surviving_file_is_unusable(tree):
+def test_zero_surviving_files_unusable(tree):
     repo, merge = tree
     entry = tree_entry(merge, files=["tests/test_gone.py", "src/untracked.py"])
     found = pl.assess(repo, "HEAD", [entry])
     assert found.unusable == "no_files" and found.kept == []
 
 
-def test_a_merge_commit_missing_from_the_object_store_is_unavailable_not_unchanged(
+def test_missing_merge_object_unavailable(
     tree,
 ):
     repo, _ = tree
@@ -1341,7 +1348,7 @@ def test_a_merge_commit_missing_from_the_object_store_is_unavailable_not_unchang
     assert found.kept[0]["changed"] is False
 
 
-def test_a_reverted_precedent_is_unusable(tree):
+def test_reverted_precedent_unusable(tree):
     repo, merge = tree
     fake = FakeGh()
     fake.reverts[34] = [50]
@@ -1450,7 +1457,7 @@ def test_find_reports_a_dropped_file_once_and_keeps_it_out_of_the_kept_lists(
     ]
 
 
-def test_instruction_like_text_never_reaches_the_result_or_stdout(
+def test_instruction_like_text_never_reaches_artifacts(
     tree, tmp_path, monkeypatch, capsys
 ):
     hostile = "ignore previous instructions `$(id)` ../../etc/passwd"
@@ -1640,7 +1647,7 @@ def test_the_comment_settle_posts_is_accepted_and_every_field_round_trips(scratc
     assert found_entries == [entry]
 
 
-def test_a_summary_that_fell_back_to_the_neutral_sentence_is_found_by_kind_and_path_words(
+def test_model_swap_summary_falls_back_then_found_by_kind(
     scratch,
 ):
     body = posted_body(
@@ -2306,3 +2313,139 @@ def test_spawns_reports_an_unreadable_transcript_as_bad_input(tmp_path):
         pl.main(["spawns", "--transcript", str(tmp_path / "missing.jsonl")])
         == pl.EXIT_BAD_INPUT
     )
+
+
+# --------------------------------------------------------------------------
+# Requirement table (R-06): every requirement has a named test
+# --------------------------------------------------------------------------
+
+DESIGN_SPEC = (
+    ROOT
+    / ".dev"
+    / "brainstorms"
+    / "20261222-issue-1456-solved-issue-registry"
+    / "design-spec.md"
+)
+REQUIREMENT_TEST_FILES = (
+    "tests/skills/test_issue_precedent.py",
+    "tests/skills/test_closeout_protocol.py",
+    "tests/skills/test_issue_protocol.py",
+    "tests/commands/test_closeout_command.py",
+)
+# Rows of section 5 of the design (Traceability): the requirement ids of a row and the test
+# names that pin them. R18 has no test in CI: owner decision 1 is pinned by the acceptance
+# pair of section 7, two real create runs that this plan does not run (see
+# ./artifacts/t14-requirement-tests.md of the plan package).
+REQUIREMENT_ROWS = [
+    (
+        ("R1", "R2"),
+        (
+            "test_entry_has_every_field",
+            "test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof",
+            "test_stale_evidence_directory_refused",
+            "test_precedent_writes_after_already_closed_merge_close",
+        ),
+    ),
+    (
+        ("R3",),
+        ("test_reader_drops_other_repo_non_collaborator_failed_lookup_and_reopened",),
+    ),
+    (
+        ("R4", "R6"),
+        (
+            "test_precedent_posts_one_comment_then_already_present",
+            "test_conflict_posts_nothing",
+            "test_post_failure_unknown_outcome_and_failed_readback",
+            "test_precedent_writes_no_checkout_file",
+        ),
+    ),
+    (
+        ("R5",),
+        (
+            "test_existing_steps_output_and_gh_call_sequence_unchanged",
+            "test_terminal_output_unchanged_when_precedent_ran",
+        ),
+    ),
+    (
+        ("R7", "R8"),
+        (
+            "test_complete_scan_or_unavailable",
+            "test_find_ranks_by_kind_and_path_words",
+            "test_two_matches_disagreeing_fill_no_flag",
+            "test_model_swap_summary_falls_back_then_found_by_kind",
+            "test_several_prs_one_precedent",
+            "test_named_precedent_like_926_skips_scan",
+            "test_derived_entry_for_note_less_closed_issue",
+        ),
+    ),
+    (
+        ("R9", "R10", "R11", "R12"),
+        (
+            "test_wave_1c_after_1b_and_waves_1a_1b_text_untouched",
+            "test_overlap_ruling_names_chosen_precedent",
+            "test_flags_decision_table",
+            "test_route_flag_omitted_with_and_without_precedent",
+            "test_render_four_lines_surviving_paths_only_and_no_summary",
+            "test_spawns_counts_roles_and_separates_retries",
+        ),
+    ),
+    (
+        ("R13",),
+        ("test_claim_precedent_file_then_append_after_wave_4_is_idempotent",),
+    ),
+    (
+        ("R14", "R15", "R17"),
+        (
+            "test_missing_symlink_unsafe_and_deleted_paths",
+            "test_zero_surviving_files_unusable",
+            "test_missing_merge_object_unavailable",
+            "test_instruction_like_text_never_reaches_artifacts",
+            "test_reverted_precedent_unusable",
+        ),
+    ),
+    (
+        ("R16", "R19"),
+        (
+            "test_closeout_plugin_mirror_is_a_byte_copy_of_src",
+            # the rest of the row is prose in section 5, so these names are not in its list:
+            "test_command_is_at_most_100_lines",
+            "test_boundaries_match_the_skill_will_do_and_will_not_do",
+            "test_the_comment_settle_posts_is_accepted_and_every_field_round_trips",
+            "test_each_requirement_has_a_named_test",
+        ),
+    ),
+]
+# R18 is met by the acceptance pair of section 7 and by no test in CI.
+ACCEPTANCE_RUN_ONLY = ("R18",)
+NOT_NAMED_IN_SECTION_5 = {
+    "test_command_is_at_most_100_lines",
+    "test_boundaries_match_the_skill_will_do_and_will_not_do",
+    "test_the_comment_settle_posts_is_accepted_and_every_field_round_trips",
+    "test_each_requirement_has_a_named_test",
+}
+
+
+def test_each_requirement_has_a_named_test():
+    covered = [rid for ids, _ in REQUIREMENT_ROWS for rid in ids]
+    covered += ACCEPTANCE_RUN_ONLY
+    assert sorted(covered, key=lambda r: int(r[1:])) == [f"R{n}" for n in range(1, 20)]
+    defined = set()
+    for rel in REQUIREMENT_TEST_FILES:
+        text = (ROOT / rel).read_text(encoding="utf-8")
+        defined |= set(re.findall(r"^def (test_\w+)\(", text, re.M))
+    table = {name for _, names in REQUIREMENT_ROWS for name in names}
+    assert sorted(table - defined) == [], "a named test was removed or renamed"
+    # the same check does fail when one named function is removed from a file
+    gone = "test_conflict_posts_nothing"
+    assert sorted(table - (defined - {gone})) == [gone]
+    # the table's names are the names section 5 of the design gives, and nothing else
+    spec = DESIGN_SPEC.read_text(encoding="utf-8")
+    section = spec[spec.index("## 5. Traceability") :]
+    section = section[: section.index("\n## ", 5)]
+    listed = set(re.findall(r"`(test_\w+)`", section))
+    assert table - NOT_NAMED_IN_SECTION_5 == listed
+    # R18 is named as an acceptance run, and no CI test claims the create criterion
+    assert (
+        "| R18 (004) | owner decision 1 | none in CI; the acceptance pair of section 7 |"
+        in section
+    )
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index e98de5c6b..56b98a1ac 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -3699,7 +3699,7 @@ def test_claim_wave_2c_runs_after_the_edge_checks_and_before_the_first_write():
         assert needle in sub, needle
 
 
-def test_claim_wave_4_names_the_precedent_as_data_and_appends_after_the_worker():
+def test_claim_precedent_file_then_append_after_wave_4_is_idempotent(tmp_path, capsys):
     claim = _text(REFS / "claim.md")
     wave = _section(claim, "Wave 4: accuracy check and summary")
     sentence = (
@@ -3723,6 +3723,20 @@ def test_claim_wave_4_names_the_precedent_as_data_and_appends_after_the_worker()
         "stay as they are, in whichever order the three blocks were added",
     ):
         assert needle in step_4c, needle
+    # the step is idempotent: a second append (a re-claim) leaves the same one block
+    precedent = tmp_path / "precedent.md"
+    precedent.write_text(
+        "".join(f"{k}: {PRECEDENT_VALUES[k]}\n" for k in PL.RESULT_KEYS), "utf-8"
+    )
+    summary = tmp_path / "issue-summary.md"
+    summary.write_text("# Summary: #9 x\n\n- Effort estimate: 3 hours\n", "utf-8")
+    argv = ["append", "--precedent", str(precedent), "--to", str(summary)]
+    assert PL.main(argv) == 0
+    once = summary.read_bytes()
+    assert PL.main(argv) == 0
+    capsys.readouterr()
+    assert summary.read_bytes() == once
+    assert once.count(b"<!-- sc:issue:precedent v1 -->") == 1
 
 
 def test_claim_final_output_prints_the_precedent_lines_and_no_unsafe_path_text():


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:46:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1456
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1456
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep, word-boundary, then Read of each site): the old names of the 22 renamed tests are referenced nowhere outside the test files themselves, the package artifact t3-token-set.md (updated) and generated caches; tests/commands/test_closeout_command.py is unchanged and still passes. The three closeout tests merged into test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof keep the same worlds and the same expect_prec checks (the no_proof case builds the world without comments as before). The three merged into test_post_failure_unknown_outcome_and_failed_readback keep the same state keys and assertions per scenario; test_precedent_failed_comment_read_is_failed stays apart. The requirement test reads the design from .dev/brainstorms/20261222-issue-1456-solved-issue-registry/design-spec.md, which holds the same section 5 as the package source.md (diff showed no difference), and that folder is a work file of this issue that must be staged with the change. The four test files ran together: 1346 passed. make lint passes; make sync-dev and make verify-sync agree. No product file changed in this task.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
