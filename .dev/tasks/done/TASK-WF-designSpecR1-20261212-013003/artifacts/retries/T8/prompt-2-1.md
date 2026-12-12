0b925267828998923aa037a911c1e99afc0198e4
Review one task for spec compliance.

Task brief: ## Task 8: Rewrite refs/merge-guard.md to the whole-run contract and update its pin tests

Depends on: Task 3, Task 4, Task 7

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md`, `tests/pr_submit/test_merge_guard_protocol.py` (the tests named below; re-locate by name) and `tests/skills/test_worker_contract.py` (swap the key of every changed ref line that carries a write verb and add a row for every new such line). Source sections 3.1, 5.1 to 5.7, 6.1 to 6.5 and 7.

Rewrite the ref: the title and intro (hold from create or attach until the verified final checkpoint; the split of duties stays); section 1 (the five steps of every mutation and the event table, adding the fields `purpose`, `expected_head`, `watermark` and `deadline` of the ownership and ready requests, every ready request of the final release (the D-RETRY retry included) carrying `purpose` `final`, `watermark` and `deadline`, and the idempotency key note for cycle `run`); section 2 (engage at create or attach: the create path of source section 5.1, the attach path, the crash-window table, levels 0 to 2 and `--merge-guard off`); section 3 (pre-push, unchanged); section 4 replaced by Checkpoint (the four sites and the answer table of source section 5.3), Final release (Wave 8b disposition replies, evidence, decide, the ready call and the D-RETRY rule of source section 5.4) and Post-ready window (source section 5.5); section 5 (foreign toggle and unreadable timeline, adding the window cases); section 6 (exit report: the `merge_guard` values, the new `merge_guard_live`, `final_head_reviewed` and `unverified_medium_plus_count`, the statuses of source section 6.5, `unavailable` for a guard that never engaged, and the limits: no compare-and-set, a same-direction toggle during an uncertain call looks like the run's own, concurrent guard writers unsupported, a repository whose workflows skip drafts always holds so `--merge-guard off` is its path, and the CI-fix bound result of Task 7, stated as bounded (with the symbol that bounds it) or unverified, with no artifact path in the ref); section 7 (resume rows 1 to 9 with the new rows 3a and 3b of source section 5.6, taking the push kind from the dangling push record). In the engage table and in resume row 7, RETRY_RELEASE is stated to mean: re-run `final_release_decision` on fresh evidence, so the ready call is reached only through the Final release section. D-RETRY says how `head_moved` is detected on a retry (the `head_matches` field of the answer, also on the `changed:false` short-circuit). Add a section with the probe table of source section 6.2 (every cell of the three reviewer rows `unknown`, the CI row's two cells `not applicable`, vendor notes labelled as documentation not observed) and the rules for `unknown` of source section 6.3.

Constraints on the ref text: it never names `release_decision`; it names only core functions that exist in `merge_guard.py`; it uses only reasons the module returns, so the reasons only `release_decision` returns (`no_edits`, `pushed`, `push_not_completed`) are removed from the ref and from the reason pin list; it writes no back-ticked upper-case token other than `OPEN` and the `GuardAction` names (the action-name test turns every other back-ticked upper-case token, such as REPORT_ONLY or CONFLICTING, into a required guard action; lower-case reasons and status values keep their backticks); it writes "never merges, never enables auto-merge" without the literal merge command or flags; every `gh` line stays repo-scoped; it names no source path, python fence or line pointer.

Update these tests in `tests/pr_submit/test_merge_guard_protocol.py`: `test_the_ref_has_a_section_for_each_step` headings, `test_the_cycle_id_is_minted_only_in_the_engage_section`, `test_engage_names_the_trigger_and_once_per_cycle` (now: the ownership record at create or attach), `test_engage_failure_halts_before_any_edit_with_the_pinned_reason` (the engage section keeps the sentences "`terminal_halted` reason `draft_guard_unavailable` before any edit" and "unreadable timeline at engage", or the pin is rewritten with them), `test_a_draft_guard_unavailable_halt_reports_unavailable` (the Exit report keeps "whatever `guard_status` returns", or its pin is rewritten in this task), `test_unpublished_or_uncertain_exits_leave_the_pr_draft_and_report_held`, `test_release_runs_after_publication_and_before_reply_resolve_and_retrigger` (replace with a test that the final release is the only release and runs after Wave 8b and the CI wait), `test_resume_runs_below_ordinal_3_and_with_the_flag_off_and_uses_published`, `test_every_core_function_the_ref_names_exists_in_the_module`, `test_every_action_name_in_the_tables_is_a_guard_action`, `test_every_reason_the_ref_names_is_returned_by_the_module`, `test_the_ref_lists_every_guard_status_value`, `test_the_calls_are_written_with_keyword_arguments_that_match_the_signature` (parametrize over `engage_decision`, `checkpoint_decision`, `final_release_decision`, `post_ready_decision`, `resume_decision`), `test_resume_row_4_sends_a_ci_cycle_to_the_ci_wait_and_not_to_the_re_trigger`, `test_resume_row_3_states_the_allowance_for_earlier_failed_mutations`, `test_the_engage_table_names_the_rebind_action_and_the_fold_wording` (its lookup takes the first line of the whole ref that starts with `| 3 |`, which the new numbered tables would shadow: scope it to the Resume section, or anchor it on `| 3 | `RECONCILE` |` as `test_resume_row_3_states_the_allowance_for_earlier_failed_mutations` does); add pins for the probe table values (the three reviewer rows `unknown`, the CI row's two cells `not applicable`), the rules for `unknown` of source section 6.3, the limits text (a pin that its CI-fix bound sentence states the result and names no artifact path) and the new resume rows.

Covers: REQ-1047001, REQ-1047002, REQ-1047003, REQ-1047004, REQ-1047005, REQ-1047006, REQ-1047007, REQ-1047008, REQ-1047009

Acceptance criteria:
- T8.AC1: `uv run pytest -v` over these node ids, each written `tests/pr_submit/test_merge_guard_protocol.py::<name>`, passes: `test_the_title_names_the_merge_guard`, `test_fenced_commands_start_with_an_allowed_program_or_an_existing_script`, `test_pre_push_halts_on_a_pr_that_is_not_open`, `test_the_ref_has_a_section_for_each_step`, `test_the_cycle_id_is_minted_only_in_the_engage_section`, `test_engage_names_the_trigger_and_once_per_cycle`, `test_engage_failure_halts_before_any_edit_with_the_pinned_reason`, `test_a_draft_guard_unavailable_halt_reports_unavailable`, `test_unpublished_or_uncertain_exits_leave_the_pr_draft_and_report_held`, `test_resume_runs_below_ordinal_3_and_with_the_flag_off_and_uses_published`, `test_every_core_function_the_ref_names_exists_in_the_module`, `test_every_action_name_in_the_tables_is_a_guard_action`, `test_every_reason_the_ref_names_is_returned_by_the_module`, `test_the_ref_lists_every_guard_status_value`, `test_the_calls_are_written_with_keyword_arguments_that_match_the_signature`, `test_resume_row_4_sends_a_ci_cycle_to_the_ci_wait_and_not_to_the_re_trigger`, `test_resume_row_3_states_the_allowance_for_earlier_failed_mutations`, `test_the_engage_table_names_the_rebind_action_and_the_fold_wording`, the replacement test for the old release-order test and each new pin test of this task (the SKILL.md, command and user-guide tests of that file are updated in Tasks 9 and 10); the full-file run is Task 10's acceptance.
- T8.AC2: `grep -w "release_decision" src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` prints nothing.
- T8.AC3: The ref names the Final release section as the only place where a ready call is made and states that the skill never merges and never enables auto-merge.
- T8.AC4: The probe table in the ref has one row each for Augment, Codex code review, Codex security review and CI, with every cell of the three reviewer rows equal to `unknown` and the two cells of the CI row equal to `not applicable`.
- T8.AC5: The ref's fenced commands still start only with an allowed program or an existing script, and every `gh` line carries `--repo "$REPO"`.
- T8.AC6: `uv run pytest tests/skills/test_worker_contract.py -v -k "classified or stale"` passes.
Global constraints: ## Constraints
- Python work uses UV only: `uv run pytest <path> -v`, never bare `python`, `python -m` or `pip`.
- Edit primitives under `src/superclaude/` (commands, skills, refs) and docs under `docs/`, then run `make sync-dev`. At the commit step stage `src/`, `docs/`, `tests/` and `.dev/tasks`; never stage anything under `.claude/` (only `.claude/settings.json` is tracked), never use `git add -f` on a `.claude/` path, and never stage `.dev/issues/`.
- `src/superclaude/pr_submit/merge_guard.py` stays a pure decision core: no I/O, imports only `__future__`, `re`, `dataclasses`, `enum` and `.conflicts`, and no line may contain the words `gh` or `git` (tests `test_module_has_no_version_control_or_hosting_command_word` and `test_module_imports_only_the_allowed_modules` in `tests/pr_submit/test_merge_guard.py`). No docstring line may start with `from ` or `import ` at column 0.
- `tests/pr_submit/test_static_grep.py` holds a second purity set: `merge_guard.py`, `refs/state-machine.md` and `refs/loop-guard.md` contain zero `gh` or `git` tokens, so any sentence added to those files avoids both words. `refs/review-retrigger.md`, `refs/merge-guard.md` and `refs/thread-reply.md` are outside that set, but every `gh` line in them stays repo-scoped.
- No new run-log event type (the enum in `src/superclaude/pr_submit/models.py` stays at 45 members), no new `MonitorState`, no FSM transition, no change to `src/superclaude/pr_submit/fsm.py` other than a comment-only edit of the stale merge-guard sentence near its lines 41 to 42, no change to `src/superclaude/pr_submit/loop_guard.py`, and one round counter only.
- The skill never merges and never enables auto-merge. The merge command, its auto flag and its admin flag appear nowhere under `src/superclaude/skills/sc-pr-submit-protocol/`, and the prose says "never merges, never enables auto-merge" without those literals.
- Levels 0 to 2 and `--merge-guard off` make no draft or ready call, post no initial trigger and add no `--draft`; a draft a person owned before the run is never marked ready by the run.
- Installed primitives (the skill, its refs, the command file) never tell an agent to read or verify another primitive through a `src/superclaude/...` path; maintainer notes about editing this repository are the only exception.
- The disposable-pull-request probe (rows D1 to D8 of the source) is the owner's step and is not run by this plan. Every probe cell of the three reviewer rows ships as `unknown`, the CI row's two cells are `not applicable`, and the pull request body states that release gates G4 and G5 (reviewer and CI behaviour on a draft and on a ready transition) stay unverified.
- Issues 1153 (shared pull-request state read), 956 and 618 were all open on 2026-12-11. Task 1 records their state in `./artifacts/preflight.md`. If 1153 has not landed, the plan builds on the existing `--read` and `GuardRead` as the source says. The preflight artifact ends with a "PR body notes" section (the state of 1153, the note that its author must wrap or equal `GuardRead`, and the sentence that gates G4 and G5 stay unverified) for the later pull request step to paste. Never rebase in the middle of this plan: any merge of `origin/integration` happens at the commit step.
- Line numbers quoted in a task come from reads made while the design and the plan were written and drift: re-locate each by its quoted text before editing.
- Pull requests target `IronbellyOrg/IronClaude` only, through `/sc:pr-submit --monitor 3`; this plan opens none.
Start sha: 0b925267828998923aa037a911c1e99afc0198e4
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-grep.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-grep.log
new file mode 100644
index 000000000..e69de29bb
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-lint.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-lint.log
new file mode 100644
index 000000000..f3cb02cda
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-lint.log
@@ -0,0 +1,2 @@
+All checks passed!
+72 files already formatted
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-nodes.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-nodes.log
new file mode 100644
index 000000000..b5609539f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-nodes.log
@@ -0,0 +1,70 @@
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ref_exists_and_the_script_it_names_is_a_file PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ref_has_a_section_for_each_step[Engage] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ref_has_a_section_for_each_step[Pre-push] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ref_has_a_section_for_each_step[Checkpoint] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ref_has_a_section_for_each_step[Exit report] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ref_has_a_section_for_each_step[Resume] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ref_has_a_section_for_each_step[Probe table] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_checkpoint_section_has_a_part_for_each_moment[Checkpoint] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_checkpoint_section_has_a_part_for_each_moment[Final release] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_checkpoint_section_has_a_part_for_each_moment[Post-ready window] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_title_names_the_merge_guard PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_fenced_commands_start_with_an_allowed_program_or_an_existing_script PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_every_gh_line_of_the_ref_is_repo_scoped PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ref_carries_no_source_path_python_fence_or_line_pointer PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ref_names_no_force_or_push_form PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_cycle_id_is_minted_only_in_the_engage_section PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_engage_names_the_ownership_record_at_create_or_attach PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_engage_failure_halts_before_any_edit_with_the_pinned_reason PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_unpublished_or_uncertain_exits_leave_the_pr_draft_and_report_held PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_pre_push_halts_on_a_pr_that_is_not_open PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_final_release_is_the_only_release_and_runs_after_wave_8b_and_the_ci_wait PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_checkpoint_never_releases_and_the_window_is_not_a_state PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_resume_runs_below_ordinal_3_and_with_the_flag_off_and_uses_published PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_l2_line_is_not_copied_into_the_ref PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_every_core_function_the_ref_names_exists_in_the_module PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_every_action_name_in_the_tables_is_a_guard_action PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_every_reason_the_ref_names_is_returned_by_the_module PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ref_lists_every_guard_status_value PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_calls_are_written_with_keyword_arguments_that_match_the_signature[engage_decision] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_calls_are_written_with_keyword_arguments_that_match_the_signature[checkpoint_decision] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_calls_are_written_with_keyword_arguments_that_match_the_signature[final_release_decision] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_calls_are_written_with_keyword_arguments_that_match_the_signature[post_ready_outcome] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_calls_are_written_with_keyword_arguments_that_match_the_signature[post_ready_decision] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_calls_are_written_with_keyword_arguments_that_match_the_signature[resume_decision] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_resume_below_ordinal_3_reports_and_does_not_reconcile PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_only_a_failed_or_incomplete_read_halts_at_engage PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_a_draft_guard_unavailable_halt_reports_unavailable PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_wave0_bullet_is_flat_early_and_ungated PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_pinned_wave0_text_names_no_gate PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_wave0_check_fails_on_each_way_the_bullet_can_go_wrong PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_flag_row_follows_the_conflict_flag_and_matches_the_parser PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_output_row_lists_every_status_and_carries_the_l2_line_in_skill_md PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_wave_structure_has_one_guard_line_before_wave_1 PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_new_skill_lines_name_no_gh_write_no_python_and_no_second_ref_rule PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_each_guard_bullet_is_gated_and_states_its_sentences[3-needs0] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_each_guard_bullet_is_gated_and_states_its_sentences[6-needs1] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_each_guard_bullet_is_gated_and_states_its_sentences[8-needs2] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_each_guard_bullet_test_fails_when_a_phrase_or_the_bullet_is_removed[3-needs0] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_each_guard_bullet_test_fails_when_a_phrase_or_the_bullet_is_removed[6-needs1] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_each_guard_bullet_test_fails_when_a_phrase_or_the_bullet_is_removed[8-needs2] PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_wave3_bullet_is_not_an_unconditional_engage PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_wave6_bullet_puts_pre_push_before_release_and_release_before_the_rest PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_wave8_text_names_the_ci_kind_and_the_ci_cycle_id PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_s5a_and_pre_push_sentences_are_byte_identical_to_the_recorded_text PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_state_machine_overlay_says_guard_phases_are_folded_values PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_command_argument_hint_names_the_flag_after_the_conflict_flag PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_command_options_row_has_the_flag_default_and_off_line PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_command_flag_appears_in_the_hint_the_row_and_the_section_heading PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_command_section_states_default_on_clear_command_and_unverified_gates PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_command_clear_command_is_one_repo_scoped_fenced_line PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_user_guides_document_the_flag_the_clear_command_and_the_open_gate PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_resume_row_4_sends_a_ci_cycle_to_the_ci_wait_and_not_to_the_re_trigger PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_resume_row_3_states_the_allowance_for_earlier_failed_mutations PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_engage_table_names_the_rebind_action_and_the_fold_wording PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_resume_table_has_the_post_ready_rows_and_the_created_draft_reason PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_probe_table_ships_unknown_for_every_reviewer_cell_and_na_for_ci PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_rules_for_unknown_are_stated PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_limits_state_the_ci_fix_bound_result_and_name_no_artifact_path PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_ownership_and_ready_requests_carry_their_new_fields PASSED
+tests/pr_submit/test_merge_guard_protocol.py::test_the_evidence_table_covers_every_final_evidence_field PASSED
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-tests.log
new file mode 100644
index 000000000..b7fe7084a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-tests.log
@@ -0,0 +1,6 @@
+........................................................................ [ 96%]
+........................................................................ [ 98%]
+..............................................                           [100%]
+
+================== 3763 passed, 1 skipped in 71.17s (0:01:11) ==================
+====================== 3 passed, 1230 deselected in 0.54s ======================
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
index b3ecc22ad..a60fe7dec 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
@@ -1,25 +1,30 @@
-# Merge Guard (MG) — hold the PR as a draft while a fix cycle runs (issue #375)
+# Merge Guard (MG) — hold the PR as a draft from create or attach until the verified final checkpoint (issues #375, #1047)
 
-This ref is the protocol for the **merge guard**. At `--monitor 3` a PR that is green but is
-about to be remediated is turned into a draft as soon as a verified finding of Medium severity or
-higher is routed to a fix, and is marked ready again only when that cycle's fix push is confirmed on
-the PR head (or a zero-edit cycle is proven). Every failure, override, crash, resume and exit path
-leaves the PR in a known, reported state.
+This ref is the protocol for the **merge guard**. At `--monitor 3` the PR is a draft from the moment
+the run creates it (or attaches to it) until one final decision marks it ready, after every review
+and every check on the final head is answered. While it is a draft, reviews, fixes, pushes, replies and
+the CI wait all happen on a PR that cannot be merged by mistake. A draft is a workflow barrier, not a
+universal lock: whether every repository treats a draft as non-mergeable is unverified. Every failure,
+override, crash, resume and exit path leaves the PR in a known, reported state. The skill never merges
+and never enables auto-merge.
 
 > **NOTE (split of duties, NFR-6).** The deterministic core **DECIDES** and this skill **PERFORMS**,
 > the same split as the push triad and the re-trigger. The decisions are the functions of
-> `superclaude.pr_submit.merge_guard` (`engage_decision`, `release_decision`, `resume_decision`,
+> `superclaude.pr_submit.merge_guard` (`engage_decision`, `checkpoint_decision`,
+> `final_release_decision`, `post_ready_outcome`, `post_ready_decision`, `resume_decision`,
 > `classify_toggles`, `guard_status`, `fix_cycle_id`, `next_cycle_number`, `pending_requests`,
 > `held_cycle_published`); the folded state is `rebuild_state()["draft_guard"]` of the run log. All
 > GitHub I/O is `scripts/set-draft-state.sh`. The guard phases (`engage_pending`, `held`,
-> `release_pending`, `released`, `disabled`) are fold values, not `MonitorState` members.
+> `release_pending`, `released`, `disabled`) are fold values, not `MonitorState` members: the guard adds
+> no state, no transition and no counter to the state machine.
 
 ## 1. The five steps of every mutation
 
 Every draft or ready change runs the same five steps, in order:
 
 1. **Read** with the script (live state, head, timeline count).
-2. **Decide** with the core function for the moment (Engage, Release or Resume).
+2. **Decide** with the core function for the moment (Engage, Checkpoint, Final release, Post-ready window
+   or Resume).
 3. **Request**: append `draft_guard_requested` to the run log (the append is fsynced) **before** the call.
 4. **Mutate** with the script.
 5. **Settle**: append `draft_guard_settled` with the outcome.
@@ -29,59 +34,104 @@ The script is the only place that talks to GitHub:
 ```bash
 scripts/set-draft-state.sh --pr <N> --repo "$REPO" --read
 scripts/set-draft-state.sh --pr <N> --repo "$REPO" --to draft
-scripts/set-draft-state.sh --pr <N> --repo "$REPO" --to ready
+scripts/set-draft-state.sh --pr <N> --repo "$REPO" --to ready --expect-head <sha>
 ```
 
 Each call prints one JSON line. `--read` gives `ok`, `state`, `isDraft`, `headRefOid`,
-`autoMergeRequest`, `transitions` and `complete`; `--to` gives `ok`, `state`, `isDraft`, `headRefOid`,
-`changed` and `error` (`not_open`, `read_failed`, `mutation_failed` or `verify_failed`). It is
-idempotent: a PR already in the target state answers `changed: false`, so a retry or a resume re-issue
-is safe. Build the `GuardRead` of the core from the `--read` line.
+`autoMergeRequest`, `transitions`, `complete`, `error`, `error_class` and `detail`; `--to` gives `ok`,
+`state`, `isDraft`, `headRefOid`, `changed`, `error` (`not_open`, `read_failed`, `mutation_failed` or
+`verify_failed`), `error_class`, `detail` and `head_matches`. `error_class` is `rate_limited`,
+`permission`, `auth`, `not_found` or `unknown` (null when `ok` is true) and `detail` is the first 300
+characters of what the failed call printed. `head_matches` is `true` or `false` after a mutation or a
+`changed: false` answer when `--expect-head` was passed, and null otherwise; `false` keeps `ok` true
+because the state was reached. The script is idempotent: a PR already in the target state answers
+`changed: false`, so a retry or a resume re-issue is safe. A non-zero answer never proves the call did
+not apply; `mutation_failed` and `verify_failed` stay unknown until a `--read` reconcile. Build the
+`GuardRead` of the core from the `--read` line.
 
 | Event | Fields |
 |---|---|
-| `draft_guard_requested` | `run_id`, `cycle_id`, `to` (`draft` or `ready`), `idempotency_key`, `timestamp`; the first request of the run also carries `timeline_baseline` (the `transitions` of the read) and `original_is_draft` (the `isDraft` of the read) |
+| `draft_guard_requested` | `run_id`, `cycle_id`, `to` (`draft` or `ready`), `idempotency_key`, `timestamp`; the first request of the run also carries `timeline_baseline` (the `transitions` of the read), `original_is_draft` (the `isDraft` of the read, or false for a PR this run created) and `expected_head` (the `headRefOid` of the read); every request of the whole-run guard also carries `purpose` (`created_draft`, `attach`, `final` or `post_ready`); every ready request of the final release, the D-RETRY retry included, carries `purpose` `final`, `watermark` (the UTC time of the first ready request) and `deadline` (the watermark plus `--timeout`, as an absolute UTC time) |
 | `draft_guard_settled` | `run_id`, `cycle_id`, `to`, `idempotency_key`, `outcome` (`confirmed`, `failed` or `skipped`), `changed`, `cause`; a skip that has no request also carries `original_is_draft` |
 
 The `idempotency_key` is `guard:<run_id>:<cycle_id>:<to>:a<k>`, where `k` is 1 plus the number of
-earlier requests with the same cycle and direction, so a retry is its own request.
-
-## 2. Engage (end of Wave 3, L3 with `--merge-guard draft`)
-
-**Trigger.** Engage runs once per cycle id, at the end of Wave 3, only when at least one verified
-finding of Medium severity or higher is routed to a fix: the Medium-or-higher routed-finding trigger.
-It applies to a review-fix cycle and to a CI-fix cycle (Wave 8). It never runs for a conflict-merge
-cycle (`sync-` and `conflict-` ids) and never below ordinal 3 or with `--merge-guard off`; the core
-returns `NOOP` for those, with reason `ordinal`, `mode_off` or `conflict_cycle`.
-
-**Cycle id (the single place it is minted).** This section is the one place where the
-guard-enabled cycle id is minted: call `fix_cycle_id(kind, next_cycle_number(<run-log events>, kind))`
-once, with kind `fix` for a review-fix cycle and kind `ci` for a CI-fix cycle (ids `fix-<n>` and
-`ci-<n>`). Use that id unchanged as the `cycle_id` of `push_decision`, `push_initiated` and
-`push_completed`, and of `rereview_requested`, so the guard, the push and the re-trigger of one cycle
-share one key. With `--merge-guard off` nothing is minted here and the existing behaviour stands.
-
-**Steps.** Read, then decide with
-`engage_decision(mode=..., ordinal=..., cycle_id=..., guard=..., read=...)` (the three decision
-functions take keyword arguments only) where `guard` is the folded state. Act on the answer:
+earlier requests with the same cycle and direction, so a retry is its own request. With the reserved
+cycle `run`, `k` counts every earlier request of that direction: the create is `draft:a1` and a first
+re-draft is `draft:a2`.
+
+## 2. Engage (create or attach, Wave 0)
+
+The guard engages once per run, at the start: when the run creates the PR (`--draft` at create) or when
+it attaches to an existing PR with `--pr <N>`. It never runs for a conflict-merge cycle (`sync-` and
+`conflict-` ids) and never below ordinal 3 or with `--merge-guard off`; the core returns `NOOP` for
+those, with reason `ordinal`, `mode_off` or `conflict_cycle`. The guard's own cycle id is the reserved
+`run`; no fix cycle engages again, and a guard held under `run` never rebinds.
+
+**Cycle ids (the single place they are minted).** This section is the one place where a cycle id is
+minted: the per-cycle bullets of the skill call `fix_cycle_id(kind, next_cycle_number(<run-log events>, kind))`
+once per cycle, with kind `fix` for a review-fix cycle and kind `ci` for a CI-fix cycle (ids `fix-<n>`
+and `ci-<n>`), and use that id unchanged as the `cycle_id` of `push_decision`, `push_initiated`,
+`push_completed` and `rereview_requested` of that cycle. These ids label events only: the guard's
+requests and settles use `run`. The string `run` is reserved and never minted, and the count of
+`rereview_requested` events skips it.
+
+**Create path (level 3, `--merge-guard draft`).** In this order:
+
+1. The existing preflight, repo resolution and the plan gate.
+2. Create the PR as a draft (`--draft`), and verify that the returned URL names the resolved repo. A
+   misrouted URL halts as before.
+3. Open the run log (`RunLog` on the new PR number) and mint `run_id` once. Wave 1 continues this log.
+4. One `--read`. It must show `ok`, `OPEN`, a draft, `complete` and an integer `transitions`. An
+   unreadable read is retried 3 times, 5 seconds apart; if it stays unreadable the run halts with
+   `terminal_halted` reason `draft_guard_unavailable` before any edit, and the message names
+   `--merge-guard off` and prints the clear command. The request is never written with a null baseline.
+5. Append `draft_guard_requested` (cycle `run`, `to` `draft`, `purpose` `created_draft`,
+   `original_is_draft` false, `timeline_baseline`, `expected_head`), then `draft_guard_settled` with
+   outcome `confirmed`, `changed: false`, cause `created_draft`. The fold now says phase `held`,
+   owned. Print the clear command once.
+6. The head binding of the skill and the conflict check run next. The binding's head becomes the
+   pre-push SHA; if it differs from the logged `expected_head` the run halts with `terminal_halted`
+   reason `pr_head_mismatch`.
+7. A failed `--draft` create halts with reason `draft_guard_unavailable` and is never retried without
+   `--draft`. A lost create response is resolved by looking the PR up by its branch
+   (a PR list call scoped with `--repo "$REPO"`, the head branch and all states), never by creating again. A draft found that
+   way with no guard record in any log is human-owned: the next attach skips it and it is never marked
+   ready.
+
+**Attach path (`--pr <N>`, level 3, guard on).** The engage is the first step once the PR number is
+known, before the plan gate, so the PR is mergeable only for the attach itself. Open the log, read, then
+decide with `engage_decision(mode=..., ordinal=..., cycle_id=..., guard=..., read=...)` (the decision
+functions take keyword arguments only) where `guard` is the folded state and `cycle_id` is `run`. Act on
+the answer:
 
 | Action | What to do |
 |---|---|
-| `ENGAGE` | Request `draft` (with `timeline_baseline` and `original_is_draft` on the first request of the run), run `--to draft`, settle `confirmed` (`changed` as printed). The phase is now `held`. Print the clear command once. When the decision notes carry `auto_merge_armed`, add that auto-merge is armed to the report. |
-| `SKIP_ALREADY_DRAFT` | The PR was a draft before this run: settle `skipped` with cause `already_draft` (carrying `original_is_draft: true`), never mutate, and keep going. The phase is `disabled` and the report says `off`. |
+| `ENGAGE` | Request `draft` (with `timeline_baseline`, `original_is_draft`, `expected_head` and `purpose` `attach` on the first request of the run), run `--to draft`, settle `confirmed` (`changed` as printed). The phase is now `held`. Print the clear command once. When the decision notes carry `auto_merge_armed`, add that auto-merge is armed to the report. |
+| `SKIP_ALREADY_DRAFT` | The PR was a draft before this run: settle `skipped` with cause `already_draft` (carrying `original_is_draft: true`), never mutate, and keep going. The phase is `disabled`, the PR is human-owned and is never marked ready, and the report says `off`. |
 | `SKIP_USER_OVERRIDE` | Settle `skipped` with cause `user_override`; no more draft calls this run; keep going and report `user_override`. |
-| `RETRY_RELEASE` | A release is still pending and the draft is owned: run the Release steps first, then decide again. |
-| `REBIND` | The guard is already held by an earlier cycle and a later cycle reuses the draft (reason `cycle_rebound`): settle `confirmed` with `changed: false`, cause `cycle_rebound`, the new `cycle_id` and no request, so the held guard follows the new cycle. Resume then judges publication and `target_sha` on this cycle's push, not the earlier one. Nothing is mutated. |
-| `HOLD` | Ownership is unproven: do not mutate, keep going and report `unavailable`. |
+| `RETRY_RELEASE` | A ready call is still pending and the draft is owned: it means re-run `final_release_decision` on fresh evidence, so the ready call is reached only through the Final release section. |
+| `REBIND` | Old logs only: the guard is held under a per-cycle id and a later cycle reuses the draft (reason `cycle_rebound`): settle `confirmed` with `changed: false`, cause `cycle_rebound`, the new `cycle_id` and no request, so the held guard follows the new cycle. A guard held under `run` never rebinds; it answers `NOOP` with reason `already_held`. Nothing is mutated. |
+| `HOLD` | Ownership is unproven, or a post-ready re-draft is pending: do not mutate, keep going and report `unavailable`. |
 | `HALT_PR_NOT_OPEN` | Halt `terminal_halted` with reason `pr_not_open`; push nothing. |
 | `HALT_UNAVAILABLE` | Halt before any edit: see below. |
-| `NOOP` | Nothing to do (already held, disabled or inert). |
+| `NOOP` | Nothing to do (already held, finalized, disabled or inert). |
 
 **Engage failure.** An engage failure, and an unreadable timeline at engage (reason `read_failed` or
 `timeline_unreadable`), halt with `terminal_halted` reason `draft_guard_unavailable` before any edit.
 A failed `--to draft` is settled `failed` first. The message names `--merge-guard off` as the way to
 run without the guard and prints the clear command. No retry is made at engage.
 
+**Crash windows.**
+
+| Crash point | What exists | What the next run does |
+|---|---|---|
+| After create, before the log is opened or before the request | A draft PR with no guard record | Attach treats it as human-owned and never marks it ready. The report names the PR and prints the clear command with "if this run created PR #N, mark it ready by hand after checking it". |
+| Request written, no settle | A dangling `created_draft` request | `--resume` reconciles it: a live draft and no transition since the baseline settle `confirmed`, `changed: false`, so the fold is `held`, owned. |
+| After the settle | Normal | Resume continues. |
+
+**Levels 0 to 2 and `--merge-guard off`.** No `--draft`, no initial trigger, no
+`set-draft-state.sh --to` call; the create command is the one the run used before the guard.
+
 **The clear command.** Print it once, when the engage settles `confirmed`, and again in every held
 report (section 6), with `<N>` and `"$REPO"` filled in:
 
@@ -89,33 +139,133 @@ report (section 6), with `<N>` and `"$REPO"` filled in:
 gh pr ready <N> --repo "$REPO"
 ```
 
+**Initial review triggers (Wave 1, right after the poll baseline is captured).** For every configured
+reviewer stream whose probe row `draft_trigger` is not `no` (section 8) and that has no
+`rereview_requested` event of cycle `run` yet in the run log (the same pairing the S5a re-trigger of
+`refs/review-retrigger.md` uses), post the stream's trigger phrase with
+`scripts/retrigger-review.sh`, and right after each successful post append `rereview_requested` with
+`cycle_id` `run`. Posting is post, then append: a crash between the two can post one trigger twice;
+exactly-once is not promised. A recorded trigger of cycle `run` is not posted again on a second pass.
+A stream whose row is `no` gets no trigger; if its review never arrives the run holds, names that
+stream as the blocker and ends `terminal_augment_no_response` or `terminal_timeout`.
+
 ## 3. Pre-push (Wave 6, at the pre-push head guard step, before `push_decision`)
 
 Read with the script. The PR must show `OPEN`; otherwise halt `terminal_halted` with reason
 `pr_not_open`, push nothing, and report the local commit `<target_sha>` that holds the fixes. This
 read applies whatever the guard phase is, including `disabled`, and at every ordinal that reaches the
-push. It comes in addition to the head check of the pre-push head guard, never in place of it.
+push. It comes in addition to the head check of the pre-push head guard, never in place of it. After
+the pre-push check comes the checkpoint of section 4.
+
+## 4. Checkpoint, final release and post-ready window
 
-## 4. Release (after `push_completed`, before reply, resolve and the S5a re-trigger)
+### Checkpoint (hold, never release)
 
-Release runs after `push_completed` (Wave 6, or Wave 8 for a CI-fix cycle, before the CI re-poll) and
-**before** any reply, resolve or re-trigger, so reviewers see a ready PR. Read, then decide with
-`release_decision(mode=..., ordinal=..., cycle_id=..., guard=..., read=..., applied_edits=..., target_sha=..., push_completed=...)`.
-`applied_edits` is this cycle's count of applied edits, not the run-wide field, so a zero-edit cycle
-after a fixing cycle still releases with cause `no_edits`.
+Four sites, each: read, decide with
+`checkpoint_decision(mode=..., ordinal=..., guard=..., read=...)`, act: (1) the end of Wave 3; (2) the
+Wave 6 pre-push head guard, after the OPEN check; (3) right after every `push_completed`, a sync push
+included; (4) the start of the Wave 8 CI wait. A checkpoint never marks the PR ready. The per-cycle
+bullets only mint ids and run these checkpoints; they never call the engage decision while the guard is
+held. After a push the order is checkpoint, reply and resolve, then the S5a re-trigger, so re-trigger
+comments go out while the PR is a draft.
 
 | Action | What to do |
 |---|---|
-| `RELEASE` | Request `ready`, run `--to ready`, settle `confirmed` with the decision's cause: `pushed` (head equals `target_sha` after `push_completed`) or `no_edits` (the cycle applied no edit, so there is nothing to publish). |
-| `HOLD` | Keep the PR draft and report `held` with the reason (`head_mismatch`, `push_not_completed`, `read_failed` or `timeline_unreadable`) and the clear command; keep going. |
-| `SKIP_USER_OVERRIDE` | Settle `skipped` with cause `user_override`; keep pushing and replying; report `user_override`. |
-| `HALT_PR_NOT_OPEN` | Halt `terminal_halted` with reason `pr_not_open`; report the local commit. |
-| `NOOP` | Nothing is held (or the guard is inert): continue. |
-
-**Release failure.** Retry once: a failed `--to ready` is settled `failed`, then requested again with
-the next `:a<k>` key. An answer of `changed: false` (already in the target state) counts as confirmed.
-A second failure is settled `failed`, the phase stays `release_pending`, the run keeps going and the
-report says `held (release pending)` with the clear command.
+| `NOOP` | Continue (`held_ok`, or nothing is held). |
+| `HOLD` | The reason is `read_failed`, `timeline_unreadable` or `guard_unsettled`: continue the run and record that no release is possible until a later read is clean. The final decision re-reads and decides again. |
+| `SKIP_USER_OVERRIDE` | Settle `skipped` with cause `user_override`; no more draft or ready calls this run; keep working and report `user_override`. |
+| `HALT_PR_NOT_OPEN` | Halt `terminal_halted` with reason `pr_not_open`; report the local commit if one exists. |
+
+### Final release (the only place a ready call is made)
+
+This section is the only place where the skill makes a ready call, and it is entered only on the path
+that would send `clean`: the reviewers are clean or report-only, CI is clean, and the Wave 8a
+`mergeable` re-read is done and not conflicting. Every other end (the round cap, no review response, a
+human halt, a timeout, a halt before the push, a proposed-only run) never reaches it, so the draft
+stays held.
+
+1. **Disposition replies (Wave 8b).** Only when the phase is `held` and the run owns the draft. Every
+   monitored bot finding thread of this run that has no reply gets one: a fixed verified finding cites
+   the fix SHA; a Low or Nit finding gets "not changed: Low/Nit, report-only"; an unverified finding
+   gets "not established: <what was checked>" and never "fixed". Then the thread is resolved, except a
+   verified Medium-or-higher finding that was not fixed, which stays open and counts as a blocking
+   thread. Replies and resolves are idempotent through the replied and resolved ids of the run log.
+   Threads written by people are never findings and never gate; they are listed in the report.
+2. **Evidence.** Build `FinalEvidence` and take one live `--read`. Each fact comes from the run log or
+   the live read at this moment; a fact that cannot be computed stays unknown and holds the release:
+
+   | Fact | Source and rule |
+   |---|---|
+   | `reviews_unanswered` | Per configured stream, 1 when a review was started (an initial trigger, a re-trigger or an observed automatic review) and the latest poll shows no completion attributed after the latest start for the same head; a stream marked absent counts 0 until activity newer than its absent record appears. |
+   | `rereview_pending` | A re-trigger of a pushed cycle for a present reviewer with no later attributed review. |
+   | `threads_blocking` | A verified finding routed to a fix whose thread is not resolved. |
+   | `threads_unanswered` | A bot finding root with no reply (0 after the disposition replies unless a reply failed). |
+   | `pushes_unconfirmed` | A push that was initiated and neither completed nor recorded as aborted or not landed, using the crash-recovery pairing. |
+   | `security_review` | `absent` when Codex is not configured; otherwise the value the probe table (section 8) defines, `unobservable` until then. |
+   | `ci_green_sha` | The head of the CI wait payload, only when it is non-empty, equal to the wait SHA and to the live head, and the payload holds a non-empty check list. |
+   | `ci_vacuous` | True only when the required list and the all-checks list both parsed as empty on the final head. |
+   | `final_head_reviewed`, `unverified_medium_plus_count` | Disclosure only: the head of each reviewer's last attributed review against the live head, and the count of unverified findings of Medium or higher. They never gate. |
+
+3. **Decide** with
+   `final_release_decision(mode=..., ordinal=..., guard=..., read=..., evidence=...)`. It has no round or
+   cap input. Act on the answer:
+
+   | Action | What to do |
+   |---|---|
+   | `RELEASE` | Request `ready` (`purpose` `final`, `watermark`, `deadline`), run `--to ready --expect-head <expected_head>`, settle `confirmed` with cause `final`. `head_matches: false` in the answer means the outcome `head_moved`: go to the Post-ready window. |
+   | `HOLD` | The PR stays a draft and the run ends with the reason named as the blocker (`review_pending`, `rereview_pending`, `threads_blocking`, `threads_unanswered`, `push_unconfirmed`, `head_mismatch`, `auto_merge_armed`, `read_failed`, `timeline_unreadable`, `guard_unsettled`, `ownership_unproven`, `expected_head_unknown`, `ci_green_sha_unknown` or a `<field>_unknown` of a required fact). `redraft_without_progress` ends `terminal_halted` with the PR a draft. |
+   | `SKIP_USER_OVERRIDE` | Settle `skipped` with cause `user_override`; report `user_override`; the run ends with the PR as the person left it. |
+   | `HALT_PR_NOT_OPEN` | Halt `terminal_halted` with reason `pr_not_open`; report the live state. |
+   | `NOOP` | Nothing is held (`finalized`, `off`, `not_held`) or the guard is inert: continue. |
+
+4. **A ready call that fails or cannot be confirmed (D-RETRY).** Settle `failed`. Then run `--read`,
+   `classify_toggles` and, for a dangling request, the resume reconcile. Retry once, with the next
+   `:a<k>` key, only when the live state and the timeline show the call did not apply and
+   `final_release_decision` is run again on fresh evidence and still answers `RELEASE`. An answer of
+   `changed: false` with `isDraft` false counts as confirmed (the first call had landed); how
+   `head_moved` is detected on a retry is the same `head_matches` field of the answer, also on the
+   `changed: false` short-circuit. A second failure ends `terminal_halted` with reason
+   `draft_guard_release_failed`; the report gives the live state and never says clean. By error class:
+   `rate_limited` backs off inside the persisted deadline; `permission` and `auth` halt at once;
+   `unknown` stays unknown.
+5. **Bound.** The ready calls of a run never exceed 1 plus its push count: a second final release needs
+   a non-sync `push_completed` after the last confirmed ready, otherwise the decision answers `HOLD`
+   with reason `redraft_without_progress`.
+
+### Post-ready window (a sub-wait of the skill, not a state)
+
+After a confirmed final ready the skill sets its own `source=post_ready`, a flag beside the CI wait: no
+state-machine edge, no new state, and the machine stays at S2_CLASSIFY until the run sends `clean`. Poll
+at `--poll-interval` until the persisted deadline:
+
+1. One `--read` per poll and `classify_toggles`.
+2. The reviewer poll. In scope: every configured stream whose `ready_starts_review` is `yes` or
+   `unknown`, plus any stream marked absent while draft that shows activity newer than the watermark;
+   that activity counts as a started review and blocks clean until answered.
+3. CI: when a poll of the final head says `polling`, the window waits for it under the same deadline.
+4. New findings from window reviews go through the normal classify and verify steps. Only verified
+   Medium-or-higher findings count as findings; Low, Nit and unverified window threads get their
+   disposition reply and never re-draft.
+5. Compute the outcome with
+   `post_ready_outcome(auto_merge_armed=..., head_moved=..., findings=..., rounds_left=..., pending=...)`
+   (any unknown input gives `pending`). Outcomes that need no waiting (`auto_merge_armed`, `head_moved`,
+   `findings_fixable`, `findings_capped`) end the window at once; `pending` is decided only at the
+   deadline; `clean` needs every in-scope stream answered, CI not `polling`, no findings, no
+   auto-merge and the head equal to `expected_head`.
+6. `clean`: send `clean`. Any other outcome: decide with
+   `post_ready_decision(guard=..., read=..., outcome=...)`:
+
+   | Action | What to do |
+   |---|---|
+   | `ENGAGE` | Reason `post_ready_<outcome>`: request `draft` (`purpose` `post_ready`), run `--to draft`, settle. A failure keeps the re-draft pending and is retried once; after that the report says "ready, not clean". |
+   | `HOLD` | Reason `timeline_unreadable`: retry the read with backoff (5, 10, 20 seconds) inside the persisted deadline; if it stays unreadable the run ends `terminal_halted` with "ready, not clean, not re-drafted: timeline_unreadable" and the live read, never clean. Reason `redraft_failed`: report "ready, not clean". |
+   | `SKIP_USER_OVERRIDE` | The guard stands down; the window continues without any further draft or ready call; report `user_override`. |
+   | `HALT_PR_NOT_OPEN` | Halt `terminal_halted` with reason `pr_not_open`; report the live state. |
+   | `NOOP` | `clean`, `not_final`, `not_owned` or `already_draft`: nothing to re-draft. |
+
+7. After a re-draft, `findings_fixable` re-enters the classify step with the window's findings (the
+   machine never left S2_CLASSIFY) and the run later reaches the Final release again; the other
+   outcomes end the run per section 6.
 
 ## 5. Foreign toggle and unreadable timeline
 
@@ -129,7 +279,8 @@ calls that failed or were never settled) and returns `ok`, `foreign` or `unreada
   engage only a failed or incomplete read halts (reasons `read_failed` and `timeline_unreadable`,
   section 2); events missing from a complete read are not a halt at engage, and the guard goes on to
   engage. At a later checkpoint do not release, report `held (timeline unreadable)` with the clear
-  command, and keep pushing.
+  command, and keep pushing. In the post-ready window an unreadable timeline is retried with backoff
+  inside the deadline, then the run ends `terminal_halted` with the PR ready and not re-drafted.
 
 ## 6. Exit report
 
@@ -138,25 +289,52 @@ The output field `merge_guard` is `guard_status(guard, mode, ordinal)`:
 | Value | Meaning |
 |---|---|
 | `off` | The guard did not act: ordinal below 3, `--merge-guard off`, or the PR was already a draft. |
-| `released` | The guard acted and the PR is ready again (or the guard never had to act). |
+| `released` | The guard marked the PR ready at the final decision, or the guard never had to act. |
 | `held` | The PR is a draft held by this run. Report the reason and the clear command. |
 | `user_override` | Someone else changed the draft state; the guard stood down. |
-| `unavailable` | The guard could not act or prove ownership (engage failure, ownership unproven). |
+| `unavailable` | The guard could not act or prove ownership: engage failure, ownership unproven, or a run with the guard on that never engaged. |
 
 A halt with `terminal_halted` reason `draft_guard_unavailable` reports `unavailable` whatever
-`guard_status` returns: when the engage read failed no request exists, so the folded state is empty
-and `guard_status` alone would say `released`.
-
-Every exit after engage that has no confirmed push and no zero-edit proof leaves the PR draft and
-reports `held`, with the reason and the clear command. That covers a validation failure after engage,
-a halt before the push, a rejected or failed push, a push whose landing is uncertain, a release that
-could not be confirmed, an unreadable timeline and a merged or closed PR. Exits with unpublished or
-uncertain work never release the PR.
+`guard_status` returns. Every exit also does one live `--read` and prints `merge_guard_live` (state,
+draft flag, head and observation time, or `unknown`; a failed read never claims the PR is a draft) beside
+the fold-based `merge_guard`; when the two disagree both are printed, the live one first. The report also
+prints `final_head_reviewed` (`yes`, `no` or `unknown`) and `unverified_medium_plus_count`, with each
+unverified Medium-or-higher thread linked.
+
+Every exit that has not made a confirmed final release leaves the PR draft and reports `held`, with the
+reason and the clear command, and an exit with unpublished or uncertain work never releases the PR. That
+covers a validation failure, a halt before the push, a rejected or failed push, a push whose landing is
+uncertain, a release that could not be confirmed, an unreadable timeline and a merged or closed PR. An
+owned draft is also left a draft by every window outcome except a clean one. A run that ends with the PR
+ready and not clean prints "ready, not clean: <reason>".
+
+| Outcome | `status` | Reason | PR left as |
+|---|---|---|---|
+| Clean after the window | `terminal_clean` | none | Ready |
+| The final decision holds (any `HOLD`) | the status the run already had (`terminal_max_rounds`, `terminal_augment_no_response`, `terminal_timeout` or `terminal_halted`) | the `HOLD` reason is named as the blocker | Draft |
+| Ready call failed twice or unconfirmed | `terminal_halted` | `draft_guard_release_failed` | The live state is reported |
+| `redraft_without_progress` | `terminal_halted` | `redraft_without_progress` | Draft |
+| Window `findings_capped` | `terminal_max_rounds` | none | Draft (re-drafted) |
+| Window `pending` at the deadline | `terminal_timeout` | `post_ready_window_timeout` | Draft (re-drafted) |
+| Window `head_moved` | `terminal_halted` | `pr_head_mismatch` | Draft (re-drafted) |
+| Window `auto_merge_armed` | `terminal_halted` | `auto_merge_armed` | Draft (re-drafted) |
+| Timeline unreadable in the window | `terminal_halted` | `timeline_unreadable` | Ready, not re-drafted, reported |
+| Engage unavailable at create or attach | `terminal_halted` | `draft_guard_unavailable` | As found |
+| PR closed or merged | `terminal_halted` | `pr_not_open` | The live state |
 
 For a fresh `--monitor 2` run that applies fixes and halts before the push, the final report also
 carries the L2 line. Its literal text lives in the output table of `SKILL.md`, which every run loads;
 this ref holds no second copy of it.
 
+**Limits.** The guard has no compare-and-set: the ready call takes no head condition, so a push that
+lands between the read and the call is detected afterwards (`head_matches`), not prevented. A
+same-direction toggle by a person during an uncertain call looks like the run's own. Concurrent guard
+writers on one PR are unsupported. A repository whose workflows skip drafts never reaches a CI proof and
+always holds, so `--merge-guard off` is its supported path. Whether a CI-fix loop is bounded in code is
+unverified: no code applies the shared round gate to CI-fix cycles, and its only documented bound is
+the round-count rule of `refs/ci-poll.md`, which is prose. The guard relies instead on the ready-call
+bound of the Final release section, which holds either way.
+
 ## 7. Resume (loaded from Wave 0 at every ordinal and in both modes)
 
 Wave 0 loads this section on `--resume` and whenever the run log already holds guard events. It also
@@ -174,23 +352,50 @@ Gather the inputs, then decide with
   `landed`, `not_landed` or `ambiguous`.
 - `published`: `held_cycle_published(<run-log events>, guard)`, true when the held cycle's
   `push_completed` is in the log, written normally or synthesized by recovery. It is the only way
-  resume learns that a push completed normally before the crash.
+  resume learns, for an old log, that a push completed normally before the crash.
 - `read`: a live read with the script, or none when it failed.
-- Also pass the held cycle's `target_sha` (from its push record) and this cycle's `applied_edits` as
-  the keyword arguments of the same names: row 4 re-enters `release_decision` and needs the head proof.
+- The inputs no longer include an edit count, a `target_sha` or a cycle id: they only fed the old
+  per-cycle release.
 
 | Row | Action | What to do |
 |---|---|---|
 | 1 | `NOOP` | No guard record: nothing to do. |
 | 2 | `REPORT_HELD` | Ordinal below 3 or `--merge-guard off`, and the phase is not `released` or `disabled`: no mutation, and an unsettled request is left as it is; report `held` with the clear command. |
-| 3 | `RECONCILE` | An unsettled request exists. Reason `resume_reconciled`: the live state matches the request and the transition count is the run's plus one (plus up to one more for each earlier failed mutation that no later settle of the same cycle and direction has resolved: a failed call may have changed the PR before its check failed. A retry that settles `confirmed` resolves it: `changed: true` means the failed call changed nothing, `changed: false` means it landed, and either way the count is exact afterwards. One person's toggle in the same direction as the request cannot be told from the request itself, so it is reconciled as applied), so settle `confirmed` with `changed: true` and cause `resume_reconciled`. Reason `not_applied`: the live state does not match and the transition count is the run's (plus the same allowance), so settle `skipped` with cause `not_applied`; the phase returns to the one before the request and the next cycle engages normally. Reason `ambiguous`: anything else; hold, report, no mutation. |
-| 4 | release | Phase `held` and the push landed (`landed`) or `published` is true: re-enter the Release steps (section 4) with `push_completed` true, then branch on the held cycle's push kind (the cycle id prefix: `fix-<n>` or `ci-<n>`). A `fix` cycle runs the S5a logic of `refs/review-retrigger.md`. A `ci` cycle posts no re-trigger, reply or resolve: it resumes the Wave 8 CI wait from the `wave8_ci_wait` plan of `crash_resume_plan`, re-polling CI on the new head. |
+| 3 | `RECONCILE` | An unsettled request exists. Reason `created_draft_confirmed`: a dangling create-time request whose PR is a draft with no transition since the baseline: settle `confirmed` with `changed: false` and cause `created_draft`. Reason `resume_reconciled`: the live state matches the request and the transition count is the run's plus one (plus up to one more for each earlier failed mutation that no later settle of the same cycle and direction has resolved: a failed call may have changed the PR before its check failed. A retry that settles `confirmed` resolves it: `changed: true` means the failed call changed nothing, `changed: false` means it landed, and either way the count is exact afterwards. One person's toggle in the same direction as the request cannot be told from the request itself, so it is reconciled as applied), so settle `confirmed` with `changed: true` and cause `resume_reconciled`. Reason `not_applied`: the live state does not match and the transition count is the run's (plus the same allowance), so settle `skipped` with cause `not_applied`; the phase returns to the one before the request. Reason `ambiguous`: anything else; hold, report, no mutation. |
+| 3a | `POST_READY_WINDOW` | Reason `finalized_resume`: the phase is `released` after a final release. If the log holds a terminal event the resume is read-only and reports the live state; otherwise re-enter the Post-ready window with the persisted watermark and deadline and recompute the outcome. It makes zero ready calls. |
+| 3b | `POST_READY_WINDOW` | Reason `redraft_resume`: a re-draft of the owned PR is pending. Retry it through `post_ready_decision`; zero ready calls. |
+| 4 | checkpoint | Phase `held` and the push landed (`landed`) or `published` is true (an old log): run the checkpoint of section 4, then branch on the dangling push record's own kind, not on the held cycle id prefix. A `fix` cycle runs the S5a logic of `refs/review-retrigger.md`. A `ci` cycle posts no re-trigger, reply or resolve: it resumes the Wave 8 CI wait from the `wave8_ci_wait` plan of `crash_resume_plan`, re-polling CI on the new head. |
 | 5 | `NOOP` | `not_landed` while held: the re-driven push will run, so keep the PR draft (`held_through_redrive`). |
 | 6 | `HOLD` | `ambiguous`: the remote tip is unknown, so hold (`ambiguous_remote_tip`). |
-| 7 | `RETRY_RELEASE` | A release is pending and the draft is owned: run the Release steps. |
+| 7 | `RETRY_RELEASE` | A release is pending and the draft is owned: re-run `final_release_decision` on fresh evidence first; the ready call is reached only through the Final release section. |
 | 8 | `HOLD` | A release is pending, ownership is not proven and the PR is a live draft: hold (`ownership_unproven`). |
 | 9 | `NOOP` | Nothing to do. |
 
 At ordinal 3 with the guard on, unsettled requests are reconciled first (row 3), so no edit, release or
-re-trigger runs on an unknown state. After resume the usual Engage, Pre-push, Release and Exit report steps apply to the cycles that
-follow.
+re-trigger runs on an unknown state. After resume the usual Engage, Pre-push, Checkpoint, Final release
+and Exit report steps apply to the cycles that follow.
+
+## 8. Probe table and the rules for `unknown`
+
+Whether a comment trigger starts a review on a draft, and whether marking a PR ready starts one, are
+properties of the vendors. They are shipped as `unknown` until the owner's probe replaces the cells; the
+vendor note is documentation, not observed here. A cell is data: changing it is a documentation edit,
+not a code change.
+
+| Stream | draft_trigger | ready_starts_review | Answer signal | Vendor note (documentation, not observed here) |
+|---|---|---|---|---|
+| Augment | unknown | unknown | existing classifier | Automatic review "when a PR comes out of draft"; `auggie review` is a comment trigger. |
+| Codex code review | unknown | unknown | existing classifier | The page states no draft behaviour; `@codex review` is a comment trigger. |
+| Codex security review | unknown | unknown | `security_review`: `unobservable` until a probe defines the signal | `@codex security review` is a comment trigger; the completion signal is unknown. |
+| CI on this repository | not applicable | not applicable | `ci_vacuous` / `ci_green_sha` | Three workflows run on `pull_request` with no draft condition and no `ready_for_review` type (files read, CI not observed). |
+
+- `ready_starts_review: unknown` is treated as `yes`: the post-ready window waits for that stream.
+- `draft_trigger: unknown` posts the initial trigger once. This departs from posting only where the row
+  shows `yes`, because the literal reading would delay every first review by the silence timeout until
+  the probe fills the table, while the extra comment is harmless. `no` posts nothing and holds with the
+  stream named. The cells can be set to `no` before the probe to restore the literal reading.
+- Auto-merge after a conversion to draft is unverified. The rule needs no probe result: an armed
+  auto-merge at the final decision holds, and a newly armed one in the window gives the outcome
+  `auto_merge_armed` and an owned re-draft attempt.
+- Whether a draft reads as non-mergeable on every repository is unverified: a draft is a workflow
+  barrier, not a universal lock.
diff --git a/tests/pr_submit/test_merge_guard_protocol.py b/tests/pr_submit/test_merge_guard_protocol.py
index dea6c5457..14bfe42a0 100644
--- a/tests/pr_submit/test_merge_guard_protocol.py
+++ b/tests/pr_submit/test_merge_guard_protocol.py
@@ -50,13 +50,35 @@ def test_the_ref_exists_and_the_script_it_names_is_a_file():
     assert (SKILL_DIR / "scripts" / "set-draft-state.sh").is_file()
 
 
+def _subsection(heading: str) -> str:
+    """The ``### <heading>`` part of the Checkpoint section, whitespace collapsed."""
+    text = _text()
+    match = re.search(rf"^### {re.escape(heading)}.*$", text, re.M)
+    assert match, f"no subsection starting {heading!r}"
+    end = re.search(r"^##+ ", text[match.end() :], re.M)
+    body = (
+        text[match.start() : match.end() + end.start()]
+        if end
+        else text[match.start() :]
+    )
+    return " ".join(body.split())
+
+
 @pytest.mark.parametrize(
-    "heading", ["Engage", "Pre-push", "Release", "Exit report", "Resume"]
+    "heading",
+    ["Engage", "Pre-push", "Checkpoint", "Exit report", "Resume", "Probe table"],
 )
 def test_the_ref_has_a_section_for_each_step(heading):
     assert _section(heading).strip()
 
 
+@pytest.mark.parametrize(
+    "heading", ["Checkpoint", "Final release", "Post-ready window"]
+)
+def test_the_checkpoint_section_has_a_part_for_each_moment(heading):
+    assert _subsection(heading).strip()
+
+
 def test_the_title_names_the_merge_guard():
     assert "merge guard" in _text().splitlines()[0].lower()
 
@@ -118,11 +140,15 @@ def test_the_cycle_id_is_minted_only_in_the_engage_section():
 # --- the phrases the protocol must state ----------------------------------------
 
 
-def test_engage_names_the_trigger_and_once_per_cycle():
+def test_engage_names_the_ownership_record_at_create_or_attach():
     engage = _section("Engage")
-    assert "Medium-or-higher routed-finding trigger" in engage
-    assert "once per cycle" in engage
-    assert "verified" in engage
+    assert "The guard engages once per run, at the start" in engage
+    assert "(`--draft` at create)" in engage
+    assert "attaches to an existing PR with `--pr <N>`" in engage
+    assert "`purpose` `created_draft`" in engage and "`purpose` `attach`" in engage
+    assert "`original_is_draft` false" in engage
+    assert "Medium-or-higher routed-finding trigger" not in engage
+    assert "a guard held under `run` never rebinds" in engage
 
 
 def test_engage_failure_halts_before_any_edit_with_the_pinned_reason():
@@ -148,15 +174,38 @@ def test_pre_push_halts_on_a_pr_that_is_not_open():
     assert "`disabled`" in pre_push
 
 
-def test_release_runs_after_publication_and_before_reply_resolve_and_retrigger():
-    release = _section("Release")
-    assert "after `push_completed`" in release
-    assert "before any reply, resolve or re-trigger" in release or (
-        "before reply, resolve and the S5a re-trigger" in release
+def test_the_final_release_is_the_only_release_and_runs_after_wave_8b_and_the_ci_wait():
+    text = _text()
+    final = _subsection("Final release")
+    assert "the only place where the skill makes a ready call" in final
+    assert "CI is clean" in final and "`mergeable` re-read" in final
+    assert final.index("Disposition replies (Wave 8b)") < final.index("**Decide**")
+    assert final.index("**Evidence.**") < final.index("**Decide**")
+    assert "Retry once" in final and "`changed: false`" in final
+    assert "`head_matches`" in final
+    assert "The skill never merges and never enables auto-merge." in " ".join(
+        text.split()
     )
-    assert "`no_edits`" in release and "`pushed`" in release
-    assert "Retry once" in release
-    assert "`changed: false`" in release
+    # No other part of the ref runs a ready call: the script line of section 1 and
+    # the Final release part are the only places that spell `--to ready`.
+    raw = text[text.index("### Final release") : text.index("### Post-ready window")]
+    outside = text.replace(raw, "")
+    assert outside.count("--to ready") == 1, "only the section 1 command block"
+    assert "release_decision" not in text.replace("final_release_decision", "")
+    resume = _section("Resume")
+    assert "the ready call is reached only through the Final release section" in resume
+
+
+def test_the_checkpoint_never_releases_and_the_window_is_not_a_state():
+    checkpoint = _subsection("Checkpoint")
+    assert "A checkpoint never marks the PR ready" in checkpoint
+    for site in ("end of Wave 3", "pre-push head guard", "`push_completed`", "CI wait"):
+        assert site in checkpoint, site
+    window = _subsection("Post-ready window")
+    assert "no state-machine edge, no new state" in window
+    assert "S2_CLASSIFY" in window
+    assert "(5, 10, 20 seconds)" in window
+    assert "ready, not clean, not re-drafted: timeline_unreadable" in window
 
 
 def test_resume_runs_below_ordinal_3_and_with_the_flag_off_and_uses_published():
@@ -184,15 +233,20 @@ def test_every_core_function_the_ref_names_exists_in_the_module():
     text = _text()
     names = set(
         re.findall(
-            r"\b(engage_decision|release_decision|resume_decision|classify_toggles|"
-            r"guard_status|fix_cycle_id|next_cycle_number|pending_requests|"
-            r"held_cycle_published|fold_draft_guard)\b",
+            r"\b(engage_decision|checkpoint_decision|final_release_decision|"
+            r"post_ready_outcome|post_ready_decision|resume_decision|"
+            r"classify_toggles|guard_status|fix_cycle_id|next_cycle_number|"
+            r"pending_requests|held_cycle_published|fold_draft_guard|"
+            r"release_decision)\b",
             text,
         )
     )
     assert names >= {
         "engage_decision",
-        "release_decision",
+        "checkpoint_decision",
+        "final_release_decision",
+        "post_ready_outcome",
+        "post_ready_decision",
         "resume_decision",
         "classify_toggles",
         "guard_status",
@@ -201,6 +255,8 @@ def test_every_core_function_the_ref_names_exists_in_the_module():
         "pending_requests",
         "held_cycle_published",
     }
+    # The old per-cycle release is not part of the whole-run contract.
+    assert "release_decision" not in names
     for name in names:
         assert callable(getattr(mg, name)), name
 
@@ -223,16 +279,34 @@ def test_every_reason_the_ref_names_is_returned_by_the_module():
         "read_failed",
         "timeline_unreadable",
         "head_mismatch",
-        "push_not_completed",
-        "no_edits",
-        "pushed",
         "held_through_redrive",
         "ambiguous_remote_tip",
         "ownership_unproven",
         "resume_reconciled",
+        "created_draft_confirmed",
         "not_applied",
         "already_draft",
+        "already_held",
         "user_override",
+        "guard_unsettled",
+        "held_ok",
+        "finalized",
+        "not_held",
+        "auto_merge_armed",
+        "expected_head_unknown",
+        "ci_green_sha_unknown",
+        "push_unconfirmed",
+        "redraft_without_progress",
+        "review_pending",
+        "rereview_pending",
+        "threads_blocking",
+        "threads_unanswered",
+        "finalized_resume",
+        "redraft_resume",
+        "redraft_failed",
+        "not_final",
+        "not_owned",
+        "cycle_rebound",
     ):
         assert f'"{reason}"' in source, reason
         assert f"`{reason}`" in _text() or reason in _text(), reason
@@ -248,7 +322,15 @@ def test_the_ref_lists_every_guard_status_value():
 
 
 @pytest.mark.parametrize(
-    "name", ["engage_decision", "release_decision", "resume_decision"]
+    "name",
+    [
+        "engage_decision",
+        "checkpoint_decision",
+        "final_release_decision",
+        "post_ready_outcome",
+        "post_ready_decision",
+        "resume_decision",
+    ],
 )
 def test_the_calls_are_written_with_keyword_arguments_that_match_the_signature(name):
     """The decision functions take keyword arguments only, so a call written
@@ -803,7 +885,8 @@ def test_resume_row_4_sends_a_ci_cycle_to_the_ci_wait_and_not_to_the_re_trigger(
         if line.startswith("| 4 |")
     )
     row = " ".join(row.split())
-    assert "branch on the held cycle's push kind" in row
+    assert "branch on the dangling push record's own kind" in row
+    assert "not on the held cycle id prefix" in row
     assert "A `fix` cycle runs the S5a logic of `refs/review-retrigger.md`" in row
     assert "A `ci` cycle posts no re-trigger, reply or resolve" in row
     assert "`wave8_ci_wait` plan of `crash_resume_plan`" in row
@@ -828,7 +911,7 @@ def test_resume_row_4_sends_a_ci_cycle_to_the_ci_wait_and_not_to_the_re_trigger(
 def _command_section_free_resume() -> str:
     text = _text()
     start = text.index("## 7. Resume")
-    return text[start:]
+    return text[start : text.index("## 8. Probe table")]
 
 
 def test_resume_row_3_states_the_allowance_for_earlier_failed_mutations():
@@ -847,9 +930,115 @@ def test_the_engage_table_names_the_rebind_action_and_the_fold_wording():
     assert "| `REBIND` |" in engage and "`cycle_rebound`" in engage
     assert "the held guard follows the new cycle" in engage
     assert guard_module.GuardAction.REBIND.name == "REBIND"
+    resume_lines = _command_section_free_resume().splitlines()
     row = " ".join(
-        next(line for line in _text().splitlines() if line.startswith("| 3 |")).split()
+        next(
+            line for line in resume_lines if line.startswith("| 3 | `RECONCILE` |")
+        ).split()
     )
     assert "no later settle of the same cycle and direction has resolved" in row
     assert "`changed: false` means it landed" in row
     assert "cannot be told from the request itself" in row
+
+
+# --- the whole-run sections (found by the design of issue 1047) ---------------------
+
+
+def test_the_resume_table_has_the_post_ready_rows_and_the_created_draft_reason():
+    resume = _command_section_free_resume().splitlines()
+    rows = {
+        line.split("|")[1].strip(): " ".join(line.split())
+        for line in resume
+        if line.startswith("| ")
+    }
+    assert list(rows)[1:] == ["1", "2", "3", "3a", "3b", "4", "5", "6", "7", "8", "9"]
+    assert "`POST_READY_WINDOW` | Reason `finalized_resume`" in rows["3a"]
+    assert "It makes zero ready calls" in rows["3a"]
+    assert "persisted watermark and deadline" in rows["3a"]
+    assert "`POST_READY_WINDOW` | Reason `redraft_resume`" in rows["3b"]
+    assert "zero ready calls" in rows["3b"]
+    assert "created_draft_confirmed" in rows["3"]
+    assert "re-run `final_release_decision` on fresh evidence" in rows["7"]
+    assert mg.GuardAction.POST_READY_WINDOW.name == "POST_READY_WINDOW"
+
+
+def _probe_rows() -> dict[str, list[str]]:
+    section = _text().split("## 8. Probe table")[1]
+    rows = {}
+    for line in section.splitlines():
+        if (
+            line.startswith("| ")
+            and not line.startswith("| Stream")
+            and "---" not in line
+        ):
+            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
+            rows[cells[0]] = cells[1:]
+    return rows
+
+
+def test_the_probe_table_ships_unknown_for_every_reviewer_cell_and_na_for_ci():
+    rows = _probe_rows()
+    assert list(rows) == [
+        "Augment",
+        "Codex code review",
+        "Codex security review",
+        "CI on this repository",
+    ]
+    for stream in ("Augment", "Codex code review", "Codex security review"):
+        assert rows[stream][0] == "unknown" and rows[stream][1] == "unknown", stream
+    assert rows["CI on this repository"][:2] == ["not applicable", "not applicable"]
+    assert "Vendor note (documentation, not observed here)" in _section("Probe table")
+    assert (
+        "`@codex security review` is a comment trigger"
+        in rows["Codex security review"][-1]
+    )
+
+
+def test_the_rules_for_unknown_are_stated():
+    probe = _section("Probe table")
+    assert "`ready_starts_review: unknown` is treated as `yes`" in probe
+    assert "`draft_trigger: unknown` posts the initial trigger once" in probe
+    assert "`no` posts nothing and holds with the stream named" in probe
+    assert "Auto-merge after a conversion to draft is unverified" in probe
+    assert "a draft is a workflow barrier, not a universal lock" in probe
+
+
+def test_the_limits_state_the_ci_fix_bound_result_and_name_no_artifact_path():
+    report = _section("Exit report")
+    assert "no compare-and-set" in report
+    assert "same-direction toggle" in report
+    assert "Concurrent guard writers on one PR are unsupported" in report
+    assert "`--merge-guard off` is its supported path" in report
+    sentence = next(s for s in re.split(r"(?<=\.)\s", report) if "CI-fix loop" in s)
+    assert "unverified" in sentence
+    assert "artifacts" not in report and "ci-fix-bound" not in report
+
+
+def test_the_ownership_and_ready_requests_carry_their_new_fields():
+    events = _section("The five steps")
+    for field in ("`purpose`", "`expected_head`", "`watermark`", "`deadline`"):
+        assert field in events, field
+    assert "the D-RETRY retry included" in events
+    assert "`purpose` `final`" in events
+    assert "`draft:a1`" in events and "`draft:a2`" in events
+    for field in ("`error_class`", "`detail`", "`head_matches`", "--expect-head"):
+        assert field in events or field in _text(), field
+
+
+def test_the_evidence_table_covers_every_final_evidence_field():
+    final = _subsection("Final release")
+    for field in (
+        "reviews_unanswered",
+        "rereview_pending",
+        "threads_blocking",
+        "threads_unanswered",
+        "pushes_unconfirmed",
+        "security_review",
+        "ci_green_sha",
+        "ci_vacuous",
+        "final_head_reviewed",
+        "unverified_medium_plus_count",
+    ):
+        assert f"`{field}`" in final, field
+        assert field in mg.FinalEvidence.__dataclass_fields__, field
+    assert "Disclosure only" in final

Codegraph context
index_state: fresh  checked_at: 2026-12-12T01:42:30Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047  projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1047
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (not in the diff), codegraph rows are leads confirmed by Grep:
- refs/merge-guard.md (rewritten): loaded by SKILL.md (Wave 0 hook line and wave bullets, rewritten in Task 9), named by refs/review-retrigger.md, refs/loop-guard.md, refs/state-machine.md and the command file (Task 10), pinned by tests/pr_submit/test_merge_guard_protocol.py (in the diff) and keyed in tests/skills/test_worker_contract.py (one key unchanged: `gh pr ready <N> --repo "$REPO"`).
- The SKILL.md pin tests in test_merge_guard_protocol.py (Wave 0 bullet, flag row, wave bullets, command and user-guide tests) are NOT changed here and still pass against the old SKILL.md; Tasks 9 and 10 update them with their text.
- Only the tests named in the brief were changed; test names that were replaced: test_engage_names_the_trigger_and_once_per_cycle, test_release_runs_after_publication_and_before_reply_resolve_and_retrigger.
- Not reached by Task 8 on purpose: SKILL.md (Task 9), other refs, command file and user guides (Task 10), release_decision removal (Task 11).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-tests.log
index 6191bd6c7..b7fe7084a 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-tests.log
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t8-tests.log
@@ -2,6 +2,5 @@
 ........................................................................ [ 98%]
 ..............................................                           [100%]
 
-================== 3763 passed, 1 skipped in 75.30s (0:01:15) ==================
-
-====================== 3 passed, 1230 deselected in 1.48s ======================
+================== 3763 passed, 1 skipped in 71.17s (0:01:11) ==================
+====================== 3 passed, 1230 deselected in 0.54s ======================
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
index c026bde5f..a60fe7dec 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
@@ -140,8 +140,9 @@ gh pr ready <N> --repo "$REPO"
 ```
 
 **Initial review triggers (Wave 1, right after the poll baseline is captured).** For every configured
-reviewer stream whose probe row `draft_trigger` is not `no` (section 8), choose the streams with
-`pending_retriggers(<run-log events>, "run", <configured>)`, post the stream's trigger phrase with
+reviewer stream whose probe row `draft_trigger` is not `no` (section 8) and that has no
+`rereview_requested` event of cycle `run` yet in the run log (the same pairing the S5a re-trigger of
+`refs/review-retrigger.md` uses), post the stream's trigger phrase with
 `scripts/retrigger-review.sh`, and right after each successful post append `rereview_requested` with
 `cycle_id` `run`. Posting is post, then append: a crash between the two can post one trigger twice;
 exactly-once is not promised. A recorded trigger of cycle `run` is not posted again on a second pass.
@@ -330,8 +331,9 @@ lands between the read and the call is detected afterwards (`head_matches`), not
 same-direction toggle by a person during an uncertain call looks like the run's own. Concurrent guard
 writers on one PR are unsupported. A repository whose workflows skip drafts never reaches a CI proof and
 always holds, so `--merge-guard off` is its supported path. Whether a CI-fix loop is bounded in code is
-unverified: no code applies the shared round gate to CI-fix cycles, and the documented bound is the
-ready-call bound of the Final release section, which holds either way.
+unverified: no code applies the shared round gate to CI-fix cycles, and its only documented bound is
+the round-count rule of `refs/ci-poll.md`, which is prose. The guard relies instead on the ready-call
+bound of the Final release section, which holds either way.
 
 ## 7. Resume (loaded from Wave 0 at every ordinal and in both modes)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:142-144 anchor="it names only core functions that exist in `merge_guard.py`" chk=n,n,n,y family=ref-names-non-guard-function fix=drop the pending_retriggers name from the Initial review triggers paragraph or reword it first=A1 origin=new covers="it names only core functions that exist in `merge_guard.py`": the Initial review triggers paragraph names pending_retriggers, which is defined in reviewers.py, not merge_guard.py
Saved-probe re-check hit locations (may be empty): (empty)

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
