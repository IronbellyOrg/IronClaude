# Task 21 proof: the three additions reach a functional result

All runs below were made on 2026-12-23 in this checkout with `uv run pytest ... -v -p no:cacheprovider`
(full output kept in /tmp/t21/proof-script.out while this task ran). The rehearsals are local only: a
bare local origin, a recording `gh` stand-in, a stand-in `uv` and stand-in proof files; no branch,
push, pull request or account change was made on GitHub.

Stable references are the ones the plan names in its Constraints (worker eligibility REQ-41; safe
start and continuation REQ-39, REQ-42, REQ-44; starters are not ceilings REQ-45). The issue
criterion this task closes is REQ-1572002 (the task's Covers line).

## 1. Worker continuation (REQ-41)

Original need: a worker may start the same run with no new flag, mode or permission; before a step it
may not perform, the authorized coordinator continues the same saved run with no new intake; if that
is impossible the run stops at that step with `E-SKC-STEP-FAILED`.

| Test (file) | Expected | Observed |
|---|---|---|
| `test_workers_can_start_and_transfer_within_authority` (test_skill_creator_protocol.py) | only `--capture` and `--from` flags, no `## Unattended mode`, the exact worker, transfer and stop sentences in the command, `SKILL.md` and `refs/submit.md` | `PASSED [100%]`, `7 passed, 78 deselected` for the seven protocol-file tests run |
| `test_authorized_continuation` (test_skill_creator_script.py) | ordinary session and full-submit worker finish with 1 commit, 1 push of the feature branch only, 1 stand-in `pr create`; a refused plan gate makes no push; a local-commit-only worker and a worker without staging authority hand off at wave 5 as `Handoff(5, ("stage",))` with no git write, no staged change, no build call and no `gh` call; the authorized coordinator then continues the same run with no new intake, name check, replanning or duplicate stand-in call | `test_authorized_continuation PASSED` |
| `tests/skills/test_worker_contract.py` (existing contract and the five classified write-verb rows) | all pass | `1645 passed, 1 warning in 6.16s` |

## 2. Safe resume (REQ-39, REQ-42, REQ-44)

Original need: a rerun resumes from saved files and the saved baseline; a path of uncertain ownership
stops before anything is staged or published (`E-SKC-OWNERSHIP`, `E-SKC-PARTIAL-STAGE`); the
person's work is left as it was; a push is never repeated and never made when the branch moved.

Ran (all `PASSED`, 65 passed in the whole selection, `exit=0`, 220.35 s): `test_baseline_and_snapshots_are_written_once`,
`test_staged_user_work_survives_and_is_not_committed`, `test_branch_and_saved_run`,
`test_partially_staged_unrelated_path_stops_untouched` (5 cases), `test_new_unrelated_file_mid_run_is_left_out`,
`test_approved_path_dirty_before_the_run_stops`, `test_person_edit_before_the_build_is_told_apart` (direct, interrupted, transfer),
`test_run_files_recorded_by_the_build_are_committed`, `test_approved_file_edited_after_the_build_stops` (matches, differs),
`test_claude_paths_are_left_out`, `test_interrupted_build_without_edits_resumes_and_publishes_only_approved` (stop, cutoff),
`test_cutoff_with_unproven_task_changes`, `test_person_edit_to_an_approved_file_during_the_interruption_stops` (stop, cutoff),
`test_person_edit_to_a_path_no_task_names_stops`, `test_person_edit_to_a_completed_tasks_file_stops`,
`test_person_edit_to_an_unapproved_file_is_left_out`, `test_restored_edit_resumes_automatically`,
`test_second_interruption_is_checked_against_the_latest_attempt`, `test_crash_after_the_final_review_uses_its_state_digest` (same, changed),
`test_edit_during_a_running_attempt_to_a_path_no_task_records_stops`, `test_commit_made_during_the_run_stops`,
`test_missing_implement_snapshot_counts_as_uncertain`, `test_unrelated_package_stays_staged_and_out_of_the_commit`,
`test_own_package_is_in_the_commit`, `test_index_after_the_commit_keeps_unrelated_staged_work`,
`test_rerun_after_the_commit_adopts_it_and_never_commits_twice`, `test_push_landed_but_not_recorded_is_not_pushed_again`,
`test_push_retry_refuses_when_the_branch_moved_or_the_commit_is_gone` (branch_moved, commit_gone, head_moved),
`test_interruptions_after_the_commit_and_after_the_push_submit_once` (after-commit, after-push),
`test_run_folder_survives_and_lists_what_was_left_out`.

Also run and passed in test_skill_creator_protocol.py: `test_stop_lines_are_present`, `test_error_rows`, `test_will_do_states_the_write_scope`,
`test_the_only_write_verb_lines_are_the_five_classified_lines`, `test_gitignore_ignores_the_run_folder`, `test_routing_row`
(`7 passed, 78 deselected`).

Expected and observed (from the assertions of these tests): a stop prints `E-SKC-OWNERSHIP` or
`E-SKC-PARTIAL-STAGE` before any stage or push, the run files are unchanged by the stop, no second
commit (`rev-list --count origin/<dev>..HEAD` is 1 after a finished run), exactly one push call and one
`pr create`, and the left-out paths are listed in `stage.txt` or `commit.md`. Observed: every one of the
tests above passed.

## 3. Extension coverage (REQ-45)

Original need: an accepted addition that no starter covers carries one stable reference from intake
through the merged requirement, the spec's Added row, the plan task and criterion, the review's
coverage, the delivered script and its test, to the final evidence; a missing link stops the run; a
reasoned "Added: none" is valid and invents nothing.

| Test | Expected | Observed |
|---|---|---|
| `test_added_behaviour_reaches_verification` | for `ADD-01` and again for `REQ-DEDUP-7`: every link covered; the briefing lists one pull request once: expected entries 1; test file prints `ok`; deduplication replaced by a pass-through: actual entries 2, test exit non-zero, gap `result`; test removed: gap `test` | `PASSED`; the freshly rewritten `artifacts/t17-added-proof.md` says, for both references: `expected entries: 1`, `actual entries ...: 1`, `delivered test file run on its own: prints ok, exit 0`, `actual entries 2, test exit non-zero, verification gap: result`, `verification gap: test` |
| `test_missing_addition_coverage` (16 cases: requirement, rationale, component, behaviour, task, criterion, review, script, test, result, skipped_review, empty_added_row, unsupported_none, none_without_reason, disconnected_script, two_entries) | each case stops with `coverage: refused E-SKC-STEP-FAILED <wave> <link>` (or the mechanical `wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete ...`), nothing built or published, and the same stop again on a rerun | all 16 `PASSED` |
| `test_justified_variation_and_none` | reasoned none: no `dedupe` file committed, the original need still verified (2 distinct pull requests give 2 entries), `next: 8 -`, no stand-in called twice; a long justified reference passes; the shared checks accept both valid shapes and fail a pair that lost its Activation | `PASSED` |

## 4. Local rehearsal of both starting points

`test_both_starting_points_end_to_end[idea]` and `test_both_starting_points_end_to_end[repeated]` (a
`--capture --from notes.md` line): wave 0 gives `Next(1, "-")`; the same line rerun at every wave
boundary resumes at the right wave (`open-run ... rerun`); the final `next` is `Next(8, "-")`; one
run folder, one commit, one push of the feature branch only, one stand-in pull request; `commit.md`
holds `plan gate: ok`, `pushed: yes` and the branch; `pr-lookup` ends `pr: done <number>`; the last
`wave-check` is `wave-check: ok 7`. Observed: `test_both_starting_points_end_to_end[idea] PASSED` and
`test_both_starting_points_end_to_end[repeated] PASSED`.

The whole file `tests/skills/test_skill_creator_script.py` also ran once in full after the last comment edit of
`creator.sh` (gate 7 of `t21-gates.log`: `2760 passed, 1 warning in 419.41s`), and again inside `make test`.
