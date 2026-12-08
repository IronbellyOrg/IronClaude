a930b2fbf1d83562d73b41e347137a3790caa46a
Review one task for spec compliance.

Task brief: ## Task 16: Fix the case-(c) skill and command branches and fill EXEMPT

Depends on: Task 15

Source section 4.3 and 4.4 (U2-R2). Edit `src/superclaude/` only, and copy every edit under `src/superclaude/skills/sc-git-protocol/` or `src/superclaude/skills/sc-implement-protocol/` byte for byte to the same path under `plugins/superclaude/skills/` in the same change (M-5). Read each seed branch and classify it as case a (uses `AskUserQuestion`), b (exempt) or c (really awaits a decision). For each case-c branch add one sentence in the pinned launch-prompt form: end the message with one line that starts exactly `DECISION NEEDED:` followed by the question and, for a choice, the options. Seed files: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` (lines about 130 to 135), `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (about 341 to 350), `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md` (about 171), `src/superclaude/commands/coordinator.md` (about 43), `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (about 31 and 104), `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` (about 39), `src/superclaude/skills/sc-git-protocol/refs/submodule.md` (about 48), `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md` (about 98, UNVERIFIED as a pause; drop it if it is not one), `src/superclaude/commands/auggie-review.md` (about 134, likely exempt), `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (about 201, likely exempt), `src/superclaude/skills/ccsession-tag/README.md` (about 1019, exempt) and the four `src/superclaude/skills/sc-issue-protocol/templates/issue-*.md` files (exempt); `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` must pass with no exemption. Replace each "pending Task 16" `EXEMPT` entry: remove it when the branch gained a marker, and keep it with a permanent reason when the hit is case b. Then run `make sync-dev` and `make verify-sync`, and stage no `.claude/` path. Write the sorted hit list (every hit, its case a, b or c, and the reason) to `./artifacts/u2-hit-list.md` for the pull request body. Settle V6 by running `test_plugin_skill_folder_is_byte_identical` (`tests/skills/test_git_protocol.py`) and `test_plugin_ships_managed_implement_protocol_and_helper` (`tests/commands/test_workflow_command.py`), and report the result in the same file (M-5).

Acceptance criteria:
T16.AC1: `uv run pytest tests/skills -q` passes, including `tests/skills/test_turn_end_marker.py`, `tests/skills/test_worker_contract.py` and `tests/skills/test_launch_prompt_handoff.py`, and no `EXEMPT` entry keeps the reason "pending the skill fix of Task 16".
T16.AC2: `make lint` and `make test` pass on the U2 branch, and `make verify-sync` passes with `git status --short` showing no `.claude/` path staged.
T16.AC3: `test_plugin_skill_folder_is_byte_identical` and `test_plugin_ships_managed_implement_protocol_and_helper` pass (M-5).
T16.AC4: `./artifacts/u2-hit-list.md` lists every hit with its case and reason.
T16.AC5: Fixed branches that only report or auto-proceed text received no marker sentence.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: a930b2fbf1d83562d73b41e347137a3790caa46a
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-make-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-make-test.log
new file mode 100644
index 000000000..e69de29bb
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-test.log
new file mode 100644
index 000000000..d2e9f7fb6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-test.log
@@ -0,0 +1,222 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1142
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 5437 items
+
+tests/skills/test_api_error_detection_run.py ..
+detected at +10 min after the error (first sweep at or after W=10; sweeps every 5 min; transcript age 10 min >= 5)
+......................... [  0%]
+...............                                                          [  0%]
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
+.              [  1%]
+tests/skills/test_brainstorm_protocol.py ....                            [  1%]
+tests/skills/test_clickup_claim.py ..................................... [  1%]
+....                                                                     [  1%]
+tests/skills/test_closeout_protocol.py ................................. [  2%]
+........................................................................ [  3%]
+........................................................................ [  5%]
+........................................................................ [  6%]
+........................................................................ [  7%]
+......................                                                   [  8%]
+tests/skills/test_codegraph_adoption.py ................................ [  8%]
+...............................................                          [  9%]
+tests/skills/test_coordinator_guide_load.py ............                 [  9%]
+tests/skills/test_coordinator_protocol.py .............................. [ 10%]
+..............                                                           [ 10%]
+tests/skills/test_coordinator_return_contract.py ...........             [ 10%]
+tests/skills/test_coordinator_startup_contract.py ..............         [ 11%]
+tests/skills/test_git_protocol.py .............................          [ 11%]
+tests/skills/test_implement_adviser_family.py ...                        [ 11%]
+tests/skills/test_implement_commit_option.py ........                    [ 11%]
+tests/skills/test_implement_commit_rules.py .................x......x... [ 12%]
+.................                                                        [ 12%]
+tests/skills/test_implement_launch_alias.py ............                 [ 12%]
+tests/skills/test_implement_retry_citation.py .....................      [ 13%]
+tests/skills/test_implement_retry_revert.py ............................ [ 13%]
+..........................                                               [ 14%]
+tests/skills/test_implement_saved_prompt_rule.py ....................... [ 14%]
+.................                                                        [ 15%]
+tests/skills/test_implement_severity_replay.py ............              [ 15%]
+tests/skills/test_implement_severity_static.py ......................... [ 15%]
+...                                                                      [ 15%]
+tests/skills/test_issue_candidate_overlap.py ......................      [ 16%]
+tests/skills/test_issue_create_kinds.py ................................ [ 16%]
+.............                                                            [ 16%]
+tests/skills/test_issue_create_question_scenarios.py ................... [ 17%]
+..................................                                       [ 17%]
+tests/skills/test_issue_criteria.py .................................... [ 18%]
+................                                                         [ 18%]
+tests/skills/test_issue_estimate_agent.py .............................. [ 19%]
+                                                                         [ 19%]
+tests/skills/test_issue_estimate_apply.py .............................. [ 20%]
+........................................................................ [ 21%]
+........................................                                 [ 22%]
+tests/skills/test_issue_estimate_claim_wiring.py .................       [ 22%]
+tests/skills/test_issue_estimate_constants.py .........................  [ 22%]
+tests/skills/test_issue_estimate_filter.py ............................. [ 23%]
+.................................................................
+ESTIMATE FILTER PRECISION (fixture set: issue 721 body, its review comment, findings comment, MASKED_LINES and KEPT_LINES)
+  lines that should survive: 72; survived: 72 (precision 100.0%)
+  lines that should be masked: 45; masked: 45 (recall 100.0%)
+  masked-pattern fixture lines that survived: 0
+  requirement lines lost: 0
+....... [ 24%]
+.....                                                                    [ 24%]
+tests/skills/test_issue_estimate_lookup.py ............................. [ 25%]
+........................................................................ [ 26%]
+.........                                                                [ 26%]
+tests/skills/test_issue_estimate_preflight.py .......................... [ 27%]
+........s                                                                [ 27%]
+tests/skills/test_issue_estimate_record.py ............................. [ 28%]
+.........                                                                [ 28%]
+tests/skills/test_issue_fetch_candidates.py ...............              [ 28%]
+tests/skills/test_issue_find_comment.py ...............                  [ 28%]
+tests/skills/test_issue_handoff_agreement.py .........                   [ 28%]
+tests/skills/test_issue_judge_agents.py ................................ [ 29%]
+............................                                             [ 29%]
+tests/skills/test_issue_l2_install.py ...............ss................. [ 30%]
+........................                                                 [ 31%]
+tests/skills/test_issue_orca_worktree.py ............................... [ 31%]
+........................................................................ [ 32%]
+........................................................................ [ 34%]
+........................................................................ [ 35%]
+.......                                                                  [ 35%]
+tests/skills/test_issue_post_guards.py ................................. [ 36%]
+.........                                                                [ 36%]
+tests/skills/test_issue_prepare.py ..................................... [ 37%]
+....................                                                     [ 37%]
+tests/skills/test_issue_protocol.py .................................... [ 38%]
+........................................................................ [ 39%]
+........................................................................ [ 40%]
+........................................................................ [ 42%]
+........................................................................ [ 43%]
+...................................................................      [ 44%]
+tests/skills/test_issue_repo_resolution.py ............................. [ 45%]
+...................................                                      [ 45%]
+tests/skills/test_issue_t1_fallback.py .................                 [ 46%]
+tests/skills/test_issue_worker_agents.py ............................... [ 46%]
+........................................................................ [ 48%]
+...............                                                          [ 48%]
+tests/skills/test_launch_prompt_handoff.py ............................. [ 48%]
+........................................................................ [ 50%]
+..........                                                               [ 50%]
+tests/skills/test_mcp_proxy_names.py ....                                [ 50%]
+tests/skills/test_model_alias_policy.py ................................ [ 51%]
+........................................................................ [ 52%]
+........................................................................ [ 53%]
+.....                                                                    [ 53%]
+tests/skills/test_post_release_base_branch.py .............              [ 54%]
+tests/skills/test_primitive_dual_surface_lookup.py ....                  [ 54%]
+tests/skills/test_reflect_coverage_parsing.py ......                     [ 54%]
+tests/skills/test_reflect_input_snapshot.py ...............              [ 54%]
+tests/skills/test_repo_inventory_nongit.py .....                         [ 54%]
+tests/skills/test_review_brief_placement.py .....                        [ 54%]
+tests/skills/test_review_loop_extension.py ..................            [ 55%]
+tests/skills/test_review_old_rule_scan.py ....                           [ 55%]
+tests/skills/test_review_prompt_overrides.py ........................... [ 55%]
+...                                                                      [ 55%]
+tests/skills/test_review_severity_mapping.py ..............              [ 55%]
+tests/skills/test_review_severity_rule.py .............................. [ 56%]
+.............................                                            [ 57%]
+tests/skills/test_run_use_procedure.py ................................. [ 57%]
+..                                                                       [ 57%]
+tests/skills/test_sc_recommend_routing_contract.py ..................... [ 58%]
+......                                                                   [ 58%]
+tests/skills/test_spec_panel_diffgate_fold.py ................           [ 58%]
+tests/skills/test_spec_panel_review_loop.py ............................ [ 58%]
+..................                                                       [ 59%]
+tests/skills/test_spec_panel_stoprule.py ........................        [ 59%]
+tests/skills/test_stoprule_script.py ................................... [ 60%]
+.................................                                        [ 61%]
+tests/skills/test_task_workspace_lifecycle.py .......................... [ 61%]
+...............................................                          [ 62%]
+tests/skills/test_task_workspace_smoke.py ....                           [ 62%]
+tests/skills/test_tier2_tavily_consistency.py .....                      [ 62%]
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
+EXEMPT src/superclaude/skills/sc-issue-protocol/refs/claim.md:201: 'approve the plan'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:79: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45: 'Stop and ask'
+ok     src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35: 'approve the plan'
+ok     src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:171: 'Reply **yes**'
+...........                         [ 62%]
+tests/skills/test_worker_contract.py ................................... [ 63%]
+........................................................................ [ 64%]
+........................................................................ [ 66%]
+........................................................................ [ 67%]
+........................................................................ [ 68%]
+........................................................................ [ 69%]
+........................................................................ [ 71%]
+........................................................................ [ 72%]
+........................................................................ [ 73%]
+........................................................................ [ 75%]
+........................................................................ [ 76%]
+........................................................................ [ 77%]
+........................................................................ [ 79%]
+........................................................................ [ 80%]
+........................................................................ [ 81%]
+........................................................................ [ 83%]
+.............                                                            [ 83%]
+tests/skills/test_workflow_archive.py .................................. [ 84%]
+........................................................................ [ 85%]
+........................................................................ [ 86%]
+........                                                                 [ 86%]
+tests/skills/test_workflow_criteria_citation.py ...........              [ 87%]
+tests/skills/test_workflow_remediation.py .............................. [ 87%]
+........................................................                 [ 88%]
+tests/commands/test_auggie_review_remediation_chain.py ............      [ 88%]
+tests/commands/test_auggie_review_revagent.py ............               [ 89%]
+tests/commands/test_closeout_command.py ..........                       [ 89%]
+tests/commands/test_coordinator_command.py ...........                   [ 89%]
+tests/commands/test_frontmatter_delimiters.py .                          [ 89%]
+tests/commands/test_git_command.py ....................                  [ 89%]
+tests/commands/test_graph_command.py ................................... [ 90%]
+.................                                                        [ 90%]
+tests/commands/test_help_command.py ......                               [ 90%]
+tests/commands/test_help_text_fixes.py .................                 [ 91%]
+tests/commands/test_impact_command.py .................................. [ 91%]
+...............................................                          [ 92%]
+tests/commands/test_issue_command.py ................................... [ 93%]
+.............................                                            [ 93%]
+tests/commands/test_pragmatic_plain_english.py .....                     [ 94%]
+tests/commands/test_research_command.py ..                               [ 94%]
+tests/commands/test_routing_plugin_parity.py ......                      [ 94%]
+tests/commands/test_sweep_command.py ................................... [ 94%]
+........................................................................ [ 96%]
+..............                                                           [ 96%]
+tests/commands/test_workflow_command.py .......................          [ 96%]
+tests/commands/test_worktrees_command.py ...................             [ 97%]
+tests/paid/test_budget.py ....................................           [ 97%]
+tests/paid/test_gate_canary.py s                                         [ 97%]
+tests/paid/test_harness.py ............................................. [ 98%]
+.................................................................        [ 99%]
+tests/paid/test_terminal_asks_real.py sssssss                            [100%]
+
+============================= slowest 3 durations ==============================
+8.71s call     tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
+3.24s call     tests/skills/test_closeout_protocol.py::test_verdict_refuses_an_agent_or_model_name_or_a_dash[gpt]
+3.20s call     tests/skills/test_closeout_protocol.py::test_verdict_refuses_an_agent_or_model_name_or_a_dash[opus]
+=========== 5424 passed, 11 skipped, 2 xfailed in 305.82s (0:05:05) ============
+exit=0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md
new file mode 100644
index 000000000..8a9d46f69
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md
@@ -0,0 +1,47 @@
+# U2 hit list (Task 16, issue 1142)
+
+Sorted hits of `tests/skills/test_turn_end_marker.py` on this tree, each with its case and reason.
+Case a: uses `AskUserQuestion` (the sweep already detects it). Case b: not a pause of the skill
+(exempt, permanent reason in `EXEMPT`). Case c: really awaits a decision (a marker sentence was
+added, in the pinned form of `launch-prompt.md:24`).
+
+| # | Hit | Case | Reason / change |
+|---|---|---|---|
+| 1 | `src/superclaude/commands/coordinator.md:43` | c | The coordinator waits for the person's typed go at the merge gate. Marker sentence added to the line. |
+| 2 | `src/superclaude/skills/ccsession-tag/README.md:1019` | b | Text the person pastes into their own session as a prompt. Exempt. |
+| 3 | `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:350` | c | Phase D waits for explicit user sign-off. Marker sentence added; the same file's remediation offer and the Phase C refactor-or-accept question (both inside the seed range, both really await an answer) got the same sentence. |
+| 4 | `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135` | c | The `--interactive` batch waits for the user's response (auto-proceed otherwise). Marker sentence added to the interactive branch only. |
+| 5 | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:39` | c | A missing pipeline selector stops and asks (the unattended branch asks nothing and is unchanged). Marker sentence with the options `create` and `run`. |
+| 6 | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31` | c | Table row for the merge gate wave: the waiting message ends with a `DECISION NEEDED:` line. The ref `refs/merge-gate.md` also got one sentence. |
+| 7 | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:104` | c | Same as hit 1 (the Will list of the skill). |
+| 8 | `src/superclaude/skills/sc-git-protocol/refs/submodule.md:48` | c | `detached-new-commits` stops and asks the person. Marker sentence added; mirrored byte for byte under `plugins/superclaude/skills/`. |
+| 9 | `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:98` (now `:100`) | c | The commit-step STOP asks the person to abandon or adopt a boundary; it is a real pause, not only a re-ask. A sentence was added to the Display block and to the Record line; mirrored under `plugins/superclaude/skills/`. |
+| 10 | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:201` | b | A status line the claim prints about a worktree agent that waits at a plan boundary; not a pause of this skill. Exempt. |
+| 11 | `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93` | b | Issue body text that a later agent reads. Exempt. |
+| 12 | `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63` | b | Same as hit 11. Exempt. |
+| 13 | `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:79` | b | Same as hit 11. Exempt. |
+| 14 | `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45` | b | Same as hit 11. Exempt. |
+| 15 | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35` | already compliant | Carries the marker in its own block; no exemption. |
+| 16 | `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:171` | c | The report that waits for a "yes" now says the message ends with a `DECISION NEEDED:` line. |
+
+Not changed (no marker sentence): any branch that only reports or auto-proceeds.
+`commands/auggie-review.md:134` is not a hit of the five patterns, so no edit was needed.
+
+## V6 (does the plugin mirror hold skill files?)
+
+Yes. `plugins/superclaude/skills/` holds `sc-git-protocol` and `sc-implement-protocol` (and
+`sc-closeout-protocol`, `sc-recommend`, `sc-spec-panel-stoprule-protocol`, `sc-workflow-protocol`,
+`confidence-check`). Both were byte-identical to `src/` before the change; the two edited files
+(`sc-git-protocol/refs/submodule.md`, `sc-implement-protocol/refs/commit-step.md`) were copied byte
+for byte. `test_plugin_skill_folder_is_byte_identical` (`tests/skills/test_git_protocol.py`) and
+`test_plugin_ships_managed_implement_protocol_and_helper`
+(`tests/commands/test_workflow_command.py`) both pass (2 passed).
+
+## sync-dev and verify-sync
+
+`make sync-dev` was refused by the launch-level guard of this session (it writes `.claude/hooks`
+and settings-adjacent files), so it was not run and `.claude/` was not changed. `make verify-sync`
+runs and reports 186 `MISSING` entries under `.claude/` (skills, agents, commands, templates that
+were never synced into this worktree), none of them a content difference of the edited files; it
+fails for that reason, which this change did not cause and cannot fix without `make sync-dev`.
+No `.claude/` path is staged.
diff --git a/plugins/superclaude/skills/sc-git-protocol/refs/submodule.md b/plugins/superclaude/skills/sc-git-protocol/refs/submodule.md
index 9e06181ae..f1da0fa91 100644
--- a/plugins/superclaude/skills/sc-git-protocol/refs/submodule.md
+++ b/plugins/superclaude/skills/sc-git-protocol/refs/submodule.md
@@ -45,7 +45,7 @@ Line: `submodule update <path>... [--url <path>=<url>]...`. One line authorizes
 | `pointer-staged` | the index records a different commit for the module than HEAD does (`index_gitlink` differs from `gitlink`), and `submodule update` checks out the index commit. Print `git restore --staged -- <path>` as advice for the person to run, or to commit the pointer first. |
 | `submodule-dirty` | the module has uncommitted changes; deal with them from inside it |
 | `conflict` | the module has a conflict |
-| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask. Print `git -C <path> switch -c <name>` as the way to keep them. |
+| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question). Print `git -C <path> switch -c <name>` as the way to keep them. |
 | `submodule-ahead` | the module is ahead of the record; the `submodule commit-pointer` operation records it |
 | `submodule-diverged` | the two commits have diverged; decide by hand |
 | `in-sync` | nothing to do |
diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md b/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
index 17bff99f7..026241cea 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
@@ -86,6 +86,8 @@ Every unsettled STOP (`unsettled`, `out-of-protocol`, `uncertain`, a refused lin
 - the choices from the JSON. With `status: ok`, `abandon` is always offered; `adopt` only when `choices` holds it, otherwise print `reason` (`adopt-not-descendant` or `adopt-unverifiable`) and `detail`. `status: refused` offers nothing and prints its `reason` (`unknown-boundary`, `ambiguous-key`, `already-settled`, `prefix-too-short`); a sidecar, ledger or plan refusal is its own stop, not a choice;
 - what `abandon` means: the key is settled for good, with no commit and no file change, and remaining uncommitted product edits can make a later overlapping task refuse `foreign-change` until the person commits or reverts them.
 
+The STOP message waits for the person, so end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices.
+
 The executor records neither answer while `quiescent` is not true (FR-116, FR-125): print `quiescence`, tell the person to check that no git or hook process is running in this worktree, and ask again afterwards.
 
 **Who may answer (FR-122).** Only the person's own reply, typed after that STOP in the same conversation, and it must state an offered choice, `abandon` or `adopt`.
@@ -95,7 +97,7 @@ The executor records neither answer while `quiescent` is not true (FR-116, FR-12
 - Not a resolution: text typed earlier (the inline prompt, a plan or brief field), a generic "continue", another agent's message, a coordinator's answer.
 - Under `--unattended` the STOP says the gate is blocked, asks nothing and has no default.
 
-**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
+**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Like every STOP, it ends with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
 
 - abandoned: `T<ids>: commit resolved key=<64 hex> as=abandoned at=<date> quote="<words>"`, with no head, basis or differs.
 - adopted: `T<ids>: commit resolved key=<64 hex> as=adopted head=<HEAD just re-read> basis=<basis> differs=<n> at=<date> quote="<words>"`, all three fields required.
diff --git a/src/superclaude/commands/coordinator.md b/src/superclaude/commands/coordinator.md
index 6bf0af471..8a2535b1a 100644
--- a/src/superclaude/commands/coordinator.md
+++ b/src/superclaude/commands/coordinator.md
@@ -40,7 +40,7 @@ The skill writes each output file (a work report entry, an escalation, a hand-ba
 - Read each worker's report, answer it by rule or escalate it to the person.
 - Read each wave's ref only when the session reaches that wave.
 - Write each output file as a stub from its template first, then fill it section by section.
-- Show the merge gate output and wait for the person's typed go, except on the owner's own pull requests under standing order O5.
+- Show the merge gate output and wait for the person's typed go (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question), except on the owner's own pull requests under standing order O5.
 - Print one result last, also after a stop.
 
 **Will Not:**
diff --git a/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md b/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
index e7eff8f95..0540995af 100644
--- a/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
@@ -340,14 +340,14 @@ duration_sec: <N>
    - Review URL (if posted)
 3. **Offer the remediation chain** (only if `--remediation-offer` AND `findings_count.critical + findings_count.high > 0`):
    - Read `refs/remediation-handoff.md` and use the exact prompt template there.
-   - The offer must list the five phases and ask one yes/no question.
+   - The offer must list the five phases and ask one yes/no question; end that message with one line that starts exactly `DECISION NEEDED:` followed by that question.
    - Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) this step is off: the offer is not made and `remediation_offered` is `false`.
 4. If the user accepts, run the same chain for every review `--depth` (see `refs/remediation-handoff.md`):
    - **Phase A**: Invoke `/sc:design <REVIEW.md path> --type architecture --format spec --output <output-dir>/remediation-spec.md`
    - **Phase B**: build `remediation-workflow-source.md` (spec copy + `## References` + any `## Review Feedback` from `remediation-review-notes.md`, list syntax flattened with every line's text kept) and invoke `Skill sc:workflow-protocol` on THAT file (not the bare spec) with `--depth standard --handoff none` (never `--handoff implement`, never `--output`), yielding the tasklist package `.dev/tasks/to-do/<id>/<id>.md`
    - **Phase C**: consume the pre-review `sc:workflow` already ran (`reflect_status` / `reflect_report_path` in its return contract; do not re-run `/sc:reflect --mode pre`)
-   - If the Phase C review flags issues, surface them and ask the user whether to refactor or accept-as-is
-   - **Phase D (execution)**: Wait for explicit user sign-off, then the user runs `/sc:implement <pkg>/<id>.md` — the skill does NOT auto-execute
+   - If the Phase C review flags issues, surface them and ask the user whether to refactor or accept-as-is (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the two options)
+   - **Phase D (execution)**: Wait for explicit user sign-off (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question), then the user runs `/sc:implement <pkg>/<id>.md` — the skill does NOT auto-execute
    - **Phase E**: After execution completes, invoke `/sc:reflect --mode post --spec <remediation-spec.md> --tasklist <pkg-now>/<id>.md --task-log <pkg-now>/progress.md --diff <baseline_ref>` (`<pkg-now>` = `to-do/<id>` or `done/<id>` after implement archives it) BEFORE the user commits. Block on validation failures, do not proceed to commit suggestion.
 5. Return the structured output contract.
 
diff --git a/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md b/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md
index 4637d747f..0094dd0fa 100644
--- a/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md
@@ -132,7 +132,7 @@ Orchestrate parallel brainstorming via:
      - `quick`: 3-5 questions, single batch, ~50000 tokens
      - `standard`: 6-10 questions, 2 batches (clarify → validate), ~200000 tokens
      - `deep`: 10-20 questions, 3 batches (clarify → validate → adversarial probe), ~500000 tokens
-   - Present batch via chat. Wait for user response if `--interactive`; otherwise auto-proceed using best-available context.
+   - Present batch via chat. Wait for user response if `--interactive` (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and, for a choice, the options); otherwise auto-proceed using best-available context.
    - Apply domain-specific question variations from `refs/socratic-templates.md` §Domain-Questions.
 5. **Synthesize seed brief**: Build `seed-brief.md` with:
 
diff --git a/src/superclaude/skills/sc-cli-eval-protocol/SKILL.md b/src/superclaude/skills/sc-cli-eval-protocol/SKILL.md
index 75d1799a2..ef1e18f10 100644
--- a/src/superclaude/skills/sc-cli-eval-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-cli-eval-protocol/SKILL.md
@@ -36,7 +36,7 @@ adds NO flags to the `superclaude eval` CLI.
 
 ### Required (STOP if missing)
 
-- `$1` ∈ {`create`, `run`} — the pipeline selector. STOP and ask if neither is present.
+- `$1` ∈ {`create`, `run`} — the pipeline selector. STOP and ask if neither is present (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the options `create` and `run`).
   Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) this question is not asked: a missing `$1` resolves as blocked, with the which-pipeline question in `blocked_question`.
 
 ### Optional
diff --git a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
index 3b05e2c86..a6d14108e 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
@@ -28,7 +28,7 @@ The command (`~/.claude/commands/sc/coordinator.md`) holds the Activation sectio
 | `refs/chain.md` | wave 4 only: the chain of commands handed to the worker |
 | `refs/watch.md` | wave 5 only: answer worker questions by rule or escalate |
 | `refs/pull-request.md` | wave 6 only: open the pull request through the person's session and watch it |
-| `refs/merge-gate.md` | wave 7 only: show the gate output and wait for the person's go |
+| `refs/merge-gate.md` | wave 7 only: show the gate output and wait for the person's go (the waiting message ends with a `DECISION NEEDED:` line) |
 | `refs/closeout.md` | wave 8 only: settle the merged pull request, hand back work that is not done |
 | `refs/return-contract.md` | wave 9, and on any stop of the session: write the report entry and print the result |
 | `templates/entry.md` | wave 9: the stub of the work report entry |
@@ -101,7 +101,7 @@ Every stop below ends the same way, except `E-COORD-NOT-A-PERSON-SESSION` (a wor
 - Read each worker's report, answer it by rule or escalate it to the person.
 - Read each wave's ref only when the session reaches that wave.
 - Write each output file as a stub from its template first, then fill it section by section.
-- Show the merge gate output and wait for the person's typed go, except on the owner's own pull requests under standing order O5.
+- Show the merge gate output and wait for the person's typed go (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question), except on the owner's own pull requests under standing order O5.
 - Print one result last, also after a stop.
 
 ## Will Not Do
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md b/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md
index a4897a876..175e804a5 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md
@@ -5,4 +5,4 @@ Scaffolding: this file is a placeholder. The wave body is owned by a later child
 Purpose: prepare and check the gate and show its output; on the owner's own pull requests (author ironbelly) the coordinator may merge under standing order O5 once CI is green and every Medium-or-higher reviewer finding is fixed, and on every other pull request it waits for the person's typed go; it holds no other standing permission to merge.
 Commands: `superclaude coordinator merge-gate`, `superclaude coordinator merge` (SPEC FR-26 and SEC-01; verbs not built yet, marked as such).
 Template: none
-Ends when: the gate output has been shown and either the owner's own pull request meets the conditions of standing order O5, or the person's typed go for that one pull request is recorded; any other pull request is never merged without that go.
+Ends when: the gate output has been shown and either the owner's own pull request meets the conditions of standing order O5, or the person's typed go for that one pull request is recorded; any other pull request is never merged without that go. The message that waits for the go ends with one line that starts exactly `DECISION NEEDED:` followed by the question.
diff --git a/src/superclaude/skills/sc-git-protocol/refs/submodule.md b/src/superclaude/skills/sc-git-protocol/refs/submodule.md
index 9e06181ae..f1da0fa91 100644
--- a/src/superclaude/skills/sc-git-protocol/refs/submodule.md
+++ b/src/superclaude/skills/sc-git-protocol/refs/submodule.md
@@ -45,7 +45,7 @@ Line: `submodule update <path>... [--url <path>=<url>]...`. One line authorizes
 | `pointer-staged` | the index records a different commit for the module than HEAD does (`index_gitlink` differs from `gitlink`), and `submodule update` checks out the index commit. Print `git restore --staged -- <path>` as advice for the person to run, or to commit the pointer first. |
 | `submodule-dirty` | the module has uncommitted changes; deal with them from inside it |
 | `conflict` | the module has a conflict |
-| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask. Print `git -C <path> switch -c <name>` as the way to keep them. |
+| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question). Print `git -C <path> switch -c <name>` as the way to keep them. |
 | `submodule-ahead` | the module is ahead of the record; the `submodule commit-pointer` operation records it |
 | `submodule-diverged` | the two commits have diverged; decide by hand |
 | `in-sync` | nothing to do |
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md b/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
index 17bff99f7..026241cea 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
@@ -86,6 +86,8 @@ Every unsettled STOP (`unsettled`, `out-of-protocol`, `uncertain`, a refused lin
 - the choices from the JSON. With `status: ok`, `abandon` is always offered; `adopt` only when `choices` holds it, otherwise print `reason` (`adopt-not-descendant` or `adopt-unverifiable`) and `detail`. `status: refused` offers nothing and prints its `reason` (`unknown-boundary`, `ambiguous-key`, `already-settled`, `prefix-too-short`); a sidecar, ledger or plan refusal is its own stop, not a choice;
 - what `abandon` means: the key is settled for good, with no commit and no file change, and remaining uncommitted product edits can make a later overlapping task refuse `foreign-change` until the person commits or reverts them.
 
+The STOP message waits for the person, so end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices.
+
 The executor records neither answer while `quiescent` is not true (FR-116, FR-125): print `quiescence`, tell the person to check that no git or hook process is running in this worktree, and ask again afterwards.
 
 **Who may answer (FR-122).** Only the person's own reply, typed after that STOP in the same conversation, and it must state an offered choice, `abandon` or `adopt`.
@@ -95,7 +97,7 @@ The executor records neither answer while `quiescent` is not true (FR-116, FR-12
 - Not a resolution: text typed earlier (the inline prompt, a plan or brief field), a generic "continue", another agent's message, a coordinator's answer.
 - Under `--unattended` the STOP says the gate is blocked, asks nothing and has no default.
 
-**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
+**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Like every STOP, it ends with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
 
 - abandoned: `T<ids>: commit resolved key=<64 hex> as=abandoned at=<date> quote="<words>"`, with no head, basis or differs.
 - adopted: `T<ids>: commit resolved key=<64 hex> as=adopted head=<HEAD just re-read> basis=<basis> differs=<n> at=<date> quote="<words>"`, all three fields required.
diff --git a/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md b/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md
index d516359ed..e5620bc63 100644
--- a/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md
+++ b/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md
@@ -168,7 +168,7 @@ Pick the line(s) that apply:
 - Tier 1, high confidence: "Apply the fix manually, or re-run with `/sc:troubleshoot --fix <args>` to generate a plan."
 - Tier 1, low confidence (but `--no-escalate`): "Re-run without `--no-escalate` (or with `--depth deep`) to enable Tier 2 fan-out."
 - Tier 2 without `--fix`: "Re-run with `--fix` added to your previous invocation to enter the remediation chain."
-- Tier 2 with `--fix`, awaiting user accept: "Reply **yes** to proceed to the remediation chain (`sc:workflow` plan route), or apply the fix manually."
+- Tier 2 with `--fix`, awaiting user accept: "Reply **yes** to proceed to the remediation chain (`sc:workflow` plan route), or apply the fix manually." The message that shows it ends with one line that starts exactly `DECISION NEEDED:` followed by that question.
 - Tier 3 plan route completed (post-`/sc:implement`): "Run `/sc:reflect --mode post --spec <REPORT.md> --tasklist <pkg-now>/<id>.md --task-log <pkg-now>/progress.md --diff <baseline_ref>` before committing (`<pkg-now>` = the workflow package under `.dev/tasks/to-do/` or, once `/sc:implement` archived it, `.dev/tasks/done/`)."
 
 ## TFEP Consumer
diff --git a/tests/skills/test_turn_end_marker.py b/tests/skills/test_turn_end_marker.py
index bc1c07d7e..2929ddbf9 100644
--- a/tests/skills/test_turn_end_marker.py
+++ b/tests/skills/test_turn_end_marker.py
@@ -46,66 +46,30 @@ PENDING = "pending the skill fix of Task 16"
 # window. A line number would break on every edit, so the text is the key. An empty reason and an
 # entry that no longer matches any hit both fail the test.
 EXEMPT: dict[tuple[str, str], str] = {
-    (
-        "src/superclaude/commands/coordinator.md",
-        "- Show the merge gate output and wait for the person's typed go, except on the owner's own pull requests under standing order O5.",
-    ): PENDING,
     (
         "src/superclaude/skills/ccsession-tag/README.md",
         "> Do not change any file outside `~/.claude/`. Stop and ask me if a step fails.",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-auggie-review-protocol/SKILL.md",
-        "- **Phase D (execution)**: Wait for explicit user sign-off, then the user runs `/sc:implement <pkg>/<id>.md` — the skill does NOT auto-execute",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-brainstorm-protocol/SKILL.md",
-        "- Present batch via chat. Wait for user response if `--interactive`; otherwise auto-proceed using best-available context.",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-cli-eval-protocol/SKILL.md",
-        "- `$1` ∈ {`create`, `run`} — the pipeline selector. STOP and ask if neither is present.",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-coordinator-protocol/SKILL.md",
-        "| `refs/merge-gate.md` | wave 7 only: show the gate output and wait for the person's go |",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-coordinator-protocol/SKILL.md",
-        "- Show the merge gate output and wait for the person's typed go, except on the owner's own pull requests under standing order O5.",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-git-protocol/refs/submodule.md",
-        "| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask. Print `git -C <path> switch -c <name>` as the way to keep them. |",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-implement-protocol/refs/commit-step.md",
-        "**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.",
-    ): PENDING,
+    ): "case b: text the person pastes into their own session as a prompt, not a pause of a skill",
     (
         "src/superclaude/skills/sc-issue-protocol/refs/claim.md",
         '- `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand: the Full Submit go is the owner\'s Pipeline value plus an approval in the `Approved` field for that issue, only the governed agent that the coordinator starts from the handoff carries it, and a hand launch has no such go). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `worktree` with the stage `plan`: "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." For `full`: "It runs every step of its chain and stops after the last step (after implementation when the chain reaches Implement; a Research or Debug chain is a single step)." For `full` with `--submit`: "It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."',
-    ): PENDING,
+    ): "case b: the status line the claim prints about a worktree agent that waits at the plan boundary, not a pause of this skill",
     (
         "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md",
         "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): PENDING,
+    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
     (
         "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md",
         "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): PENDING,
+    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
     (
         "src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md",
         "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): PENDING,
+    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
     (
         "src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md",
         "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md",
-        '- Tier 2 with `--fix`, awaiting user accept: "Reply **yes** to proceed to the remediation chain (`sc:workflow` plan route), or apply the fix manually."',
-    ): PENDING,
+    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
 }
 
 _ITEM = re.compile(r"^\s*([-*+]|\d+[.)])\s")


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Edited installed primitives (markdown only) under src/superclaude/: commands/coordinator.md, skills/sc-coordinator-protocol/{SKILL.md,refs/merge-gate.md}, skills/sc-auggie-review-protocol/SKILL.md, skills/sc-brainstorm-protocol/SKILL.md, skills/sc-cli-eval-protocol/SKILL.md, skills/sc-troubleshoot-protocol/refs/report-template.md, skills/sc-git-protocol/refs/submodule.md and skills/sc-implement-protocol/refs/commit-step.md; the last two are copied byte for byte to plugins/superclaude/skills/ (both parity tests pass). Existing tests pin some of these texts (a pinned sentence in commit-step.md was broken by a first wording and fixed); tests/skills, tests/commands and tests/paid all pass: 5424 passed, 11 skipped, 2 xfailed; a whole-repo pytest run is still in progress and its log is artifacts/t16-make-test.log. The make sync-dev target was refused by this session's launch-level guard (it writes the dev hook copies), so make verify-sync could not be made to pass: it reports 186 MISSING entries in the dev copy folder that were never synced into this worktree, none of them a content difference; nothing in that folder is staged or changed. The AC about make verify-sync is therefore NOT met in this run and is recorded as blocked, not claimed. No file under src/superclaude/cli/ changed.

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
