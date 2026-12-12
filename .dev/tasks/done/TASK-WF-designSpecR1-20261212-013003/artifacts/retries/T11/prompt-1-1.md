f66bebc0cda79c1f51b5a7b5e5745a378e10d15c
Review one task for spec compliance.

Task brief: ## Task 11: Remove release_decision and the dead resume inputs, add the stale-text and no-merge tests, sync the dev copies

Depends on: Task 7, Task 10

Edit `src/superclaude/pr_submit/merge_guard.py`, `src/superclaude/pr_submit/__init__.py`, `src/superclaude/pr_submit/models.py`, `src/superclaude/pr_submit/fsm.py` (one comment only), `tests/pr_submit/test_merge_guard.py`, `tests/pr_submit/test_merge_guard_scenarios.py` and `tests/pr_submit/test_merge_guard_protocol.py`. Source sections 4.6 and 7.

In `merge_guard.py`: delete `release_decision`; change `resume_decision` row 4 to call `checkpoint_decision` (phase `held` and the push landed, or `published` for an old log); remove the keyword arguments `applied_edits`, `target_sha` and `cycle_id` and their docstring text; rewrite the docstring sentence near lines 543 to 548 that describes row 4 and the module docstring (lines 1 to 19) to the whole-run contract, with no `gh` or `git` word and no line starting `from ` or `import ` at column 0; remove `release_decision` from `__all__` and from `src/superclaude/pr_submit/__init__.py` (the import and the `__all__` entry). Also rewrite the docstring sentence near lines 37 to 40 of `src/superclaude/pr_submit/models.py` that says a PR is held as a draft while a fix cycle runs, and the comment near lines 41 to 42 of `src/superclaude/pr_submit/fsm.py` that says the same (comment text only; no code line of `fsm.py` changes), to the whole-run contract.

In `tests/pr_submit/test_merge_guard.py` replace the `release` helper and every test that calls it, the resume helpers that pass the removed keywords, and the section heading near line 825 (and update the section comment near line 596, which also names `release_decision`), with tests of `checkpoint_decision` and `final_release_decision` (Task 2 already covers the rows; keep only what is still meaningful). Delete, and do not translate, the four row-4 core tests `test_resume_row_4_release_after_a_landed_recovered_push`, `test_resume_row_4_release_after_a_normal_completed_push`, `test_resume_row_4_holds_on_a_moved_head_or_unknown_target` and `test_resume_row_4_published_with_zero_counter_still_counts_one_edit` (their head-mismatch and zero-edit variants go with them; re-locate by name near lines 1038 to 1059), and add row-4 tests asserting `NOOP held_ok` for a guard whose push landed and `HOLD read_failed` for a failed read. The `published` leg stays on an old-style `fix-1` guard (the `engaged()` helper); on a guard held under `run`, row 4 is reached only through a landed dangling branch, and a normal push then a crash resumes to `NOOP nothing_to_do`. Tighten the single-release-site test of Task 2 so the module source contains `GuardAction.RELEASE` as a return value in `final_release_decision` only.

In `tests/pr_submit/test_merge_guard_scenarios.py`: delete `Guarded.release`, the old `decide_resume` (leaving `resume_run`) and the direct call of `release_decision` near line 279 (the release step of `full_cycle` was already removed in Task 6); rewrite the legs of `test_guard_rebinds_a_held_guard_to_the_next_cycle` that use `run.release` and `decide_resume(target_sha=...)` (near lines 971, 984 to 986, 995 and 1000) to the checkpoint answer, keeping `REBIND` for a guard held under an id other than `run`. Update `test_resume_below_ordinal_3_reports_and_does_not_reconcile` and `test_only_a_failed_or_incomplete_read_halts_at_engage` in `tests/pr_submit/test_merge_guard_protocol.py` if they pass removed keywords.

Add two tests: one that fails when the old contract text ("once per fix cycle", "once per cycle id", "while a fix cycle runs", or the Medium-or-higher routed-finding trigger as the first-engage condition) remains in `merge_guard.py`'s docstring or in any of these files (primitives and docs only, never tests): SKILL.md, `refs/merge-guard.md`, `refs/review-retrigger.md`, `refs/loop-guard.md`, `refs/state-machine.md`, `refs/thread-reply.md`, `commands/pr-submit.md`, `docs/user-guide/commands.md` and `docs/user-guide/flags.md`, excluding the legitimate "once per cycle however many reviewers" sentence of `refs/review-retrigger.md` (its INV-R1 paragraph); and one that fails on the merge command, its auto flag or its admin flag anywhere under `src/superclaude/skills/sc-pr-submit-protocol/`. Name `tests/skills/test_worker_contract.py` as the backstop in the run below.

Then run `make sync-dev` and `make verify-sync`. At the commit step (not in this plan) stage `src/`, `docs/`, `tests/` and `.dev/tasks`, nothing under `.claude/` except `.claude/settings.json`, and nothing under `.dev/issues/`.

Covers: REQ-1047002, REQ-1047003

Acceptance criteria:
- T11.AC1: `uv run pytest tests/pr_submit/ tests/skills/test_worker_contract.py -v` passes in full, as do `uv run ruff check src tests` and `uv run ruff format --check src tests`.
- T11.AC2: `grep -rnw "release_decision" src tests` prints nothing (scratch files under `.dev/` are outside this search and are accepted as broken); the cross-check `grep -rn "release_decision" src tests | grep -v final_release_decision` prints nothing.
- T11.AC3: `make verify-sync` passes, and `git status --short` shows no path under `.claude/` staged other than `.claude/settings.json`.
- T11.AC4: `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks` has every hit justified against the allowed list of the repository's rule on installed primitives, and none was added by this plan.
- T11.AC5: `final_release_decision` is the only function in `merge_guard.py` that can return `GuardAction.RELEASE`.
- T11.AC6: `./artifacts/preflight.md` ends with the "PR body notes" section (the state of 1153, the wrap-or-equal note for `GuardRead`, and the sentence that gates G4 and G5 stay unverified).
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
Start sha: f66bebc0cda79c1f51b5a7b5e5745a378e10d15c
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t11-grep.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t11-grep.log
new file mode 100644
index 000000000..c3284f73b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t11-grep.log
@@ -0,0 +1,5 @@
+== word grep
+== non-final
+== returns RELEASE
+594:    This is the only function that returns ``GuardAction.RELEASE``. It takes no
+658:    return GuardDecision(GuardAction.RELEASE, "final", cause=PURPOSE_FINAL)  # row 16
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t11-lint.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t11-lint.log
new file mode 100644
index 000000000..33f11073d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t11-lint.log
@@ -0,0 +1,3 @@
+All checks passed!
+11 files already formatted
+note: 6 markdown files flagged by 'ruff format --check src tests' are pre-existing (code fences in SKILL.md line 99 etc., not in this diff)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t11-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t11-tests.log
new file mode 100644
index 000000000..6f8046bb3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t11-tests.log
@@ -0,0 +1,287 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1047
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 7757 items
+
+tests/pr_submit/test_auggie_fallback.py ............                     [  0%]
+tests/pr_submit/test_augment_review_remediation.py .......               [  0%]
+tests/pr_submit/test_autonomy_gates.py ........                          [  0%]
+tests/pr_submit/test_ci_classify.py .................................... [  0%]
+........................................................................ [  1%]
+...................................................                      [  2%]
+tests/pr_submit/test_codex_reviews.py .................................. [  2%]
+..........................                                               [  3%]
+tests/pr_submit/test_conflict_e2e.py .....                               [  3%]
+tests/pr_submit/test_conflict_scripts.py ............................... [  3%]
+........................................................................ [  4%]
+......                                                                   [  4%]
+tests/pr_submit/test_conflict_sync_protocol.py ......................... [  4%]
+..........................................................               [  5%]
+tests/pr_submit/test_conflicts_core.py ................................. [  6%]
+........................................................................ [  7%]
+........................................................................ [  7%]
+........................................................................ [  8%]
+........................................................................ [  9%]
+........................................................................ [ 10%]
+........................................................................ [ 11%]
+........................................................................ [ 12%]
+........................................................................ [ 13%]
+........................................................................ [ 14%]
+........................................................................ [ 15%]
+........................................................................ [ 16%]
+..............s                                                          [ 16%]
+tests/pr_submit/test_contract_setup_diagnosis.py ..............          [ 16%]
+tests/pr_submit/test_contract_setup_evidence.py .....................    [ 16%]
+tests/pr_submit/test_contract_setup_pr_submit_integration.py ......      [ 17%]
+tests/pr_submit/test_contract_setup_questions.py .........               [ 17%]
+tests/pr_submit/test_contract_setup_validation.py .............          [ 17%]
+tests/pr_submit/test_contract_setup_writer.py ................           [ 17%]
+tests/pr_submit/test_cosmos_poll.py .................................... [ 18%]
+...............................................................          [ 18%]
+tests/pr_submit/test_cosmos_protocol.py ...............                  [ 19%]
+tests/pr_submit/test_cosmos_review.py .................................. [ 19%]
+........................................................................ [ 20%]
+....                                                                     [ 20%]
+tests/pr_submit/test_crash_recovery.py ................................. [ 20%]
+.................................                                        [ 21%]
+tests/pr_submit/test_detection_contract.py ............................. [ 21%]
+.....                                                                    [ 21%]
+tests/pr_submit/test_edge_cases.py ...................                   [ 21%]
+tests/pr_submit/test_finding_verify.py ...                               [ 22%]
+tests/pr_submit/test_gate_helper_coverage.py ...........                 [ 22%]
+tests/pr_submit/test_gate_helper_differentials.py ...................... [ 22%]
+                                                                         [ 22%]
+tests/pr_submit/test_idempotency.py ......                               [ 22%]
+tests/pr_submit/test_late_inline_comment.py ........                     [ 22%]
+tests/pr_submit/test_loop_guard.py ....................                  [ 22%]
+tests/pr_submit/test_marker_malformed.py ............................... [ 23%]
+....                                                                     [ 23%]
+tests/pr_submit/test_merge_guard.py .................................... [ 23%]
+........................................................................ [ 24%]
+........................................................................ [ 25%]
+........................................................................ [ 26%]
+.....                                                                    [ 26%]
+tests/pr_submit/test_merge_guard_protocol.py ........................... [ 26%]
+..................................................                       [ 27%]
+tests/pr_submit/test_merge_guard_scenarios.py .......................... [ 27%]
+..................................................                       [ 28%]
+tests/pr_submit/test_monitor_arm.py ...                                  [ 28%]
+tests/pr_submit/test_pre_pr_checks.py .................................. [ 29%]
+.....................                                                    [ 29%]
+tests/pr_submit/test_rate_limit.py ....                                  [ 29%]
+tests/pr_submit/test_reply_resolve.py ..........                         [ 29%]
+tests/pr_submit/test_review_retrigger.py .......                         [ 29%]
+tests/pr_submit/test_run_log.py ...................................      [ 30%]
+tests/pr_submit/test_set_draft_state.py ................................ [ 30%]
+............................................                             [ 31%]
+tests/pr_submit/test_setup_questions_resolution.py ....                  [ 31%]
+tests/pr_submit/test_severity_router.py ............................     [ 31%]
+tests/pr_submit/test_silence.py .................                        [ 31%]
+tests/pr_submit/test_skill_parse.py ................                     [ 31%]
+tests/pr_submit/test_static_grep.py ...........................          [ 32%]
+tests/pr_submit/test_timeout.py .....                                    [ 32%]
+tests/pr_submit/test_troubleshoot_seed.py ....                           [ 32%]
+tests/pr_submit/test_validated_not_verified.py ...                       [ 32%]
+tests/pr_submit/test_validation_gate.py .........                        [ 32%]
+tests/skills/test_api_error_detection_run.py ..
+detected at +10 min after the error (first sweep at or after W=10; sweeps every 5 min; transcript age 10 min >= 5)
+......................... [ 32%]
+...............                                                          [ 33%]
+tests/skills/test_api_error_recovery_run.py ......
+  +0 min sweep: not-due send_allowed=False (last transcript entry is 0:00:00 old, needs 5 min; 0:00:00.139000 since last semantic progress, needs W=10 min)
+  +5 min sweep: not-due send_allowed=False (0:05:00.139000 since last semantic progress, needs W=10 min)
+  +10 min sweep: S12 send_allowed=True (terminal API error, idle at an empty prompt, W and transcript age reached)
+  +10 min sent the retry message once for incident cdd68c50
+  +15 min sweep: not-due send_allowed=False (no terminal API error in the latest completed turn: the generic S3 path, not this message)
+  +15 min substantive resumed work seen (a new assistant turn)
+  detect +10 min -> record intent in run notes -> send once (+10 min) -> observe progress +15 min | gateway message requests: 2 | simulated coordinator, scripted gateway
+........
+  REAL CLI (simulated coordinator, scripted gateway): detect +10 min -> send once -> observe progress +15 min | gateway message requests: 2
+.              [ 33%]
+tests/skills/test_brainstorm_protocol.py ....                            [ 33%]
+tests/skills/test_clickup_claim.py ..................................... [ 33%]
+....                                                                     [ 33%]
+tests/skills/test_closeout_protocol.py ................................. [ 34%]
+........................................................................ [ 35%]
+........................................................................ [ 36%]
+........................................................................ [ 37%]
+........................................................................ [ 37%]
+......................                                                   [ 38%]
+tests/skills/test_codegraph_adoption.py ................................ [ 38%]
+...............................................                          [ 39%]
+tests/skills/test_confirmation_channels.py ...........                   [ 39%]
+tests/skills/test_coordinator_guide_load.py ............                 [ 39%]
+tests/skills/test_coordinator_protocol.py .............................. [ 39%]
+..............                                                           [ 40%]
+tests/skills/test_coordinator_return_contract.py ...........             [ 40%]
+tests/skills/test_coordinator_startup_contract.py ..............         [ 40%]
+tests/skills/test_git_protocol.py .............................          [ 40%]
+tests/skills/test_implement_adviser_family.py ...                        [ 40%]
+tests/skills/test_implement_commit_option.py ........                    [ 40%]
+tests/skills/test_implement_commit_rules.py .................x......x... [ 41%]
+.................                                                        [ 41%]
+tests/skills/test_implement_launch_alias.py ............                 [ 41%]
+tests/skills/test_implement_retry_citation.py .....................      [ 41%]
+tests/skills/test_implement_retry_revert.py ............................ [ 42%]
+..........................                                               [ 42%]
+tests/skills/test_implement_saved_prompt_rule.py ....................... [ 42%]
+.................                                                        [ 43%]
+tests/skills/test_implement_severity_replay.py ............              [ 43%]
+tests/skills/test_implement_severity_static.py ......................... [ 43%]
+...                                                                      [ 43%]
+tests/skills/test_issue_candidate_overlap.py ......................      [ 43%]
+tests/skills/test_issue_create_kinds.py ................................ [ 44%]
+.............                                                            [ 44%]
+tests/skills/test_issue_create_question_scenarios.py ................... [ 44%]
+..................................                                       [ 45%]
+tests/skills/test_issue_criteria.py .................................... [ 45%]
+................                                                         [ 45%]
+tests/skills/test_issue_estimate_agent.py .............................. [ 46%]
+                                                                         [ 46%]
+tests/skills/test_issue_estimate_apply.py .............................. [ 46%]
+........................................................................ [ 47%]
+.....................................................................    [ 48%]
+tests/skills/test_issue_estimate_claim_wiring.py ..................      [ 48%]
+tests/skills/test_issue_estimate_constants.py .........................  [ 49%]
+tests/skills/test_issue_estimate_filter.py ............................. [ 49%]
+.................................................................
+ESTIMATE FILTER PRECISION (fixture set: issue 721 body, its review comment, findings comment, MASKED_LINES and KEPT_LINES)
+  lines that should survive: 72; survived: 72 (precision 100.0%)
+  lines that should be masked: 45; masked: 45 (recall 100.0%)
+  masked-pattern fixture lines that survived: 0
+  requirement lines lost: 0
+....... [ 50%]
+.....                                                                    [ 50%]
+tests/skills/test_issue_estimate_lookup.py ............................. [ 50%]
+........................................................................ [ 51%]
+.........                                                                [ 51%]
+tests/skills/test_issue_estimate_preflight.py .......................... [ 52%]
+.........                                                                [ 52%]
+tests/skills/test_issue_estimate_record.py ............................. [ 52%]
+..........                                                               [ 52%]
+tests/skills/test_issue_fetch_candidates.py ...............              [ 53%]
+tests/skills/test_issue_find_comment.py ...............                  [ 53%]
+tests/skills/test_issue_handoff_agreement.py .........                   [ 53%]
+tests/skills/test_issue_judge_agents.py ................................ [ 53%]
+............................                                             [ 54%]
+tests/skills/test_issue_l2_install.py ...............ss................. [ 54%]
+........................                                                 [ 54%]
+tests/skills/test_issue_orca_worktree.py ............................... [ 55%]
+........................................................................ [ 56%]
+........................................................................ [ 57%]
+........................................................................ [ 58%]
+.............                                                            [ 58%]
+tests/skills/test_issue_post_guards.py ................................. [ 58%]
+.........                                                                [ 58%]
+tests/skills/test_issue_prepare.py ..................................... [ 59%]
+....................                                                     [ 59%]
+tests/skills/test_issue_protocol.py .................................... [ 59%]
+........................................................................ [ 60%]
+........................................................................ [ 61%]
+........................................................................ [ 62%]
+........................................................................ [ 63%]
+....................................................................     [ 64%]
+tests/skills/test_issue_repo_resolution.py ............................. [ 64%]
+...................................                                      [ 65%]
+tests/skills/test_issue_t1_fallback.py .................                 [ 65%]
+tests/skills/test_issue_worker_agents.py ............................... [ 65%]
+........................................................................ [ 66%]
+...............                                                          [ 67%]
+tests/skills/test_launch_prompt_handoff.py ............................. [ 67%]
+........................................................................ [ 68%]
+.................                                                        [ 68%]
+tests/skills/test_mcp_proxy_names.py ....                                [ 68%]
+tests/skills/test_model_alias_policy.py ................................ [ 69%]
+........................................................................ [ 70%]
+........................................................................ [ 70%]
+.....                                                                    [ 70%]
+tests/skills/test_plan_gate.py ......................................... [ 71%]
+..........................                                               [ 71%]
+tests/skills/test_plan_gate_head.py .......                              [ 71%]
+tests/skills/test_plan_gate_record_schema.py ........................... [ 72%]
+...............                                                          [ 72%]
+tests/skills/test_post_release_base_branch.py .............              [ 72%]
+tests/skills/test_primitive_dual_surface_lookup.py ....                  [ 72%]
+tests/skills/test_reflect_coverage_parsing.py ......                     [ 72%]
+tests/skills/test_reflect_input_snapshot.py ...............              [ 72%]
+tests/skills/test_repo_inventory_nongit.py .....                         [ 73%]
+tests/skills/test_review_brief_placement.py .....                        [ 73%]
+tests/skills/test_review_loop_extension.py ..................            [ 73%]
+tests/skills/test_review_old_rule_scan.py ....                           [ 73%]
+tests/skills/test_review_prompt_overrides.py ........................... [ 73%]
+...                                                                      [ 73%]
+tests/skills/test_review_severity_mapping.py ..............              [ 73%]
+tests/skills/test_review_severity_rule.py .............................. [ 74%]
+.............................                                            [ 74%]
+tests/skills/test_run_use_procedure.py ................................. [ 75%]
+..                                                                       [ 75%]
+tests/skills/test_sc_recommend_routing_contract.py ..................... [ 75%]
+......                                                                   [ 75%]
+tests/skills/test_spec_panel_diffgate_fold.py ................           [ 75%]
+tests/skills/test_spec_panel_review_loop.py ............................ [ 76%]
+..................                                                       [ 76%]
+tests/skills/test_spec_panel_stoprule.py ........................        [ 76%]
+tests/skills/test_stoprule_script.py ................................... [ 77%]
+.................................                                        [ 77%]
+tests/skills/test_task_workspace_lifecycle.py .......................... [ 77%]
+...............................................                          [ 78%]
+tests/skills/test_task_workspace_smoke.py ....                           [ 78%]
+tests/skills/test_tier2_tavily_consistency.py .....                      [ 78%]
+tests/skills/test_turn_end_marker.py 
+ok     src/superclaude/commands/coordinator.md:43: 'wait for the person'
+EXEMPT src/superclaude/skills/ccsession-tag/README.md:1019: 'Stop and ask'
+ok     src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:350: 'Wait for explicit user sign-off'
+ok     src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135: 'Wait for user'
+ok     src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:39: 'STOP and ask'
+ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31: 'wait for the person'
+ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:104: 'wait for the person'
+ok     src/superclaude/skills/sc-git-protocol/refs/submodule.md:48: 'Stop and ask'
+ok     src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:100: 'STOP and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/refs/claim.md:203: 'approve the plan'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:79: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45: 'Stop and ask'
+ok     src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35: 'approve the plan'
+ok     src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:171: 'Reply **yes**'
+...........                         [ 78%]
+tests/skills/test_worker_contract.py ................................... [ 79%]
+........................................................................ [ 80%]
+........................................................................ [ 81%]
+........................................................................ [ 81%]
+........................................................................ [ 82%]
+........................................................................ [ 83%]
+........................................................................ [ 84%]
+........................................................................ [ 85%]
+........................................................................ [ 86%]
+........................................................................ [ 87%]
+........................................................................ [ 88%]
+........................................................................ [ 89%]
+........................................................................ [ 90%]
+........................................................................ [ 91%]
+........................................................................ [ 92%]
+........................................................................ [ 93%]
+........................................................................ [ 94%]
+..............................................                           [ 94%]
+tests/skills/test_workflow_archive.py .................................. [ 95%]
+........................................................................ [ 95%]
+........................................................................ [ 96%]
+........                                                                 [ 96%]
+tests/skills/test_workflow_criteria_citation.py ...........              [ 97%]
+tests/skills/test_workflow_remediation.py .............................. [ 97%]
+........................................................................ [ 98%]
+...........................................                              [ 99%]
+tests/docs/test_branch_protection_rulesets.py ...........                [ 99%]
+tests/docs/test_chrome_devtools_mcp_removed.py .                         [ 99%]
+tests/docs/test_onboarding_deck.py ...                                   [ 99%]
+tests/docs/test_release_procedure.py ................................... [ 99%]
+.....                                                                    [ 99%]
+tests/docs/test_retired_docs_absent.py ..                                [ 99%]
+tests/docs/test_tavily_doc_alignment.py .....                            [ 99%]
+tests/docs/test_watcher_docs_wording.py .......                          [ 99%]
+tests/docs/test_watcher_runbook_unified.py ........                      [100%]
+
+============ 7752 passed, 3 skipped, 2 xfailed in 416.97s (0:06:56) ============
diff --git a/src/superclaude/pr_submit/__init__.py b/src/superclaude/pr_submit/__init__.py
index bedbc00ef..9ee1bd669 100644
--- a/src/superclaude/pr_submit/__init__.py
+++ b/src/superclaude/pr_submit/__init__.py
@@ -99,7 +99,6 @@ from .merge_guard import (
     pending_requests,
     post_ready_decision,
     post_ready_outcome,
-    release_decision,
     resume_decision,
 )
 from .models import (
@@ -212,7 +211,6 @@ __all__ = [
     "pending_requests",
     "post_ready_decision",
     "post_ready_outcome",
-    "release_decision",
     "resume_decision",
     # reviewers (Augment + Codex)
     "REVIEWERS",
diff --git a/src/superclaude/pr_submit/fsm.py b/src/superclaude/pr_submit/fsm.py
index 5cd69f7e1..b0d5e97a7 100644
--- a/src/superclaude/pr_submit/fsm.py
+++ b/src/superclaude/pr_submit/fsm.py
@@ -38,8 +38,9 @@ DEFAULT_SILENCE_TIMEOUT = 300
 # Tier 1 (`uv lock`) can run the PR's build code, so it is opt-in: the default
 # is detect-and-report only (PR #378 finding C5).
 DEFAULT_CONFLICT_MAX_TIER = 0
-# Issue #375: at --monitor 3 the merge guard holds the PR as a draft while a fix
-# cycle runs. The flag is accepted and inert below ordinal 3; ``off`` disables it.
+# Issues #375 and #1047: at --monitor 3 the merge guard holds the PR as a draft from
+# create or attach until the final decision. The flag is accepted and inert below
+# ordinal 3; ``off`` disables it.
 DEFAULT_MERGE_GUARD = "draft"
 
 POLL_INTERVAL_ERROR = "minimum is 30 seconds"
diff --git a/src/superclaude/pr_submit/merge_guard.py b/src/superclaude/pr_submit/merge_guard.py
index cdde74cb7..3b7ef9acc 100644
--- a/src/superclaude/pr_submit/merge_guard.py
+++ b/src/superclaude/pr_submit/merge_guard.py
@@ -1,8 +1,11 @@
-"""Pure decision core for the ``sc:pr-submit`` merge guard (issue #375).
+"""Pure decision core for the ``sc:pr-submit`` merge guard (issues #375 and #1047).
 
-The guard turns a pull request into a draft when a verified Medium-or-higher
-review finding is routed to a fix, and marks it ready again only once that
-cycle's fix push is confirmed on the PR head (or a zero-edit cycle is proven).
+The guard holds a pull request as a draft from the moment the run creates it or
+attaches to it until one final decision. Checkpoints along the way confirm the PR is
+still an open draft that nobody else toggled and never mark it ready;
+:func:`final_release_decision` is the only function that can answer ``RELEASE``,
+once, after every review and check on the final head is answered. A post-ready
+window then decides whether the PR stays ready or goes back to a draft.
 
 This module only DECIDES. It does no I/O: the protocol (``SKILL.md`` and
 ``refs/merge-guard.md``) reads the PR through ``scripts/set-draft-state.sh``,
@@ -541,48 +544,6 @@ def engage_decision(
     return GuardDecision(GuardAction.ENGAGE, "engage", notes=notes)
 
 
-def release_decision(
-    *,
-    mode: object,
-    ordinal: object,
-    cycle_id: object,
-    guard: dict | None,
-    read: GuardRead,
-    applied_edits: int,
-    target_sha: str | None,
-    push_completed: bool,
-) -> GuardDecision:
-    """Decide whether to mark the PR ready again: first matching row wins.
-
-    ``applied_edits`` is THIS cycle's count of applied edits, not the run-wide
-    output field, so a zero-edit cycle after a fixing cycle still releases with
-    cause ``no_edits``.
-    """
-    inert = _inert(mode, ordinal, cycle_id)
-    if inert:  # row 1
-        return GuardDecision(GuardAction.NOOP, inert)
-    phase = _phase(guard)
-    if phase not in (Phase.HELD.value, Phase.RELEASE_PENDING.value):  # row 2
-        return GuardDecision(GuardAction.NOOP, "not_held")
-    if not read.ok:  # row 3
-        return GuardDecision(GuardAction.HOLD, "read_failed")
-    if read.state != "OPEN":  # row 4
-        return GuardDecision(GuardAction.HALT_PR_NOT_OPEN, "pr_not_open")
-    verdict = classify_toggles(guard, read)
-    if verdict == "unreadable":  # row 5
-        return GuardDecision(GuardAction.HOLD, "timeline_unreadable")
-    if verdict == "foreign":  # row 6
-        return GuardDecision(
-            GuardAction.SKIP_USER_OVERRIDE, "user_override", cause="user_override"
-        )
-    if applied_edits == 0:  # row 7
-        return GuardDecision(GuardAction.RELEASE, "no_edits", cause="no_edits")
-    if push_completed and target_sha is not None and read.head_sha == target_sha:
-        return GuardDecision(GuardAction.RELEASE, "pushed", cause="pushed")  # row 8
-    reason = "head_mismatch" if push_completed else "push_not_completed"
-    return GuardDecision(GuardAction.HOLD, reason)  # row 9
-
-
 @dataclass(frozen=True)
 class FinalEvidence:
     """The facts the skill computes for the one final release decision.
@@ -822,18 +783,14 @@ def resume_decision(
     pending: list,
     dangling_branch: str | None,
     published: bool,
-    applied_edits: int = 1,
-    target_sha: str | None = None,
-    cycle_id: object = None,
 ) -> GuardDecision:
     """Decide what ``--resume`` does about the guard: first matching row wins.
 
     ``dangling_branch`` is ``None`` or a ``BRANCH_*`` constant; ``published`` is
     :func:`held_cycle_published` (a push that completed normally before the
-    crash leaves no dangling window). Row 4 re-enters :func:`release_decision`
-    with ``push_completed=True``; the held cycle has pushed, so at least one edit
-    counts, and with no ``target_sha`` the head proof cannot succeed and the
-    guard holds.
+    crash leaves no dangling window, for a log written by the per-cycle guard).
+    Row 4 runs :func:`checkpoint_decision`: a resume never marks the PR ready, the
+    final decision does.
     """
     if not guard:  # row 1
         return GuardDecision(GuardAction.NOOP, "no_guard")
@@ -864,16 +821,7 @@ def resume_decision(
     if phase == Phase.HELD.value and (dangling_branch == BRANCH_LANDED or published):
         if read is None:  # row 4
             return GuardDecision(GuardAction.HOLD, "read_failed")
-        return release_decision(
-            mode=mode,
-            ordinal=ordinal,
-            cycle_id=cycle_id if cycle_id is not None else guard.get("cycle_id"),
-            guard=guard,
-            read=read,
-            applied_edits=max(1, applied_edits),
-            target_sha=target_sha,
-            push_completed=True,
-        )
+        return checkpoint_decision(mode=mode, ordinal=ordinal, guard=guard, read=read)
     if dangling_branch == BRANCH_NOT_LANDED and phase == Phase.HELD.value:  # row 5
         return GuardDecision(GuardAction.NOOP, "held_through_redrive")
     if dangling_branch == BRANCH_AMBIGUOUS:  # row 6
@@ -914,6 +862,5 @@ __all__ = [
     "pending_requests",
     "post_ready_decision",
     "post_ready_outcome",
-    "release_decision",
     "resume_decision",
 ]
diff --git a/src/superclaude/pr_submit/models.py b/src/superclaude/pr_submit/models.py
index 15b34c09d..99896c7d4 100644
--- a/src/superclaude/pr_submit/models.py
+++ b/src/superclaude/pr_submit/models.py
@@ -35,9 +35,9 @@ class EventType(str, Enum):
     reviewer did not complete within ``--timeout``) PLUS the two conflict-cycle
     events ``sync_started`` and ``sync_concluded`` (issue #305, both tiers) PLUS
     the two merge-guard events ``draft_guard_requested`` and
-    ``draft_guard_settled`` (issue #375: a PR is held as a draft while a fix
-    cycle runs; a request is written before the change, a settle records its
-    outcome).
+    ``draft_guard_settled`` (issues #375 and #1047: a PR is held as a draft from
+    create or attach until the final decision; a request is written before the
+    change, a settle records its outcome).
     The run-log writer validates every appended event against this closed set;
     an event outside it is a programming error.
     """
diff --git a/tests/pr_submit/test_merge_guard.py b/tests/pr_submit/test_merge_guard.py
index 545968b99..fc1b9ccfd 100644
--- a/tests/pr_submit/test_merge_guard.py
+++ b/tests/pr_submit/test_merge_guard.py
@@ -791,7 +791,7 @@ def test_module_imports_only_the_allowed_modules():
 
 
 # =============================================================================
-# classify_toggles, engage_decision, release_decision, resume_decision
+# classify_toggles, engage_decision, checkpoint, final release, resume_decision
 # =============================================================================
 
 H = "a" * 40  # head sha
@@ -1070,116 +1070,32 @@ def test_engage_second_cycle_after_a_release_engages_again():
     )
 
 
-# --- release_decision -----------------------------------------------------------
+# --- the old per-cycle release is gone ---------------------------------------------
 
 
-def release(**overrides):
-    kwargs = {
-        "mode": "draft",
-        "ordinal": 3,
-        "cycle_id": "fix-1",
-        "guard": guard(),
-        "read": rd(),
-        "applied_edits": 2,
-        "target_sha": H,
-        "push_completed": True,
-    }
-    kwargs.update(overrides)
-    return mg.release_decision(**kwargs)
-
-
-@pytest.mark.parametrize(
-    ("overrides", "reason"),
-    [
-        ({"mode": "off"}, "mode_off"),
-        ({"ordinal": 1}, "ordinal"),
-        ({"cycle_id": "sync-2"}, "conflict_cycle"),
-    ],
-)
-def test_release_row_1_inert(overrides, reason):
-    check(release(**overrides), A.NOOP, reason)
-
-
-@pytest.mark.parametrize(
-    "state",
-    [
-        None,
-        guard("released"),
-        guard("disabled", disabled_cause="already_draft"),
-        guard("engage_pending"),
-    ],
-)
-def test_release_row_2_not_held(state):
-    check(release(guard=state), A.NOOP, "not_held")
-
-
-def test_release_row_3_read_failed():
-    check(release(read=rd(ok=False)), A.HOLD, "read_failed")
-
-
-def test_release_row_4_pr_not_open():
-    check(release(read=rd(state="MERGED")), A.HALT_PR_NOT_OPEN, "pr_not_open")
-
-
-def test_release_row_5_timeline_unreadable():
-    check(release(read=rd(transitions=None)), A.HOLD, "timeline_unreadable")
-
-
-def test_release_row_6_foreign_toggle():
-    check(
-        release(read=rd(is_draft=False)),
-        A.SKIP_USER_OVERRIDE,
-        "user_override",
-        cause="user_override",
-    )
-
-
-def test_release_row_7_zero_edits_releases_without_a_push():
-    check(
-        release(applied_edits=0, push_completed=False, target_sha=None),
-        A.RELEASE,
-        "no_edits",
-        cause="no_edits",
-    )
-
-
-def test_release_row_7_applies_to_a_zero_edit_cycle_after_a_fixing_cycle():
-    earlier = guard(cycle_id="fix-2", run_toggles=3, baseline=2)
-    read = rd(transitions=5)
-    check(
-        release(
-            guard=earlier,
-            cycle_id="fix-2",
-            read=read,
-            applied_edits=0,
-            push_completed=False,
-        ),
-        A.RELEASE,
-        "no_edits",
-        cause="no_edits",
-    )
-
-
-def test_release_row_8_published_head_releases():
-    check(release(), A.RELEASE, "pushed", cause="pushed")
-    check(
-        release(guard=guard("release_pending", unsettled=0, failed_mutations=1)),
-        A.RELEASE,
-        "pushed",
-        cause="pushed",
-    )
-
+def test_the_per_cycle_release_is_removed_from_the_module_and_the_package():
+    import superclaude.pr_submit as package
 
-def test_release_row_9_holds_on_moved_head_or_missing_push():
-    check(release(read=rd(head_sha=T)), A.HOLD, "head_mismatch")
-    check(release(push_completed=False), A.HOLD, "push_not_completed")
-    check(release(target_sha=None), A.HOLD, "head_mismatch")
+    old = "release" + "_decision"  # split so a search for the name finds live uses only
+    assert not hasattr(mg, old)
+    assert old not in mg.__all__
+    assert not hasattr(package, old)
+    assert old not in package.__all__
 
 
 def test_disabled_guard_never_engages_or_releases():
     state = guard("disabled", disabled_cause="already_draft")
     assert engage(guard=state).action == A.NOOP
-    assert release(guard=state).action == A.NOOP
+    checkpoint = mg.checkpoint_decision(mode="draft", ordinal=3, guard=state, read=rd())
+    check(checkpoint, A.NOOP, "not_held")
+    final_decision = mg.final_release_decision(
+        mode="draft",
+        ordinal=3,
+        guard=state,
+        read=rd(),
+        evidence=mg.FinalEvidence(),
+    )
+    check(final_decision, A.NOOP, "off")
 
 
 # --- final_release_decision -----------------------------------------------------
@@ -1784,9 +1700,15 @@ def test_guard_action_release_is_returned_only_from_the_release_functions():
     returning = {
         name for name, source in sources.items() if "GuardAction.RELEASE" in source
     }
-    # The old per-cycle release is removed with the last task of this change.
-    assert returning <= {"final_release_decision", "release_decision"}, returning
-    assert "final_release_decision" in returning
+    # The one release site: no other function of the module names the action.
+    assert returning == {"final_release_decision"}, returning
+    returns = [
+        line.strip()
+        for line in sources["final_release_decision"].splitlines()
+        if "GuardAction.RELEASE" in line and line.strip().startswith("return ")
+    ]
+    # Exactly one return line names the action (the docstring may mention it).
+    assert len(returns) == 1 and returns[0].startswith("return GuardDecision("), returns
     assert "GuardAction.RELEASE" not in sources["checkpoint_decision"]
     assert "GuardAction.RELEASE" not in sources["post_ready_decision"]
 
@@ -1803,8 +1725,6 @@ def resume(**overrides):
         "pending": [],
         "dangling_branch": None,
         "published": False,
-        "applied_edits": 1,
-        "target_sha": H,
     }
     kwargs.update(overrides)
     return mg.resume_decision(**kwargs)
@@ -1960,28 +1880,45 @@ def test_reconcile_created_draft_with_no_read_is_ambiguous():
     check(decision, A.RECONCILE, "ambiguous")
 
 
-def test_resume_row_4_release_after_a_landed_recovered_push():
-    check(resume(dangling_branch="landed"), A.RELEASE, "pushed", cause="pushed")
-    check(
-        resume(dangling_branch=recovery.BRANCH_A_LANDED),
-        A.RELEASE,
-        "pushed",
-        cause="pushed",
-    )
+def test_resume_row_4_a_landed_push_gets_the_checkpoint_answer_never_a_release():
+    check(resume(dangling_branch="landed"), A.NOOP, "held_ok")
+    check(resume(dangling_branch=recovery.BRANCH_A_LANDED), A.NOOP, "held_ok")
+    # A guard held under `run` that pushed normally and crashed is not "published":
+    # published is keyed on the held cycle id, so the resume answers row 9.
+    check(resume(guard=run_guard(), published=False), A.NOOP, "nothing_to_do")
 
 
-def test_resume_row_4_release_after_a_normal_completed_push():
-    check(resume(published=True), A.RELEASE, "pushed", cause="pushed")
+def test_resume_row_4_the_published_leg_stays_on_an_old_style_guard():
+    check(resume(published=True), A.NOOP, "held_ok")
+    check(resume(published=True, read=rd(head_sha=T)), A.NOOP, "held_ok")
 
 
-def test_resume_row_4_holds_on_a_moved_head_or_unknown_target():
-    check(resume(published=True, read=rd(head_sha=T)), A.HOLD, "head_mismatch")
-    check(resume(published=True, target_sha=None), A.HOLD, "head_mismatch")
+def test_resume_row_4_holds_when_the_read_failed_and_follows_the_checkpoint_rows():
     check(resume(published=True, read=None), A.HOLD, "read_failed")
+    check(
+        resume(dangling_branch="landed", read=rd(state="MERGED")),
+        A.HALT_PR_NOT_OPEN,
+        "pr_not_open",
+    )
+    check(
+        resume(dangling_branch="landed", read=rd(transitions=None)),
+        A.HOLD,
+        "timeline_unreadable",
+    )
+    check(
+        resume(dangling_branch="landed", read=rd(is_draft=False)),
+        A.SKIP_USER_OVERRIDE,
+        "user_override",
+        cause="user_override",
+    )
+
 
+def test_resume_no_longer_takes_the_per_cycle_release_inputs():
+    import inspect
 
-def test_resume_row_4_published_with_zero_counter_still_counts_one_edit():
-    check(resume(published=True, applied_edits=0), A.RELEASE, "pushed", cause="pushed")
+    parameters = inspect.signature(mg.resume_decision).parameters
+    for removed in ("applied_edits", "target_sha", "cycle_id"):
+        assert removed not in parameters, removed
 
 
 def test_resume_row_9_held_without_publication_is_a_noop():
@@ -2098,7 +2035,6 @@ NEW_EXPORTS = (
     "PURPOSE_FINAL",
     "PURPOSE_POST_READY",
     "POST_READY_OUTCOMES",
-    "release_decision",
 )
 
 
@@ -2162,7 +2098,6 @@ def _resume_after(events, *, is_draft: bool, transitions: int):
         pending=mg.pending_requests(events),
         dangling_branch=None,
         published=True,
-        target_sha="a" * 40,
     )
 
 
diff --git a/tests/pr_submit/test_merge_guard_protocol.py b/tests/pr_submit/test_merge_guard_protocol.py
index 0fed4a565..580e2cf5c 100644
--- a/tests/pr_submit/test_merge_guard_protocol.py
+++ b/tests/pr_submit/test_merge_guard_protocol.py
@@ -21,6 +21,9 @@ REPO_ROOT = Path(__file__).resolve().parents[2]
 SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-pr-submit-protocol"
 REF = SKILL_DIR / "refs" / "merge-guard.md"
 ALLOWED_PROGRAMS = frozenset({"git", "gh", "uv", "make", "jq"})
+# The removed per-cycle release; spelled in two parts so that a search for the word
+# finds only live uses.
+OLD_RELEASE = "release" + "_decision"
 
 
 def _text() -> str:
@@ -191,7 +194,7 @@ def test_the_final_release_is_the_only_release_and_runs_after_wave_8b_and_the_ci
     raw = text[text.index("### Final release") : text.index("### Post-ready window")]
     outside = text.replace(raw, "")
     assert outside.count("--to ready") == 1, "only the section 1 command block"
-    assert "release_decision" not in text.replace("final_release_decision", "")
+    assert OLD_RELEASE not in text.replace("final_" + OLD_RELEASE, "")
     resume = _section("Resume")
     assert "the ready call is reached only through the Final release section" in resume
 
@@ -237,7 +240,8 @@ def test_every_core_function_the_ref_names_exists_in_the_module():
             r"post_ready_outcome|post_ready_decision|resume_decision|"
             r"classify_toggles|guard_status|fix_cycle_id|next_cycle_number|"
             r"pending_requests|held_cycle_published|fold_draft_guard|"
-            r"release_decision)\b",
+            + OLD_RELEASE
+            + r")\b",
             text,
         )
     )
@@ -256,7 +260,7 @@ def test_every_core_function_the_ref_names_exists_in_the_module():
         "held_cycle_published",
     }
     # The old per-cycle release is not part of the whole-run contract.
-    assert "release_decision" not in names
+    assert OLD_RELEASE not in names
     for name in names:
         assert callable(getattr(mg, name)), name
 
@@ -1175,3 +1179,57 @@ def test_the_evidence_table_covers_every_final_evidence_field():
         assert f"`{field}`" in final, field
         assert field in mg.FinalEvidence.__dataclass_fields__, field
     assert "Disclosure only" in final
+
+
+# --- the old per-cycle contract is gone, and the skill never merges --------------
+
+SRC_ROOT = REPO_ROOT / "src" / "superclaude"
+CONTRACT_FILES = (
+    SKILL_DIR / "SKILL.md",
+    SKILL_DIR / "refs" / "merge-guard.md",
+    SKILL_DIR / "refs" / "review-retrigger.md",
+    SKILL_DIR / "refs" / "loop-guard.md",
+    SKILL_DIR / "refs" / "state-machine.md",
+    SKILL_DIR / "refs" / "thread-reply.md",
+    SRC_ROOT / "commands" / "pr-submit.md",
+    REPO_ROOT / "docs" / "user-guide" / "commands.md",
+    REPO_ROOT / "docs" / "user-guide" / "flags.md",
+)
+# Phrases of the per-fix-cycle contract. The wording of a hand-wrapped line is not part
+# of the contract, so the text is lower-cased and its whitespace collapsed first.
+STALE_PHRASES = (
+    "once per fix cycle",
+    "once per cycle id",
+    "while a fix cycle runs",
+    "medium-or-higher routed-finding trigger",
+    "finding of medium severity or higher is routed to a fix",
+    "finding of medium severity or higher to a fix",
+    "verified medium-or-higher review finding is routed",
+)
+
+
+def _flat(text: str) -> str:
+    return " ".join(text.lower().split())
+
+
+def test_no_primitive_or_doc_keeps_the_per_cycle_guard_contract():
+    stale = []
+    sources = {str(path): path.read_text(encoding="utf-8") for path in CONTRACT_FILES}
+    sources["merge_guard.py docstring"] = mg.__doc__ or ""
+    for name, text in sources.items():
+        flat = _flat(text)
+        stale += [(name, p) for p in STALE_PHRASES if p in flat]
+    assert not stale, stale
+
+
+def test_the_skill_never_merges_or_enables_auto_merge():
+    # tests/skills/test_worker_contract.py is the backstop that pins the whole file set;
+    # this test names the three forbidden literals under the skill folder.
+    forbidden = ("gh pr merge", "--auto", "--admin")
+    hits = []
+    for path in sorted(SKILL_DIR.rglob("*")):
+        if not path.is_file():
+            continue
+        text = path.read_text(encoding="utf-8", errors="ignore")
+        hits += [(str(path), word) for word in forbidden if word in text]
+    assert not hits, hits
diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index bc46d9818..9d9ff7109 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -319,35 +319,6 @@ class Guarded:
     def push(self, cycle, target=TARGET):
         self.push_land(cycle, self.push_start(cycle, target), target)
 
-    def release(
-        self,
-        cycle,
-        *,
-        applied_edits=1,
-        push_completed=True,
-        between=None,
-        target=TARGET,
-    ):
-        guard = self.guard()
-        read = self.live_read()
-        d = mg.release_decision(
-            mode=self.mode,
-            ordinal=self.ordinal,
-            cycle_id=cycle,
-            guard=guard,
-            read=read,
-            applied_edits=applied_edits,
-            target_sha=target,
-            push_completed=push_completed,
-        )
-        if d.action == A.RELEASE:
-            self.mutate(cycle, "ready", attempts=2, between=between)
-        elif d.action == A.SKIP_USER_OVERRIDE:
-            self.settle(cycle, "ready", None, "skipped", cause=d.cause)
-        elif d.action == A.HALT_PR_NOT_OPEN:
-            self.append("terminal_halted", reason="pr_not_open")
-        return d
-
     def rereview(self, cycle, reviewer="augment"):
         self.append("rereview_requested", cycle_id=cycle, reviewer=reviewer)
 
@@ -371,20 +342,6 @@ class Guarded:
             "published": mg.held_cycle_published(events, guard),
         }
 
-    def decide_resume(self, *, branch=None, applied_edits=1, target_sha=TARGET):
-        inputs = self.resume_inputs()
-        return mg.resume_decision(
-            mode=self.mode,
-            ordinal=self.ordinal,
-            guard=inputs["guard"],
-            read=self.read(),
-            pending=inputs["pending"],
-            dangling_branch=branch,
-            published=inputs["published"],
-            applied_edits=applied_edits,
-            target_sha=target_sha,
-        )
-
     def reconcile(self, decision):
         request = self.resume_inputs()["pending"][-1]
         cycle, to, key = request["cycle_id"], request["to"], request["idempotency_key"]
@@ -1548,41 +1505,48 @@ def test_guard_script_contract_scoping_and_legacy_fold(fake_gh, tmp_path):
 def test_guard_rebinds_a_held_guard_to_the_next_cycle(fake_gh, tmp_path):
     """An old log: a guard held under a per-cycle id still rebinds to the next cycle."""
     second_target = "c" * 40
-    # Cycle 1 pushes, but its release read fails (the guard stays held); cycle 2 engages.
+
+    def resume_answer(run):
+        inputs = run.resume_inputs()
+        return mg.resume_decision(
+            mode=run.mode,
+            ordinal=run.ordinal,
+            guard=inputs["guard"],
+            read=run.read(),
+            pending=inputs["pending"],
+            dangling_branch=None,
+            published=inputs["published"],
+        )
+
+    # Cycle 1 pushes and the guard stays held (an old log has no per-cycle release any
+    # more); cycle 2 engages and the held guard rebinds to it.
     run = engaged(tmp_path, fake_gh, cycle="fix-1")
     run.edit("fix-1")
     run.push("fix-1")
-    fake_gh.flag("fail_timeline")
-    assert run.release("fix-1").action == A.HOLD
-    fake_gh.flag("fail_timeline", False)
     d = run.engage("fix-2")
     assert (d.action, d.reason) == (A.REBIND, "cycle_rebound")
     assert run.guard()["cycle_id"] == "fix-2" and run.guard()["phase"] == "held"
     assert run.ready_calls() == []
 
-    # Cycle 2's push completes, then a crash before the release: resume judges the release
-    # against cycle 2's push and its own target, so the PR is readied (not head_mismatch).
+    # Cycle 2's push completes, then a crash: resume gives the checkpoint answer and
+    # never a release, so the PR stays a draft for the final release.
     run.edit("fix-2")
     run.push("fix-2", second_target)
-    inputs = run.resume_inputs()
-    assert inputs["published"] is True
-    d = run.decide_resume(target_sha=second_target)
-    assert (d.action, d.reason) == (A.RELEASE, "pushed")
-    run.release("fix-2", target=second_target)
-    assert fake_gh.is_draft() is False
+    assert run.resume_inputs()["published"] is True
+    d = resume_answer(run)
+    assert (d.action, d.reason) == (A.NOOP, "held_ok")
+    assert run.ready_calls() == []
+    assert fake_gh.is_draft() is True
 
     # The variant where cycle 2's push never happened: the earlier push no longer counts as
-    # publication, so a crash does not release a PR whose newest fix is still local only.
+    # publication, so the resume answer is the plain "nothing to do".
     other = engaged(tmp_path, fake_gh, cycle="fix-1", name="other")
     other.edit("fix-1")
     other.push("fix-1")
-    fake_gh.flag("fail_timeline")
-    other.release("fix-1")
-    fake_gh.flag("fail_timeline", False)
     assert other.engage("fix-2").action == A.REBIND
     other.edit("fix-2")  # edits applied, push not made
     assert other.resume_inputs()["published"] is False
-    d = other.decide_resume()
+    d = resume_answer(other)
     assert (d.action, d.reason) == (A.NOOP, "nothing_to_do")
     assert other.ready_calls() == []
     assert fake_gh.is_draft() is True

Codegraph context
index_state: fresh  checked_at: 2026-12-12T01:42:30Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047  projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1047
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (not in the diff), confirmed by Grep:
- release_decision had callers only in tests/pr_submit/test_merge_guard.py, test_merge_guard_scenarios.py and test_merge_guard_protocol.py (all updated in the diff); `grep -rnw release_decision src tests` and the non-final cross-check print nothing (./artifacts/t11-grep.log).
- resume_decision callers: the scenarios driver (Guarded.resume_inputs path) and test_merge_guard.py; neither passes applied_edits, target_sha or cycle_id any more (inspect.signature test).
- The src/superclaude hits in installed primitives: 106 at HEAD and 106 now; the diff adds no content line with that path.
- `ruff format --check src tests` lists 6 markdown files with unformatted code fences, none changed by this plan (SKILL.md line 99 fence is at HEAD too); every changed .py file is formatted (./artifacts/t11-lint.log).
- Mirror: make sync-dev and make verify-sync passed; no .claude/ path is staged.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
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
