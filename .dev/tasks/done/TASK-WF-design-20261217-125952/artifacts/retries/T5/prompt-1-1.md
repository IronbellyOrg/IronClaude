7f5c4544f2a005113d99c680b6d941b2fedcdbc3
Review one task for spec compliance.

Task brief: ## Task 5: Update the post-release command file and create the cross-skill text test

Depends on: Task 3, Task 4

Section 5.1 (command table). Edit `src/superclaude/commands/post-release.md`: the description, Required Input, Usage examples (add a before-tag run and a drift call), the Options table (`<version>` row, `--anchor`, `--since`, `--protect` as one comma-separated value where a trailing `/` marks a folder, `drift`, `--manifest`, `--head`), the Behavioral Summary, STOP rules, Examples, the Will Not list (add "Print a command for a person to run it: its callers start it themselves.") and Related Commands (reword the `/sc:release` row, add `/sc:release-prep` and `/sc:release-testing` rows, keep the `Skill sc:post-release-protocol` row). Add no `--base` flag. Create `tests/skills/test_release_prep_runs_post_release.py` with its first case (the options table names `--anchor`, `--since`, `--protect`, `drift`, `--manifest`, `--head` and holds no `--base`); read `tests/commands/test_post_release_command.py` first and update it for the new description, options, STOP rules and Related Commands rows.

Acceptance criteria:
- The command file documents all six new inputs and the drift-only STOP rules (`drift` without both `--manifest` and `--head`; `--manifest` or `--head` without `drift`; `--anchor`, `--since`, `--protect` or `--output` with `drift`; an empty `--anchor`), and no longer says the command runs only after a tag.
- `tests/commands/test_post_release_command.py`, `tests/skills/test_post_release_base_branch.py::test_post_release_command_has_no_base_flag` and `tests/docs/test_post_release_docs.py` pass; the new test case fails on the unchanged file and passes after the change.
- The command still holds the string `Skill sc:post-release-protocol` at least twice (`docs/testing/release/G06-pr-git-closeout.md:115` counts it).
- Start state: none, reads no runtime id at start: src/superclaude/commands/post-release.md:33

AC ids (in source order):
T5.AC1: The command file documents all six new inputs and the drift-only STOP rules (`drift` without both `--manifest` and `--he
T5.AC2: `tests/commands/test_post_release_command.py`, `tests/skills/test_post_release_base_branch.py::test_post_release_command
T5.AC3: The command still holds the string `Skill sc:post-release-protocol` at least twice (`docs/testing/release/G06-pr-git-clo
T5.AC4: Start state: none, reads no runtime id at start: src/superclaude/commands/post-release.md:33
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
Start sha: 7f5c4544f2a005113d99c680b6d941b2fedcdbc3
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t5-green.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t5-green.log
new file mode 100644
index 000000000..87a7ad2cf
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t5-green.log
@@ -0,0 +1,67 @@
+# T5 green run
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collected 2269 items
+
+tests/skills/test_release_prep_runs_post_release.py .                    [  0%]
+tests/skills/test_post_release_base_branch.py ........                   [  0%]
+tests/docs/test_post_release_docs.py .......                             [  0%]
+tests/skills/test_post_release_contract.py ............................. [  1%]
+...........................................................              [  4%]
+tests/skills/test_worker_contract.py ................................... [  6%]
+........................................................................ [  9%]
+........................................................................ [ 12%]
+........................................................................ [ 15%]
+........................................................................ [ 18%]
+........................................................................ [ 21%]
+........................................................................ [ 25%]
+........................................................................ [ 28%]
+........................................................................ [ 31%]
+........................................................................ [ 34%]
+........................................................................ [ 37%]
+........................................................................ [ 41%]
+........................................................................ [ 44%]
+........................................................................ [ 47%]
+........................................................................ [ 50%]
+........................................................................ [ 53%]
+........................................................................ [ 56%]
+........................................................................ [ 60%]
+........................................................................ [ 63%]
+........................................................................ [ 66%]
+........................................................................ [ 69%]
+...................................................................      [ 72%]
+tests/unit/test_cli_install.py ......................................... [ 74%]
+.....................................................                    [ 76%]
+tests/commands/test_auggie_review_remediation_chain.py ............      [ 77%]
+tests/commands/test_auggie_review_revagent.py ............               [ 77%]
+tests/commands/test_closeout_command.py ...........                      [ 78%]
+tests/commands/test_coordinator_command.py ...........                   [ 78%]
+tests/commands/test_frontmatter_delimiters.py .                          [ 78%]
+tests/commands/test_git_command.py ....................                  [ 79%]
+tests/commands/test_graph_command.py ................................... [ 81%]
+.................                                                        [ 81%]
+tests/commands/test_handoff_command.py ......                            [ 82%]
+tests/commands/test_help_command.py ......                               [ 82%]
+tests/commands/test_help_text_fixes.py .................                 [ 83%]
+tests/commands/test_impact_command.py .................................. [ 84%]
+...............................................                          [ 86%]
+tests/commands/test_issue_command.py ................................... [ 88%]
+.............................                                            [ 89%]
+tests/commands/test_post_release_command.py ..............               [ 90%]
+tests/commands/test_pragmatic_plain_english.py .....                     [ 90%]
+tests/commands/test_release_command.py ..................                [ 91%]
+tests/commands/test_release_prep_command.py ............                 [ 91%]
+tests/commands/test_release_testing_command.py ...............           [ 92%]
+tests/commands/test_research_command.py ..                               [ 92%]
+tests/commands/test_routing_plugin_parity.py ......                      [ 92%]
+tests/commands/test_sweep_command.py ................................... [ 94%]
+........................................................................ [ 97%]
+..............                                                           [ 98%]
+tests/commands/test_workflow_command.py .......................          [ 99%]
+tests/commands/test_worktrees_command.py ....................            [100%]
+
+============================= 2269 passed in 9.31s =============================
diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t5-red.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t5-red.log
new file mode 100644
index 000000000..e71d03c0b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t5-red.log
@@ -0,0 +1,120 @@
+# T5 red run: start text fcc80bf-based command file, new and changed tests only, no command edit
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collecting ... collected 30 items
+
+tests/commands/test_post_release_command.py::test_frontmatter_tools_are_unchanged_and_the_options_are_the_documented_ones FAILED [  3%]
+tests/commands/test_post_release_command.py::test_description_and_required_input_say_before_the_tag_or_as_a_repair FAILED [  6%]
+tests/commands/test_post_release_command.py::test_usage_shows_a_before_tag_run_and_a_drift_call FAILED [ 10%]
+tests/commands/test_post_release_command.py::test_stop_rules_come_before_activation_and_name_the_four_cases PASSED [ 13%]
+tests/commands/test_post_release_command.py::test_stop_rules_name_the_drift_and_anchor_cases FAILED [ 16%]
+tests/commands/test_post_release_command.py::test_behavioral_summary_says_the_anchor_route_runs_no_install FAILED [ 20%]
+tests/commands/test_post_release_command.py::test_examples_add_a_before_tag_run_and_a_drift_call FAILED [ 23%]
+tests/commands/test_post_release_command.py::test_activation_names_the_skill_and_is_blocking PASSED [ 26%]
+tests/commands/test_post_release_command.py::test_will_not_agrees_with_the_skill_by_phrase PASSED [ 30%]
+tests/commands/test_post_release_command.py::test_never_a_worker_and_no_unattended_section PASSED [ 33%]
+tests/commands/test_post_release_command.py::test_will_not_forbids_printing_a_command_for_a_person FAILED [ 36%]
+tests/commands/test_post_release_command.py::test_related_commands_name_the_callers_and_the_repair_role_of_release FAILED [ 40%]
+tests/commands/test_post_release_command.py::test_no_source_tree_path_no_write_verb_and_no_base_flag PASSED [ 43%]
+tests/commands/test_post_release_command.py::test_history_and_installer_internals_are_gone_from_the_command PASSED [ 46%]
+tests/skills/test_release_prep_runs_post_release.py::test_post_release_command_options_name_the_new_inputs_and_hold_no_base_flag FAILED [ 50%]
+tests/skills/test_post_release_base_branch.py::test_default_branch_is_read_live_and_the_stale_pointer_is_only_a_fallback PASSED [ 53%]
+tests/skills/test_post_release_base_branch.py::test_tag_is_compared_with_the_remote_ref_never_a_bare_local_branch PASSED [ 56%]
+tests/skills/test_post_release_base_branch.py::test_an_unverified_check_is_reported_as_unverified_never_as_passed PASSED [ 60%]
+tests/skills/test_post_release_base_branch.py::test_skill_text_names_no_literal_branch PASSED [ 63%]
+tests/skills/test_post_release_base_branch.py::test_output_and_exit_lines_say_resolved_with_source PASSED [ 66%]
+tests/skills/test_post_release_base_branch.py::test_warn_line_still_ends_with_the_tag PASSED [ 70%]
+tests/skills/test_post_release_base_branch.py::test_guardrails_name_the_offline_fallback_and_ask_the_user PASSED [ 73%]
+tests/skills/test_post_release_base_branch.py::test_post_release_command_has_no_base_flag PASSED [ 76%]
+tests/docs/test_post_release_docs.py::test_the_tracked_issue_1386_evidence_cites_only_files_that_are_in_its_own_folder PASSED [ 80%]
+tests/docs/test_post_release_docs.py::test_release_prep_heading_does_not_touch_the_list_above_it PASSED [ 83%]
+tests/docs/test_post_release_docs.py::test_unreleased_entry_names_the_change_in_plain_english PASSED [ 86%]
+tests/docs/test_post_release_docs.py::test_user_guide_says_a_person_runs_it_and_it_is_never_a_worker PASSED [ 90%]
+tests/docs/test_post_release_docs.py::test_user_guide_says_what_it_writes_and_how_a_run_is_resumed PASSED [ 93%]
+tests/docs/test_post_release_docs.py::test_developer_guide_never_as_worker_list_names_post_release PASSED [ 96%]
+tests/docs/test_post_release_docs.py::test_orchestrator_page_never_worker_list_names_post_release PASSED [100%]
+
+=================================== FAILURES ===================================
+_ test_frontmatter_tools_are_unchanged_and_the_options_are_the_documented_ones _
+tests/commands/test_post_release_command.py:64: in test_frontmatter_tools_are_unchanged_and_the_options_are_the_documented_ones
+    assert _options_first_cells() == OPTION_ROWS
+E   AssertionError: assert ['<version>', '--output'] == ['<version>', '--output', '--anchor <commit>', '--since <commit>', '--protect <paths>', 'drift', '--manifest <path>', '--head <ref>']
+E     
+E     Right contains 6 more items, first extra item: '--anchor <commit>'
+E     
+E     Full diff: (-: missing in left side, +: extra in left side)
+E       [
+E           '<version>',
+E           '--output',
+E     -     '--anchor <commit>',
+E     -     '--since <commit>',
+E     -     '--protect <paths>',
+E     -     'drift',
+E     -     '--manifest <path>',
+E     -     '--head <ref>',
+E       ]
+____ test_description_and_required_input_say_before_the_tag_or_as_a_repair _____
+tests/commands/test_post_release_command.py:70: in test_description_and_required_input_say_before_the_tag_or_as_a_repair
+    assert "Runs before a version is tagged, anchored on a commit" in description
+E   assert 'Runs before a version is tagged, anchored on a commit' in '"Post-release follow-through: synchronize and create a shipped version\'s entire external surface \u2014 user docs, technical docs and install/deploy scripts (validated by real end-to-end runs). Runs AFTER the release step tags a version."'
+______________ test_usage_shows_a_before_tag_run_and_a_drift_call ______________
+tests/commands/test_post_release_command.py:82: in test_usage_shows_a_before_tag_run_and_a_drift_call
+    assert "--anchor <commit>" in usage and "--protect" in usage
+E   AssertionError: assert ('--anchor <commit>' in '\n\n```bash\n# Basic: bring the external surface of a tagged release current\n/sc:post-release v1.4.1\n\n# Send artifacts to an explicit output directory\n/sc:post-release v1.4.1 --output docs/testing/v1.4.1/\n```\n')
+_______________ test_stop_rules_name_the_drift_and_anchor_cases ________________
+tests/commands/test_post_release_command.py:111: in test_stop_rules_name_the_drift_and_anchor_cases
+    assert rule in rules, rule
+E   AssertionError: `drift` without both `--manifest` and `--head`
+E   assert '`drift` without both `--manifest` and `--head`' in '## STOP rules (checked before Activation)\n\nPrint the usage block and stop, with no write, for: no `<version>`; an unknown flag; a repeated flag; a flag with no value (`--output` needs a directory).\n'
+________ test_behavioral_summary_says_the_anchor_route_runs_no_install _________
+tests/commands/test_post_release_command.py:116: in test_behavioral_summary_says_the_anchor_route_runs_no_install
+    assert "or to the `--anchor` commit before the tag" in summary
+E   AssertionError: assert 'or to the `--anchor` commit before the tag' in '\n\nDrives three workstreams over the tagged release, each following **scan \u2192 consolidate \u2192 update \u2192 create \u2192 verify**:\n\n- **A \u2014 User documentation**, **B \u2014 Technical documentation**, **C \u2014 Install & deploy scripts** (proven by a real end-to-end run).\n\nAuto-detects **ground-up vs additive** mode from prior manifests, anchors every scan to the **tagged commit** (not the working tree), classifies the install surface into one of four classes (`vm-e2e`, `local-deploy`, `package`, `no-install-surface`), and writes a manifest that makes the next release additive. Honesty is the whole point: a documented gap or a genuinely-failing install is a correct outcome, never fabricated coverage.\n'
+_____________ test_examples_add_a_before_tag_run_and_a_drift_call ______________
+tests/commands/test_post_release_command.py:122: in test_examples_add_a_before_tag_run_and_a_drift_call
+    assert "### Before-tag run" in examples and "### Drift" in examples
+E   AssertionError: assert ('### Before-tag run' in '\n\n### Ground-up first run\n\n```bash\n/sc:post-release v1.0.0\n```\n\n### Additive follow-up with explicit output dir\n\n```bash\n/sc:post-release v1.4.1 --output docs/testing/v1.4.1/\n```\n')
+____________ test_will_not_forbids_printing_a_command_for_a_person _____________
+tests/commands/test_post_release_command.py:159: in test_will_not_forbids_printing_a_command_for_a_person
+    assert (
+E   assert 'Print a command for a person to run it: its callers start it themselves.' in '\n\n- Contain the three-workstream protocol body, lazy ref-loading instructions, return-contract fields, or the `SC:POST-RELEASE:RUN` / `SC:POST-RELEASE:RESULT` machine-readable headers \u2014 those live only in the protocol skill.\n- Fabricate coverage, expected results, or an e2e pass; mark a workstream "done" without evidence.\n- Write source/docs/scripts before the consolidated-plan gate (the two stub output files are the one named exception), or let a read-only scanner mutate the repo.\n- Commit, push, open a PR, provision a VM, or run installs against a shared/real target without confirmation (or standing authorization).\n- Stage a host repo\'s machine-generated / sync-output directories, retarget a PR at anything other than the repo\'s own `origin`, or write secrets into any artifact.\n- Run as a worker. This command is never a worker command: it is on the never-as-worker list and runs only in a person\'s own session.\n\n## Related Commands\n\n| Command | Integration | Usage |\n|---------|-------------|-------|\n| `/sc:release` | The step before this one | `/sc:release <X.Y.Z>` tags the version and merges it back; run `/sc:post-release` after it |\n| `Skill sc:post-release-protocol` | Activation target | Full Wave 0\u20135 post-release protocol |\n'
+____ test_related_commands_name_the_callers_and_the_repair_role_of_release _____
+tests/commands/test_post_release_command.py:167: in test_related_commands_name_the_callers_and_the_repair_role_of_release
+    assert "Has no docs step. Run this only as a repair after the tag" in related
+E   AssertionError: assert 'Has no docs step. Run this only as a repair after the tag' in '\n\n| Command | Integration | Usage |\n|---------|-------------|-------|\n| `/sc:release` | The step before this one | `/sc:release <X.Y.Z>` tags the version and merges it back; run `/sc:post-release` after it |\n| `Skill sc:post-release-protocol` | Activation target | Full Wave 0\u20135 post-release protocol |\n'
+_ test_post_release_command_options_name_the_new_inputs_and_hold_no_base_flag __
+tests/skills/test_release_prep_runs_post_release.py:29: in test_post_release_command_options_name_the_new_inputs_and_hold_no_base_flag
+    assert flag in table, flag
+E   AssertionError: `--anchor
+E   assert '`--anchor' in '\n\n| Flag | Required | Default | Description |\n|------|----------|---------|-------------|\n| `<version>` | Yes | \u2014 | An existing release tag (e.g. `v1.4.1`) |\n| `--output` | No | `docs/testing/<version>/` | Output directory for report and manifest |\n'
+=========================== short test summary info ============================
+FAILED tests/commands/test_post_release_command.py::test_frontmatter_tools_are_unchanged_and_the_options_are_the_documented_ones - AssertionError: assert ['<version>', '--output'] == ['<version>', '--output', '--anchor <commit>', '--since <commit>', '--protect <paths>', 'drift', '--manifest <path>', '--head <ref>']
+  
+  Right contains 6 more items, first extra item: '--anchor <commit>'
+  
+  Full diff: (-: missing in left side, +: extra in left side)
+    [
+        '<version>',
+        '--output',
+  -     '--anchor <commit>',
+  -     '--since <commit>',
+  -     '--protect <paths>',
+  -     'drift',
+  -     '--manifest <path>',
+  -     '--head <ref>',
+    ]
+FAILED tests/commands/test_post_release_command.py::test_description_and_required_input_say_before_the_tag_or_as_a_repair - assert 'Runs before a version is tagged, anchored on a commit' in '"Post-release follow-through: synchronize and create a shipped version\'s entire external surface \u2014 user docs, technical docs and install/deploy scripts (validated by real end-to-end runs). Runs AFTER the release step tags a version."'
+FAILED tests/commands/test_post_release_command.py::test_usage_shows_a_before_tag_run_and_a_drift_call - AssertionError: assert ('--anchor <commit>' in '\n\n```bash\n# Basic: bring the external surface of a tagged release current\n/sc:post-release v1.4.1\n\n# Send artifacts to an explicit output directory\n/sc:post-release v1.4.1 --output docs/testing/v1.4.1/\n```\n')
+FAILED tests/commands/test_post_release_command.py::test_stop_rules_name_the_drift_and_anchor_cases - AssertionError: `drift` without both `--manifest` and `--head`
+assert '`drift` without both `--manifest` and `--head`' in '## STOP rules (checked before Activation)\n\nPrint the usage block and stop, with no write, for: no `<version>`; an unknown flag; a repeated flag; a flag with no value (`--output` needs a directory).\n'
+FAILED tests/commands/test_post_release_command.py::test_behavioral_summary_says_the_anchor_route_runs_no_install - AssertionError: assert 'or to the `--anchor` commit before the tag' in '\n\nDrives three workstreams over the tagged release, each following **scan \u2192 consolidate \u2192 update \u2192 create \u2192 verify**:\n\n- **A \u2014 User documentation**, **B \u2014 Technical documentation**, **C \u2014 Install & deploy scripts** (proven by a real end-to-end run).\n\nAuto-detects **ground-up vs additive** mode from prior manifests, anchors every scan to the **tagged commit** (not the working tree), classifies the install surface into one of four classes (`vm-e2e`, `local-deploy`, `package`, `no-install-surface`), and writes a manifest that makes the next release additive. Honesty is the whole point: a documented gap or a genuinely-failing install is a correct outcome, never fabricated coverage.\n'
+FAILED tests/commands/test_post_release_command.py::test_examples_add_a_before_tag_run_and_a_drift_call - AssertionError: assert ('### Before-tag run' in '\n\n### Ground-up first run\n\n```bash\n/sc:post-release v1.0.0\n```\n\n### Additive follow-up with explicit output dir\n\n```bash\n/sc:post-release v1.4.1 --output docs/testing/v1.4.1/\n```\n')
+FAILED tests/commands/test_post_release_command.py::test_will_not_forbids_printing_a_command_for_a_person - assert 'Print a command for a person to run it: its callers start it themselves.' in '\n\n- Contain the three-workstream protocol body, lazy ref-loading instructions, return-contract fields, or the `SC:POST-RELEASE:RUN` / `SC:POST-RELEASE:RESULT` machine-readable headers \u2014 those live only in the protocol skill.\n- Fabricate coverage, expected results, or an e2e pass; mark a workstream "done" without evidence.\n- Write source/docs/scripts before the consolidated-plan gate (the two stub output files are the one named exception), or let a read-only scanner mutate the repo.\n- Commit, push, open a PR, provision a VM, or run installs against a shared/real target without confirmation (or standing authorization).\n- Stage a host repo\'s machine-generated / sync-output directories, retarget a PR at anything other than the repo\'s own `origin`, or write secrets into any artifact.\n- Run as a worker. This command is never a worker command: it is on the never-as-worker list and runs only in a person\'s own session.\n\n## Related Commands\n\n| Command | Integration | Usage |\n|---------|-------------|-------|\n| `/sc:release` | The step before this one | `/sc:release <X.Y.Z>` tags the version and merges it back; run `/sc:post-release` after it |\n| `Skill sc:post-release-protocol` | Activation target | Full Wave 0\u20135 post-release protocol |\n'
+FAILED tests/commands/test_post_release_command.py::test_related_commands_name_the_callers_and_the_repair_role_of_release - AssertionError: assert 'Has no docs step. Run this only as a repair after the tag' in '\n\n| Command | Integration | Usage |\n|---------|-------------|-------|\n| `/sc:release` | The step before this one | `/sc:release <X.Y.Z>` tags the version and merges it back; run `/sc:post-release` after it |\n| `Skill sc:post-release-protocol` | Activation target | Full Wave 0\u20135 post-release protocol |\n'
+FAILED tests/skills/test_release_prep_runs_post_release.py::test_post_release_command_options_name_the_new_inputs_and_hold_no_base_flag - AssertionError: `--anchor
+assert '`--anchor' in '\n\n| Flag | Required | Default | Description |\n|------|----------|---------|-------------|\n| `<version>` | Yes | \u2014 | An existing release tag (e.g. `v1.4.1`) |\n| `--output` | No | `docs/testing/<version>/` | Output directory for report and manifest |\n'
+========================= 9 failed, 21 passed in 0.22s =========================
diff --git a/src/superclaude/commands/post-release.md b/src/superclaude/commands/post-release.md
index 2a680494a..34b2fecf5 100644
--- a/src/superclaude/commands/post-release.md
+++ b/src/superclaude/commands/post-release.md
@@ -1,6 +1,6 @@
 ---
 name: post-release
-description: "Post-release follow-through: synchronize and create a shipped version's entire external surface — user docs, technical docs and install/deploy scripts (validated by real end-to-end runs). Runs AFTER the release step tags a version."
+description: "Post-release follow-through: synchronize and create a version's entire external surface: user docs, technical docs and install/deploy scripts (validated by real end-to-end runs after the tag). Runs before a version is tagged, anchored on a commit (`/sc:release-prep` starts it itself), or after it is tagged as a repair."
 category: documentation
 complexity: high
 allowed-tools: Read, Glob, Grep, Skill
@@ -12,10 +12,11 @@ personas: [scribe, devops, qa, analyzer]
 
 ## Required Input
 
-- A release `<version>` that has an existing tag (e.g. `v1.4.1`). This command runs **after** the release step tags the version.
+- A release `<version>` (e.g. `v1.4.1`) and either an existing tag (the repair run) or `--anchor <commit>` (the before-tag run).
 
 ```bash
 /sc:post-release <version> [options]
+/sc:post-release drift --manifest <path> --head <ref>
 ```
 
 ## Usage
@@ -26,26 +27,40 @@ personas: [scribe, devops, qa, analyzer]
 
 # Send artifacts to an explicit output directory
 /sc:post-release v1.4.1 --output docs/testing/v1.4.1/
+
+# Before-tag run, as release prep starts it: anchored on a commit, some files left alone
+/sc:post-release v1.4.1 --anchor <commit> --output docs/testing/v1.4.1/ --protect CHANGELOG.md,pyproject.toml
+
+# Drift: the read-only list of what changed after the docs update
+/sc:post-release drift --manifest docs/testing/v1.4.1/post-release-manifest.json --head <sha>
 ```
 
 ## Options
 
 | Flag | Required | Default | Description |
 |------|----------|---------|-------------|
-| `<version>` | Yes | — | An existing release tag (e.g. `v1.4.1`) |
+| `<version>` | Yes | none | A release version (for example `v1.4.1`): an existing tag, unless `--anchor` is given |
 | `--output` | No | `docs/testing/<version>/` | Output directory for report and manifest |
+| `--anchor <commit>` | No | none | Run before the tag, anchored on this commit |
+| `--since <commit>` | No | none | Start the delta at this commit instead of the stored anchor or the tag |
+| `--protect <paths>` | No | none | One comma-separated value; a path ending in `/` is a folder. Every agent of the run treats the listed paths as read-only |
+| `drift` | No | none | First word: run only the read-only drift list, with no wave and no write |
+| `--manifest <path>` | With `drift` | none | The manifest whose docs commit is the base of the list |
+| `--head <ref>` | With `drift` | none | The commit to compare with |
 
 ## Behavioral Summary
 
-Drives three workstreams over the tagged release, each following **scan → consolidate → update → create → verify**:
+Drives three workstreams over the release, each following **scan → consolidate → update → create → verify**:
 
 - **A — User documentation**, **B — Technical documentation**, **C — Install & deploy scripts** (proven by a real end-to-end run).
 
-Auto-detects **ground-up vs additive** mode from prior manifests, anchors every scan to the **tagged commit** (not the working tree), classifies the install surface into one of four classes (`vm-e2e`, `local-deploy`, `package`, `no-install-surface`), and writes a manifest that makes the next release additive. Honesty is the whole point: a documented gap or a genuinely-failing install is a correct outcome, never fabricated coverage.
+Auto-detects **ground-up vs additive** mode from prior manifests, anchors every scan to the **tagged commit**, or to the `--anchor` commit before the tag (never the working tree), classifies the install surface into one of four classes (`vm-e2e`, `local-deploy`, `package`, `no-install-surface`), and writes a manifest that makes the next release additive. Honesty is the whole point: a documented gap or a genuinely-failing install is a correct outcome, never fabricated coverage.
+
+With `--anchor` it runs no install and commits nothing; install proof is release testing's.
 
 ## STOP rules (checked before Activation)
 
-Print the usage block and stop, with no write, for: no `<version>`; an unknown flag; a repeated flag; a flag with no value (`--output` needs a directory).
+Print the usage block and stop, with no write, for: no `<version>` (a `drift` call takes none); an unknown flag; a repeated flag; a flag with no value (`--output` needs a directory); `drift` without both `--manifest` and `--head`; `--manifest` or `--head` without `drift`; `--anchor`, `--since`, `--protect` or `--output` together with `drift`; an `--anchor` value that is empty.
 
 ## Examples
 
@@ -61,6 +76,18 @@ Print the usage block and stop, with no write, for: no `<version>`; an unknown f
 /sc:post-release v1.4.1 --output docs/testing/v1.4.1/
 ```
 
+### Before-tag run
+
+```bash
+/sc:post-release v1.4.1 --anchor <commit> --protect CHANGELOG.md,pyproject.toml
+```
+
+### Drift
+
+```bash
+/sc:post-release drift --manifest docs/testing/v1.4.1/post-release-manifest.json --head <sha>
+```
+
 ## Activation
 
 **MANDATORY**: Before executing any protocol steps, invoke:
@@ -84,10 +111,13 @@ The full behavioral specification is in the protocol skill.
 - Commit, push, open a PR, provision a VM, or run installs against a shared/real target without confirmation (or standing authorization).
 - Stage a host repo's machine-generated / sync-output directories, retarget a PR at anything other than the repo's own `origin`, or write secrets into any artifact.
 - Run as a worker. This command is never a worker command: it is on the never-as-worker list and runs only in a person's own session.
+- Print a command for a person to run it: its callers start it themselves.
 
 ## Related Commands
 
 | Command | Integration | Usage |
 |---------|-------------|-------|
-| `/sc:release` | The step before this one | `/sc:release <X.Y.Z>` tags the version and merges it back; run `/sc:post-release` after it |
+| `/sc:release` | Has no docs step. Run this only as a repair after the tag | `/sc:release <X.Y.Z>` tags the version and merges it back |
+| `/sc:release-prep` | Runs this command itself, with `--anchor`, before its pull request opens | `/sc:release-prep <X.Y.Z>` |
+| `/sc:release-testing` | Runs the read-only `drift` route at the go decision | `/sc:release-testing` on the prep commit |
 | `Skill sc:post-release-protocol` | Activation target | Full Wave 0–5 post-release protocol |
diff --git a/tests/commands/test_post_release_command.py b/tests/commands/test_post_release_command.py
index 9eee17e18..befed8d93 100644
--- a/tests/commands/test_post_release_command.py
+++ b/tests/commands/test_post_release_command.py
@@ -11,7 +11,16 @@ ROOT = Path(__file__).resolve().parents[2]
 COMMAND = ROOT / "src/superclaude/commands/post-release.md"
 SKILL = ROOT / "src/superclaude/skills/sc-post-release-protocol/SKILL.md"
 
-OPTION_ROWS = ["<version>", "--output"]
+OPTION_ROWS = [
+    "<version>",
+    "--output",
+    "--anchor <commit>",
+    "--since <commit>",
+    "--protect <paths>",
+    "drift",
+    "--manifest <path>",
+    "--head <ref>",
+]
 # Verbs that change a repository or GitHub: the command text names none of them.
 WRITE_VERBS = ("git add", "git commit", "git push", "git tag", "gh pr create")
 
@@ -48,13 +57,32 @@ def _will_not(text: str) -> str:
     return text.split("**Will Not:**", 1)[1]
 
 
-def test_frontmatter_is_unchanged_and_the_command_adds_no_flag():
+def test_frontmatter_tools_are_unchanged_and_the_options_are_the_documented_ones():
     fields = _frontmatter()
     assert fields["name"] == "post-release"
     assert fields["allowed-tools"] == "Read, Glob, Grep, Skill"
     assert _options_first_cells() == OPTION_ROWS
 
 
+def test_description_and_required_input_say_before_the_tag_or_as_a_repair():
+    text = _text()
+    description = _frontmatter()["description"]
+    assert "Runs before a version is tagged, anchored on a commit" in description
+    assert "`/sc:release-prep` starts it itself" in description
+    assert "or after it is tagged as a repair" in description
+    assert "Runs AFTER the release step tags a version" not in description
+    required = text.split("## Required Input", 1)[1].split("\n## ", 1)[0]
+    assert "an existing tag (the repair run)" in required
+    assert "`--anchor <commit>` (the before-tag run)" in required
+    assert "runs **after** the release step tags the version" not in required
+
+
+def test_usage_shows_a_before_tag_run_and_a_drift_call():
+    usage = _text().split("## Usage", 1)[1].split("\n## ", 1)[0]
+    assert "--anchor <commit>" in usage and "--protect" in usage
+    assert "/sc:post-release drift --manifest" in usage and "--head <sha>" in usage
+
+
 def test_stop_rules_come_before_activation_and_name_the_four_cases():
     text = _text()
     stops = text.index("## STOP rules (checked before Activation)")
@@ -70,6 +98,30 @@ def test_stop_rules_come_before_activation_and_name_the_four_cases():
     assert "usage block" in rules and "no write" in rules
 
 
+def test_stop_rules_name_the_drift_and_anchor_cases():
+    text = _text()
+    stops = text.index("## STOP rules (checked before Activation)")
+    rules = text[stops : text.index("\n## ", stops + 1)]
+    for rule in (
+        "`drift` without both `--manifest` and `--head`",
+        "`--manifest` or `--head` without `drift`",
+        "`--anchor`, `--since`, `--protect` or `--output` together with `drift`",
+        "an `--anchor` value that is empty",
+    ):
+        assert rule in rules, rule
+
+
+def test_behavioral_summary_says_the_anchor_route_runs_no_install():
+    summary = _text().split("## Behavioral Summary", 1)[1].split("\n## ", 1)[0]
+    assert "or to the `--anchor` commit before the tag" in summary
+    assert "runs no install and commits nothing" in summary
+
+
+def test_examples_add_a_before_tag_run_and_a_drift_call():
+    examples = _text().split("## Examples", 1)[1].split("\n## ", 1)[0]
+    assert "### Before-tag run" in examples and "### Drift" in examples
+
+
 def test_activation_names_the_skill_and_is_blocking():
     activation = _text().split("## Activation", 1)[1].split("\n## ", 1)[0]
     assert "> Skill sc:post-release-protocol" in activation
@@ -102,10 +154,22 @@ def test_never_a_worker_and_no_unattended_section():
     assert "--unattended" not in text
 
 
-def test_related_commands_name_the_release_step_before_it():
+def test_will_not_forbids_printing_a_command_for_a_person():
+    will_not = _will_not(_text())
+    assert (
+        "Print a command for a person to run it: its callers start it themselves."
+        in will_not
+    )
+
+
+def test_related_commands_name_the_callers_and_the_repair_role_of_release():
     related = _text().split("## Related Commands", 1)[1]
-    assert "/sc:release" in related
+    assert "Has no docs step. Run this only as a repair after the tag" in related
+    assert "`/sc:release-prep`" in related and "with `--anchor`" in related
+    assert "`/sc:release-testing`" in related and "read-only `drift` route" in related
     assert "Skill sc:post-release-protocol" in related
+    # `docs/testing/release/G06-pr-git-closeout.md` counts this string at least twice
+    assert _text().count("Skill sc:post-release-protocol") >= 2
 
 
 def test_no_source_tree_path_no_write_verb_and_no_base_flag():
diff --git a/tests/skills/test_release_prep_runs_post_release.py b/tests/skills/test_release_prep_runs_post_release.py
new file mode 100644
index 000000000..e6649e133
--- /dev/null
+++ b/tests/skills/test_release_prep_runs_post_release.py
@@ -0,0 +1,30 @@
+"""Text contract across the release skills: release prep runs post-release itself (issue 1374).
+
+Every case reads only files that are tracked in the repository (installed command and skill text),
+never `.dev/`. The cases are numbered as in the design: the options table of the post-release
+command (case 7) comes first; the other cases are added by the task that changes their text.
+"""
+
+from pathlib import Path
+
+ROOT = Path(__file__).resolve().parents[2]
+POST_RELEASE_COMMAND = ROOT / "src/superclaude/commands/post-release.md"
+
+
+def _post_release_options_table() -> str:
+    text = POST_RELEASE_COMMAND.read_text(encoding="utf-8")
+    return text.split("## Options", 1)[1].split("\n## ", 1)[0]
+
+
+def test_post_release_command_options_name_the_new_inputs_and_hold_no_base_flag():
+    table = _post_release_options_table()
+    for flag in (
+        "`--anchor",
+        "`--since",
+        "`--protect",
+        "`drift`",
+        "`--manifest",
+        "`--head",
+    ):
+        assert flag in table, flag
+    assert "--base" not in POST_RELEASE_COMMAND.read_text(encoding="utf-8")

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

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
