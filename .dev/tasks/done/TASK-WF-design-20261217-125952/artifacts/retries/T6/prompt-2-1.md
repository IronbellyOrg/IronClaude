40ad2896db86826c77ee7cfcaf84bacac0bdcf0f
Review one task for spec compliance.

Task brief: ## Task 6: Update the post-release skill text and its refs

Depends on: Task 5

Section 5.1 (skill, refs and eval rows) and section 4. Edit `src/superclaude/skills/sc-post-release-protocol/SKILL.md`: frontmatter `argument-hint`; Triggers and Purpose text; the Files table row for `scripts/resolve.py`; Wave 0 (a "Which route" paragraph; the `anchor` word table; the `TAG_MISSING` row and the error row that repeat "run this after it" drop that clause; a new WARN bullet for the anchor route; the baseline call line); Wave 1 (anchor-route steps, the diff base rule, a missing anchor object means ground-up, the baseline's own outputs left out of the delta); Wave 2 (the `stub` call gets `--anchor` and `--since`; the RUN header gains `anchor_kind:`, `anchor_commit:`, `since:`); Wave 3 (protect paths are read-only for every scanner and writer, a needed change is a gap); Wave 4 workstream C on the anchor route (no install, edits outside protected paths, the install-proof sentence, `c_e2e_result: not-applicable`, the manifest note); Wave 5 (the two new `finish` refusals); a new "Drift route" section; Outputs; Boundaries and Guardrails. In the error table extend the existing "`finish` is refused" row with the two new refusals instead of adding a row, write no `|` inside any cell, and keep exactly one line starting `**Output:** resolved tag` and one starting `**Exit criteria:** tag anchored`. Leave the Wave 1 "Anchor the scan to the tagged commit" paragraph and the guardrail line that names `git add` word for word (two rows of `tests/skills/test_worker_contract.py` are keyed by their exact text) and put every new sentence on new lines. Edit `refs/additive-diff.md` and `refs/workstream-playbook.md` as section 5.1 lists. Read `refs/golden-rule-evidence.md` and `refs/fan-out-pattern.md` again: the second tells writers to prefer a git worktree per writer, which conflicts with the anchor route keeping edits in the caller's working tree, so add one sentence there or in the skill that on the anchor route writers edit the caller's working tree and make no worktree. Read `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` (cases PRC1, PRC2, PRC4, PRC5) and change a case only if it asserts tag-only text. Update `tests/skills/test_post_release_contract.py` (pin the anchor route, the Drift route section, the protect rule, the install-proof sentence, the new refusals and the RUN header fields, and add a pin that the `TAG_MISSING` row no longer says "run this after it"; its existing three-phrase pin stays) and the comment of `test_post_release_command_has_no_base_flag` in `tests/skills/test_post_release_base_branch.py`. Add the second half of cross-skill case 9 to `tests/skills/test_release_prep_runs_post_release.py`: the post-release command text says a path ending in `/` is a folder.

Acceptance criteria:
- The skill text has the anchor route, the diff base rule, the protect rule, the workstream C anchor-route sentence, the Drift route section and the new error text exactly as sections 4 and 5.1 say, and `scripts/resolve.py` is described with its new subcommands.
- No literal branch word (`main`, `master`, `integration`) appears in the skill text; the line ending "then continue, anchored to the tag" is still one line; "pre-tag" appears nowhere; the two worker-contract rows for the post-release skill still match without a key change.
- `uv run pytest tests/skills/test_post_release_contract.py tests/skills/test_post_release_base_branch.py tests/skills/test_post_release_manifest.py tests/skills/test_post_release_resolve.py tests/skills/test_worker_contract.py tests/commands/test_post_release_command.py tests/skills/test_release_prep_runs_post_release.py -v` passes; the new pins fail on the unchanged text and pass after the change.
- `uv run pytest tests/unit/test_cli_install.py -v` passes unchanged (no file was added to the skill folder).
- The eval suite file is unchanged unless a case asserted tag-only text, and any change is named in the pull request.

AC ids (in source order):
T6.AC1: The skill text has the anchor route, the diff base rule, the protect rule, the workstream C anchor-route sentence, the D
T6.AC2: No literal branch word (`main`, `master`, `integration`) appears in the skill text; the line ending "then continue, anch
T6.AC3: `uv run pytest tests/skills/test_post_release_contract.py tests/skills/test_post_release_base_branch.py tests/skills/tes
T6.AC4: `uv run pytest tests/unit/test_cli_install.py -v` passes unchanged (no file was added to the skill folder).
T6.AC5: The eval suite file is unchanged unless a case asserted tag-only text, and any change is named in the pull request.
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
Start sha: 40ad2896db86826c77ee7cfcaf84bacac0bdcf0f
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-green.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-green.log
new file mode 100644
index 000000000..b3d69fdd9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-green.log
@@ -0,0 +1,85 @@
+# T6 green run (after the fix pass)
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collected 2632 items
+
+tests/skills/test_post_release_contract.py ............................. [  1%]
+........................................................................ [  3%]
+..................                                                       [  4%]
+tests/skills/test_post_release_base_branch.py ........                   [  4%]
+tests/skills/test_post_release_manifest.py ............................. [  5%]
+..............................................                           [  7%]
+tests/skills/test_post_release_resolve.py .............................. [  8%]
+.........                                                                [  9%]
+tests/skills/test_post_release_anchor.py ............................... [ 10%]
+.......................                                                  [ 11%]
+tests/skills/test_worker_contract.py ................................... [ 12%]
+........................................................................ [ 15%]
+........................................................................ [ 18%]
+........................................................................ [ 20%]
+........................................................................ [ 23%]
+........................................................................ [ 26%]
+........................................................................ [ 28%]
+........................................................................ [ 31%]
+........................................................................ [ 34%]
+........................................................................ [ 37%]
+........................................................................ [ 39%]
+........................................................................ [ 42%]
+........................................................................ [ 45%]
+........................................................................ [ 48%]
+........................................................................ [ 50%]
+........................................................................ [ 53%]
+........................................................................ [ 56%]
+........................................................................ [ 59%]
+........................................................................ [ 61%]
+........................................................................ [ 64%]
+........................................................................ [ 67%]
+...................................................................      [ 69%]
+tests/commands/test_post_release_command.py ..............               [ 70%]
+tests/skills/test_release_prep_runs_post_release.py ..                   [ 70%]
+tests/unit/test_cli_install.py ......................................... [ 71%]
+.....................................................                    [ 73%]
+tests/docs/test_branch_protection_rulesets.py ....s....................  [ 74%]
+tests/docs/test_chrome_devtools_mcp_removed.py .                         [ 74%]
+tests/docs/test_onboarding_deck.py ...                                   [ 75%]
+tests/docs/test_post_release_docs.py .......                             [ 75%]
+tests/docs/test_private_repo_protection_decision.py .................... [ 76%]
+....                                                                     [ 76%]
+tests/docs/test_release_procedure.py ................................... [ 77%]
+.............................................                            [ 79%]
+tests/docs/test_retired_docs_absent.py ..                                [ 79%]
+tests/docs/test_tavily_doc_alignment.py .....                            [ 79%]
+tests/docs/test_watcher_docs_wording.py .......                          [ 79%]
+tests/docs/test_watcher_runbook_unified.py ........                      [ 80%]
+tests/core/test_claude_md_routing_block.py ......                        [ 80%]
+tests/core/test_claude_md_worktree_rule.py .....                         [ 80%]
+tests/core/test_codegraph_guide.py .................                     [ 81%]
+tests/core/test_default_branch_agreement.py .                            [ 81%]
+tests/core/test_how_we_work_routing_table.py ........................... [ 82%]
+........................................................................ [ 84%]
+.......................                                                  [ 85%]
+tests/core/test_how_we_work_worktree_policy.py ......................... [ 86%]
+........................................................................ [ 89%]
+...........                                                              [ 89%]
+tests/core/test_orca_session_launch_guidance.py .....                    [ 90%]
+tests/core/test_pr_template_launch_contexts.py ..                        [ 90%]
+tests/core/test_project_claude_md_absolute_rules.py .................... [ 90%]
+.......................                                                  [ 91%]
+tests/core/test_research_config.py ....                                  [ 92%]
+tests/core/test_research_routing_rule.py ...                             [ 92%]
+tests/recommend/test_best_model.py ........                              [ 92%]
+tests/recommend/test_cache.py ...............                            [ 93%]
+tests/recommend/test_cli_registration.py ....                            [ 93%]
+tests/recommend/test_dispatch.py ...............                         [ 93%]
+tests/recommend/test_eval_pipeline.py .....                              [ 93%]
+tests/recommend/test_plugin_eval.py ........                             [ 94%]
+tests/recommend/test_routing_refresh.py ................................ [ 95%]
+........................................................................ [ 98%]
+.......................................                                  [ 99%]
+tests/recommend/test_telemetry.py .........                              [100%]
+
+======================= 2631 passed, 1 skipped in 36.35s =======================
diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-red-fix.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-red-fix.log
new file mode 100644
index 000000000..24aec23b5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-red-fix.log
@@ -0,0 +1,9 @@
+# T6 red run of the fix pass: SKILL.md restored to the reviewed tree e104d92a7a8b95b843ee24932b5ee76e0b5bfd64 for this run only
+tests/skills/test_post_release_contract.py::test_the_additive_bullet_and_the_baseline_bullet_use_the_one_diff_base FAILED [100%]
+
+=================================== FAILURES ===================================
+E   assert "compute the delta from the diff base to this release's ref" in '- **Additive (subsequent runs)** \u2014 `FOUND`: a complete manifest names a tag below `<version>`. Judge the baseline tag f
+/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/tests/skills/test_post_release_contract.py:808: assert "compute the delta from the diff base to this release's ref" in '- 
+=========================== short test summary info ============================
+FAILED tests/skills/test_post_release_contract.py::test_the_additive_bullet_and_the_baseline_bullet_use_the_one_diff_base - assert "compute the delta from the diff base to this release's ref" in '- **
+====================== 1 failed, 118 deselected in 1.06s =======================
diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-red-summary.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-red-summary.log
new file mode 100644
index 000000000..9ba0ffd9a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-red-summary.log
@@ -0,0 +1,34 @@
+# T6 red run summary: the FAILED lines and the totals of ./artifacts/t6-red.log (the full by-name log), run on the start text of the skill and refs
+tests/skills/test_post_release_contract.py::test_skill_names_every_helper_subcommand_with_its_call[anchor <version> --commit] FAILED
+tests/skills/test_post_release_contract.py::test_skill_names_every_helper_subcommand_with_its_call[drift --manifest] FAILED
+tests/skills/test_post_release_contract.py::test_baseline_is_the_tag_of_a_prior_manifest FAILED
+tests/skills/test_post_release_contract.py::test_the_front_matter_and_the_files_table_name_the_anchor_and_drift_forms FAILED
+tests/skills/test_post_release_contract.py::test_triggers_and_purpose_say_release_prep_starts_it_before_the_tag FAILED
+tests/skills/test_post_release_contract.py::test_wave_zero_picks_the_route_and_calls_anchor_instead_of_tag_on_the_anchor_route FAILED
+tests/skills/test_post_release_contract.py::test_wave_zero_says_what_each_anchor_word_causes[ANCHOR_OK] FAILED
+tests/skills/test_post_release_contract.py::test_wave_zero_says_what_each_anchor_word_causes[ANCHOR_BAD_REF] FAILED
+tests/skills/test_post_release_contract.py::test_wave_zero_says_what_each_anchor_word_causes[ANCHOR_WRONG_VERSION] FAILED
+tests/skills/test_post_release_contract.py::test_wave_zero_says_what_each_anchor_word_causes[ANCHOR_VERSION_UNKNOWN] FAILED
+tests/skills/test_post_release_contract.py::test_a_missing_tag_no_longer_tells_the_reader_to_run_this_after_the_release_step FAILED
+tests/skills/test_post_release_contract.py::test_the_anchor_route_has_its_own_warn_that_ends_with_the_commit FAILED
+tests/skills/test_post_release_contract.py::test_the_baseline_call_names_the_new_diff_base_and_the_stored_anchor_keys FAILED
+tests/skills/test_post_release_contract.py::test_wave_one_reads_the_anchor_commit_with_git_show_and_never_checks_it_out FAILED
+tests/skills/test_post_release_contract.py::test_the_diff_base_rule_is_in_order_and_a_missing_anchor_object_means_ground_up FAILED
+tests/skills/test_post_release_contract.py::test_the_stub_call_passes_the_anchor_and_the_run_header_records_it FAILED
+tests/skills/test_post_release_contract.py::test_protected_paths_are_read_only_for_every_agent_and_a_needed_change_is_a_gap FAILED
+tests/skills/test_post_release_contract.py::test_workstream_c_on_the_anchor_route_runs_no_install_and_hands_the_proof_over FAILED
+tests/skills/test_post_release_contract.py::test_wave_five_lists_the_two_anchor_refusals_of_finish FAILED
+tests/skills/test_post_release_contract.py::test_the_drift_route_is_its_own_section_after_wave_five_and_before_outputs FAILED
+tests/skills/test_post_release_contract.py::test_error_table_has_a_row_for_each_anchor_and_drift_path[`ANCHOR_BAD_REF`] FAILED
+tests/skills/test_post_release_contract.py::test_error_table_has_a_row_for_each_anchor_and_drift_path[`ANCHOR_WRONG_VERSION`] FAILED
+tests/skills/test_post_release_contract.py::test_error_table_has_a_row_for_each_anchor_and_drift_path[`ANCHOR_VERSION_UNKNOWN`] FAILED
+tests/skills/test_post_release_contract.py::test_error_table_has_a_row_for_each_anchor_and_drift_path[`anchor_check=OBJECT_MISSING`] FAILED
+tests/skills/test_post_release_contract.py::test_error_table_has_a_row_for_each_anchor_and_drift_path[A protected path needs a change] FAILED
+tests/skills/test_post_release_contract.py::test_error_table_has_a_row_for_each_anchor_and_drift_path[`DRIFT_UNKNOWN`] FAILED
+tests/skills/test_post_release_contract.py::test_the_finish_row_names_the_two_anchor_refusals FAILED
+tests/skills/test_post_release_contract.py::test_boundaries_and_guardrails_name_the_anchor_route FAILED
+tests/skills/test_post_release_contract.py::test_the_fan_out_ref_says_anchor_route_writers_make_no_worktree FAILED
+tests/skills/test_post_release_contract.py::test_the_additive_ref_has_the_diff_base_section_and_the_anchor_keys FAILED
+tests/skills/test_post_release_contract.py::test_the_playbook_hands_the_install_proof_over_on_the_anchor_route FAILED
+tests/commands/test_post_release_command.py::test_will_not_agrees_with_the_skill_by_phrase FAILED
+======================= 32 failed, 1746 passed in 8.47s ========================
diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 4cd22bdbc..54ad20e76 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -1,8 +1,8 @@
 ---
 name: sc:post-release-protocol
-description: "Post-release follow-through protocol backing the /sc:post-release command. Synchronizes and creates a shipped version's entire EXTERNAL SURFACE — user docs, technical docs and install/deploy scripts (validated by real end-to-end runs) — so a freshly tagged release is fully documented and installable by a brand-new user. Invoked ONLY by /sc:post-release (e.g. /sc:post-release v1.4.1)."
+description: "Post-release follow-through protocol backing the /sc:post-release command. Synchronizes and creates a version's entire EXTERNAL SURFACE: user docs, technical docs and install/deploy scripts (validated by real end-to-end runs after the tag), so a release is fully documented and installable by a brand-new user. Runs before the tag, anchored on a commit (release prep starts it), or after the tag as a repair. Invoked ONLY by /sc:post-release (e.g. /sc:post-release v1.4.1)."
 allowed-tools: Read, Glob, Grep, Edit, Write, Bash, Task, Skill
-argument-hint: "<version> — an existing release tag (e.g. v1.4.1). Optional: --output <dir>"
+argument-hint: "<version> (e.g. v1.4.1): an existing tag, unless --anchor <commit> is given. Optional: --output <dir>, --since <commit>, --protect <paths>. Or: drift --manifest <path> --head <ref>"
 ---
 
 <!-- Extended metadata (for documentation, not parsed):
@@ -32,13 +32,14 @@ actions are confirmed first (see Boundaries + Guardrails).
 Activation conditions:
 
 - User runs `/sc:post-release <version>` in Claude Code (primary invocation surface).
-- Any flags (`--output <dir>`) are passed through from the command.
+- `/sc:release-prep` runs `/sc:post-release <version> --anchor <commit> ...` itself, before the tag.
+- Any flags (`--output <dir>`, `--anchor <commit>`, `--since <commit>`, `--protect <paths>`) and the `drift` form are passed through from the command.
 
 Do NOT invoke this skill directly. Use the `/sc:post-release` command.
 
 ## Purpose & Identity
 
-The release step tags the version and merges the release back into the default branch. This protocol is the **follow-through**: it brings the release's *external surface* — everything a user, operator, or sysop touches — into agreement with what actually shipped, and creates whatever is missing.
+Release prep runs this protocol before the tag, anchored on a commit; after the tag it is the repair run. It is the **follow-through**: it brings the release's *external surface* (everything a user, operator, or sysop touches) into agreement with what actually ships, and creates whatever is missing.
 
 Concretely it drives three workstreams:
 
@@ -55,6 +56,7 @@ A release is not done when the tag lands. It's done when a stranger can find the
 Three design choices make this reliable rather than theatrical:
 
 1. **Scan before you write, from the real code — never from memory, and from the *right* code.** Every claim about a feature, a flag, an expected result, or an install step is derived from source, `--help` output, or a real run. Docs written from memory are how staleness enters. Just as important: derive the surface from **the version's tagged commit, not whatever happens to be in the working tree.** A working tree can be ahead of (or behind) the release you're documenting; testing `<version>` against the wrong tree silently mis-targets the whole run. When the tree and tag diverge, that divergence is itself a finding worth surfacing.
+   The version's anchor is its tag or, before the tag exists, the `--anchor` commit: the surface comes from that commit and never from the working tree.
 2. **Fan out to go deep, consolidate before you touch anything.** Read-only scanner agents build the inventory in parallel; a consolidator produces the coverage matrix and gap list; only then do writer agents create files. This keeps any one agent from having to hold the whole surface in context, and it gates all file creation behind a reviewed plan.
 3. **Evidence and honesty are the whole point** (the release "golden rule"). A documented gap or a script that genuinely doesn't work *yet* is a **correct** outcome — report it. Never fabricate coverage, expected results, or an e2e pass. See `refs/golden-rule-evidence.md`; it governs every workstream and overrides any pressure to look complete.
 
@@ -66,9 +68,9 @@ Paths are relative to `<skill base>` (the folder that holds this `SKILL.md`; Wav
 
 | File | What it is | Loaded or used when |
 |---|---|---|
-| `scripts/resolve.py` | The helper: tag identity, lineage, the baseline manifest, and the stub and finish of the two output files. It is run, never read into context. | Called from Wave 0 on, as `uv run --no-project python "<skill base>/scripts/resolve.py" <subcommand>` |
+| `scripts/resolve.py` | The helper: tag identity, lineage, the `anchor` commit check, the baseline manifest, the stub and finish of the two output files, and the read-only `drift` list. It is run, never read into context. | Called from Wave 0 on, as `uv run --no-project python "<skill base>/scripts/resolve.py" <subcommand>` |
 | `templates/post-release-report.md` | Report template; its first line is the run status | Copied by `stub` at the end of Wave 2, filled in Wave 5 |
-| `templates/post-release-manifest.json` | Manifest template (schema 2: `status`, `lineage`) | Copied by `stub` at the end of Wave 2, filled in Wave 5 |
+| `templates/post-release-manifest.json` | Manifest template (schema 2: `status`, `lineage`, `anchor_kind`, `anchor_commit`, `since`) | Copied by `stub` at the end of Wave 2, filled in Wave 5 |
 | `refs/golden-rule-evidence.md` | The honesty discipline that governs every workstream | Wave 0, once, up front; read again in Wave 5 for the honesty check |
 | `refs/fan-out-pattern.md` | The scanner, consolidator and writer team, and the read-only scanner rules | Wave 3, before the first scan |
 | `refs/workstream-playbook.md` | Per-workstream scan partitions, gap criteria and acceptance; `#workstream-c` for install classification | Waves 2, 3 and 4, for each workstream you run |
@@ -78,7 +80,9 @@ Paths are relative to `<skill base>` (the folder that holds this `SKILL.md`; Wav
 
 ## Wave 0: Prerequisites & Inputs
 
-**Entry criteria:** the `/sc:post-release` command has invoked this skill with a `<version>` argument (and optional `--output <dir>`).
+**Entry criteria:** the `/sc:post-release` command has invoked this skill with a `<version>` argument (and optional `--output <dir>`, `--anchor <commit>`, `--since <commit>`, `--protect <paths>`), or with the `drift` form.
+
+**Which route.** The first word `drift` is the Drift route (the section after Wave 5): it has no waves. `--anchor <commit>` is the anchor route: the release is not tagged yet and the scan is anchored on that commit. Neither is the tag route, the one the rest of this skill describes unless it says otherwise. `--since <commit>` and `--protect <paths>` apply to the anchor route and the tag route; in `--protect`, a path ending in `/` is a folder.
 
 **Resolve inputs:**
 
@@ -90,18 +94,28 @@ Paths are relative to `<skill base>` (the folder that holds this `SKILL.md`; Wav
 | `TAG_OK` | Continue: local and origin name the same commit. |
 | `TAG_ORIGIN_ONLY` | Continue: Wave 1 fetches that one tag, by itself. |
 | `TAG_LOCAL_UNVERIFIED` | Continue, but origin could not be reached, so the tag is checked against the local copy only: record the lineage as unverified. |
-| `TAG_MISSING` | STOP and say: "No tag `<version>` found locally or on origin (tags are matched by exact name, with the leading `v`). The release step creates the tag and merges it back; run this after it." A partial name never counts: when the line carries `similar`, list those longer names that merely start with `<version>` and never pick one. |
+| `TAG_MISSING` | STOP and say: "No tag `<version>` found locally or on origin (tags are matched by exact name, with the leading `v`). A tag run needs the tag. A release that is not tagged yet is started by release prep, which passes `--anchor`." A partial name never counts: when the line carries `similar`, list those longer names that merely start with `<version>` and never pick one. |
 | `TAG_LOCAL_ONLY` | STOP with "tag exists only locally": origin answered and lacks it. |
 | `TAG_UNREACHABLE` | STOP with "tag not found locally and origin could not be reached". |
 | `TAG_DIFFERS` | STOP before any scan or write, with a named release-integrity finding that gives both commits (`local_commit` and `origin_commit`): the local tag is not the published tag, so a scan would document the wrong code. The run and its agents never retarget, move or delete the tag; which commit is right is the owner's decision. |
 | `TAG_BAD_NAME` | STOP: `<version>` is not a valid tag name. |
 
+- **Anchor route:** instead of `tag <version>`, call `uv run --no-project python "<skill base>/scripts/resolve.py" anchor <version> --commit <anchor>` and act on its word:
+
+| Word | What the run does |
+|---|---|
+| `ANCHOR_OK` | Continue: the commit is real and holds this version; the line carries `commit=`, `version=` and `lineage=` (`passed`, `failed` or `unverified`, with `reason=` when unverified). |
+| `ANCHOR_BAD_REF` | STOP: the value is not a commit. |
+| `ANCHOR_WRONG_VERSION` | STOP: the commit holds another version; give `found=`. |
+| `ANCHOR_VERSION_UNKNOWN` | Continue and record a release-integrity finding: nothing but the caller ties the commit to this release. |
+
 - **STOP** if no `<version>` argument is given — the protocol has no target release to work from.
 - **STOP** if the helper cannot run: `uv` is not installed, or `scripts/resolve.py` is missing, or it prints no `RESOLVE` line. Say which. Tag identity, lineage, the baseline and the stub are never decided by hand instead.
 - **Before `audit.log` is open** a stop writes nothing: every STOP of this wave leaves no `audit.log`, no stub and no new directory, and is stated in chat only. Once `audit.log` is open (the end of this wave), a stop appends the final aborted line (see "audit.log lifecycle").
 - **WARN** (and record as a release-integrity finding) if the resolved tag is not an ancestor of the mainline, or the working tree's version metadata disagrees with the tag — then continue, anchored to the tag.
+- **WARN** on the anchor route (and record as a release-integrity finding) if the `anchor` line says `lineage=failed` or `ANCHOR_VERSION_UNKNOWN`, or the working tree's version metadata disagrees with the anchor commit's, then continue, anchored to the commit.
 - **WARN** if the output-directory convention is ambiguous — confirm, else use the default and state where artifacts landed.
-- **Detect previous release tag** (for additive mode): call `uv run --no-project python "<skill base>/scripts/resolve.py" baseline <version> --output <output-dir>` (Wave 1 calls it again with the default branch). Among prior manifests that name a `tag` it takes the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field); only a manifest whose `status` is `complete` can be a baseline (`refs/additive-diff.md`, "Which manifest is a baseline"). `FOUND tag=<t> path=<p>`: read that manifest as the baseline state and record its tag as `<prev_tag>`; the diff uses `<prev_tag>..<this_tag>`; the `tag_check=` word on that line says whether that tag can be used as the diff base, and Wave 1 acts on it. `NONE`: there is no baseline and the run is ground-up.
+- **Detect previous release tag** (for additive mode): call `uv run --no-project python "<skill base>/scripts/resolve.py" baseline <version> --output <output-dir>` (Wave 1 calls it again with the default branch). Among prior manifests that name a `tag` it takes the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field); only a manifest whose `status` is `complete` can be a baseline (`refs/additive-diff.md`, "Which manifest is a baseline"). `FOUND tag=<t> path=<p>`: read that manifest as the baseline state and record its tag as `<prev_tag>`; the diff uses `<prev_base>..<this_ref>` (`<prev_base>` is the diff base of Wave 1; `<this_ref>` is this release's tag, or its anchor commit before the tag); the line also carries `anchor_commit=` and `anchor_check=` when that manifest stores an anchor; the `tag_check=` word on that line says whether that tag can be used as the diff base, and Wave 1 acts on it. `NONE`: there is no baseline and the run is ground-up.
 - **Locate release artifacts** for this version: PRD/TDD/spec under the discovered release directory (commonly `.dev/releases/current/<version>/` or `.dev/releases/complete/<version>/`), plus `CHANGELOG.md` and `RELEASES.md` if present. Release dirs may be **tag-fuzzy** — a dir named `v1.3` for tag `v1.3.0`, or `v1-MVP` for the first GA — and may all live under `current/` (no `complete/`). If no per-version dir maps to the tag, treat `CHANGELOG.md` + `RELEASES.md` (and the version's section within them) as the release-intent source rather than assuming there is none.
 
 **Golden-rule honesty discipline:** acknowledge up front (load `refs/golden-rule-evidence.md` once) that this protocol never fabricates coverage, expected results, or an e2e pass; a documented gap is a correct outcome.
@@ -126,15 +140,19 @@ Work through these steps in order. Each is a separate decision, and the script a
 3. **Anchor the scan to the tagged commit.** Read the release's code surface **at the tag**, never in the current working tree, which can be ahead of or behind the release: `git show <tag>:<path>`, `git ls-tree <tag>`, or a checkout of the tag in a temporary directory (`git worktree add`, or `git archive`). Remove such a checkout with `git worktree remove` after the scan. It comes after the two steps above because only `lineage` fetches a tag that exists only on origin.
 4. **Check the version metadata.** Read the version fields of the packaging manifests at the tag (`git show <tag>:<path>`) and in the working tree, and compare them with `<version>`. A disagreement is a release-integrity finding, reported before proceeding; the run goes on from the tag.
 
+**Anchor route.** Steps 1 to 4 change as follows. Step 1 is the `lineage=` of the `anchor` line of Wave 0 (`passed`, `failed` or `unverified`, with its `reason=`): do not call `lineage`, because nothing is fetched by tag. Step 2 does not apply. Step 3 reads the code at the anchor commit, never in the working tree: `git show <anchor>:<path>` and `git ls-tree <anchor>`, with no checkout of any kind on this route. Step 4 is already done by `anchor`.
+
 ### Two run modes (auto-detect — do not ask)
 
 Detect the mode from whether a usable earlier manifest exists for this repo. Call `uv run --no-project python "<skill base>/scripts/resolve.py" baseline <version> --output <output-dir> --default-branch <default-branch>`, with the `default_branch=` of step 1 (add `--also <release-dir>` for each discovered release directory, which can hold a manifest too). It searches `.dev/releases/**`, `docs/testing/**`, the output directory and each `--also` directory for `post-release-manifest.json`, skips a manifest that names no tag, is broken or is `incomplete`, and counts what it skipped (`skipped_incomplete`, `skipped_no_tag`, `skipped_bad_json`, `skipped_unordered`). Its answer replaces the one from Wave 0: `behind` is known now, and an `--also` directory can add a manifest the first call could not see.
 
 - **Ground-up (first run)** — `NONE`: no complete manifest names a tag below `<version>`. Treat the whole external surface as needing a from-scratch pass across all three workstreams.
-- **Additive (subsequent runs)** — `FOUND`: a complete manifest names a tag below `<version>`. Judge the baseline tag first, the way the release tag is judged: the line carries `tag_check=` with a tag word, and the run acts on it. `TAG_OK`: the local baseline tag is the published tag; go on. `TAG_ORIGIN_ONLY`: only origin has it (a `git clone --no-tags` checkout has the manifest but not the tag), so call `uv run --no-project python "<skill base>/scripts/resolve.py" lineage <prev_tag>` before the diff; it fetches that one tag by itself, never with `--tags`, and the tag is local when its line carries a `tag_commit=` other than `-` (ignore that line's `PASSED`, `FAILED` or `UNVERIFIED` word, which is about `<prev_tag>` and is never recorded as this release's lineage). `TAG_DIFFERS`: the local baseline tag is not the published tag, so a diff from it can omit or misattribute changes: report a release-integrity finding that gives both commits (`local_commit` and `origin_commit` on the line); the run never moves, retargets or deletes the tag. `TAG_LOCAL_UNVERIFIED`: origin could not be reached, so the local baseline tag cannot be shown to be the published tag (it may have been moved) and is not used. When the baseline tag is not usable (`TAG_DIFFERS`, `TAG_LOCAL_UNVERIFIED`, any other `TAG_*` word, or a fetch that left no local tag), the run is ground-up, `<prev_tag>` is recorded as none, and the report header says the baseline tag from `path=` was not usable, with that word and any `fetch_error=`. Otherwise compute the delta between that baseline tag and this one and do **incremental** updates only. Do **not** rewrite unchanged docs/scripts. The additive procedure — how to diff code + release PRD/TDD, map the delta to workstreams, and reconcile the manifest — is in `refs/additive-diff.md`.
+- **Additive (subsequent runs)** (`FOUND`): a complete manifest names a tag below `<version>`. Judge the baseline tag first, the way the release tag is judged: the line carries `tag_check=` with a tag word, and the run acts on it. `TAG_OK`: the local baseline tag is the published tag; go on. `TAG_ORIGIN_ONLY`: only origin has it (a `git clone --no-tags` checkout has the manifest but not the tag), so call `uv run --no-project python "<skill base>/scripts/resolve.py" lineage <prev_tag>` before the diff; it fetches that one tag by itself, never with `--tags`, and the tag is local when its line carries a `tag_commit=` other than `-` (ignore that line's `PASSED`, `FAILED` or `UNVERIFIED` word, which is about `<prev_tag>` and is never recorded as this release's lineage). `TAG_DIFFERS`: the local baseline tag is not the published tag, so a diff from it can omit or misattribute changes: report a release-integrity finding that gives both commits (`local_commit` and `origin_commit` on the line); the run never moves, retargets or deletes the tag. `TAG_LOCAL_UNVERIFIED`: origin could not be reached, so the local baseline tag cannot be shown to be the published tag (it may have been moved) and is not used. When the baseline tag is not usable (`TAG_DIFFERS`, `TAG_LOCAL_UNVERIFIED`, any other `TAG_*` word, or a fetch that left no local tag) and neither `--since` nor a stored anchor whose line says `anchor_check=OBJECT_OK` gives another base (see "The diff base" below), the run is ground-up, `<prev_tag>` is recorded as none, and the report header says the baseline tag from `path=` was not usable, with that word and any `fetch_error=`. Otherwise compute the delta from the diff base to this release's ref and do **incremental** updates only. Do **not** rewrite unchanged docs/scripts. The additive procedure (how to diff code + release PRD/TDD, map the delta to workstreams, and reconcile the manifest) is in `refs/additive-diff.md`.
 
 `behind=<n>` is how many commits `refs/remotes/origin/<default-branch>` has that this checkout's `HEAD` lacks. When it is more than 0, newer manifests may exist on the default branch that this checkout cannot see (typical when the run starts from an old branch): say so in the report header. `behind=unknown` means the count could not be made: say that instead. State the detected mode and the evidence for it (the `path=` of the manifest, or `NONE` with its `reason=` → ground-up) in the report's header, with the skipped counts. When in genuine doubt, prefer ground-up for a workstream (a full pass is safe; a skipped delta is a silent gap).
 
+**The diff base.** It is, in order: `--since` when given; else the baseline's stored `anchor_commit` when its line says `anchor_check=OBJECT_OK`; else the baseline tag when the line's tag word (`tag_check`) says it can be used; else the run is ground-up. A stored anchor whose object is missing (`anchor_check=OBJECT_MISSING`: a hand rebase or a squash can orphan one) makes that workstream ground-up, never a diff from the tag, because the tag's tree already holds every release-testing fix and a diff from it would skip what merged between the old anchor and the tag. The baseline manifest's own `updated` and `created` paths and its output folder are left out of the delta, so the previous sync's own edits are not new delta every release. The ordering key stays the manifest's `tag` field (the anchor route writes it as `<version>`), never its `version` field.
+
 **Output:** resolved tag + default branch (resolved live, with its source) + chosen run-mode (ground-up vs additive) + located release artifacts + the lineage result (`passed`, `failed` or `unverified`).
 
 **Exit criteria:** tag anchored, default branch resolved and its source recorded, run-mode ground-up vs additive chosen with stated evidence, release artifacts located.
@@ -172,6 +190,8 @@ Record the chosen class and the evidence in the manifest and report.
 
 When the RUN header is written, right after this wave, run `uv run --no-project python "<skill base>/scripts/resolve.py" stub <version> --dir <output-dir> --templates "<skill base>/templates"`. It creates `post-release-report.md` and `post-release-manifest.json` from the templates, with the version and tag filled in and the run status `incomplete` (`Status: incomplete` as the report's first line, `"status": "incomplete"` in the manifest). A run that stops half way therefore leaves a stub that is never a baseline. If a complete manifest for this version already exists in the output directory (a rerun), the script writes the pair as `post-release-manifest.json.new` and `post-release-report.md.new` instead (`mode=beside`) and leaves the finished pair untouched until `finish` in Wave 5. A `REFUSED` word (`template-missing`, `template-invalid`, `existing-manifest-not-replaceable` or `output-symlink`) stops the run with its `reason`; `output-symlink` means the output directory is reached through a symbolic link anywhere in its path (pass the real path instead), or a manifest or report in it is one, and the script writes nothing there. The stub is the one named exception to "no file is written before the consolidated plan".
 
+On the anchor route the call also passes `--anchor <anchor>` and, when one was given, `--since <commit>`: the manifest then records `anchor_kind: commit`, `anchor_commit` and `since`, and keeps `tag` equal to `<version>` although no tag exists yet. On the tag route, a stub written beside a finished same-version manifest carries that manifest's stored `anchor_commit` into the new pair, so a repair run never destroys the anchor.
+
 **Output:** discovery-glob coverage across A/B/C surfaces + the classified install-surface class + the stub pair (or the `.new` pair of a rerun).
 
 **Exit criteria:** the four install-surface classes have been considered and one chosen with stated evidence; every surface either located or honestly recorded as absent; the stub pair exists with status `incomplete`.
@@ -205,6 +225,8 @@ Every workstream uses the same team shape, described fully in `refs/fan-out-patt
 2. **Consolidator** — dedups the scanner inventories into one coverage matrix (feature × doc/guide/script) and an explicit gap list. This is the gate: nothing gets created until the plan is consolidated.
 3. **Writers/creators** — each takes a consolidated, approved item and updates or creates one artifact. For large/creation-heavy workstreams, route the writers through an itemized tasklist + execution loop (the project's, if it has one) rather than free-handing them.
 
+**Protected paths.** The `--protect` paths are given to every scanner and writer as read-only: a change one of them needs is a gap entry (workstream, path, why, remedy), never an edit. A path ending in `/` is a folder and covers every path under it. On the anchor route the writers edit the caller's working tree and make no worktree (see `refs/fan-out-pattern.md`).
+
 **Output:** a three-workstream (A-C) plan + a consolidated coverage matrix + an explicit gap list.
 
 **Exit criteria:** the per-workstream one-shot-vs-decompose decisions are made, scanners have fanned out read-only, and the consolidator has produced a single coverage matrix + gap list that gates all file creation.
@@ -229,6 +251,10 @@ Each follows the same shape — **scan → consolidate (coverage matrix + gap li
 
 Run the install path to green on the classified target (from Wave 2); capture the transcript. Honestly report a red result — a real install failure with the failure point + transcript is a valid outcome, never mark C done on a failed or un-attempted install.
 
+### Workstream C on the anchor route
+
+On the anchor route workstream C runs no install and no VM. It edits install assets and quickstart text that the delta or the scan shows wrong, outside the protected paths (so never the shared install runner or the release-test step files, which sit in a protected folder: a change they need is a gap). The report says: "install proof owned by release testing, rows U1 to U3 and A1 to A4, which run on the commit that holds these edits". The manifest note that `stub` writes says: "install proof owned by release testing, rows U1 to U3 and A1 to A4, on the commit that holds these edits". `c_e2e_result` is `not-applicable` (the four values are unchanged) and the manifest `e2e` block says `ran: false` with that note, so the result is never presented as a pass and never a silent `not-applicable`. For this route that statement replaces the green run above, and a change that was not re-run to green is handed to release testing's install rows instead.
+
 **Output:** updated + newly-created user docs (A), technical docs (B), install/deploy scripts (C); Workstream C real-install e2e evidence captured (or an honest RED account).
 
 **Exit criteria:** each workstream's existing artifacts updated, gaps created, Workstream C e2e run to green (or honestly RED), per-workstream verification gate passed.
@@ -247,9 +273,13 @@ Before the report is written, run the golden-rule honesty check (`refs/golden-ru
 
 Fill `post-release-report.md` and `post-release-manifest.json` in place (the stub pair, or the `.new` pair when the stub said `mode=beside`). What each holds is listed under "Outputs"; the headers, the return contract and the error table are skill-wide sections after the waves. The RESULT header is the first HTML-comment block of the report, below its status line.
 
+On the anchor route the report names the exact commit scanned in its `Version / anchor` line and fills the `Needs the tag:` line with what this run could not prove before a tag exists: the install by tag name from GitHub, the tag's place on the release branch and the GitHub release page. The suggested next step says nothing is left to run, because the caller commits these edits.
+
 ### Finish the run
 
-When both files are filled, run `uv run --no-project python "<skill base>/scripts/resolve.py" finish <version> --dir <output-dir> --lineage <passed|failed|unverified>`, with the lineage result of Wave 1 (a run whose tag word was `TAG_LOCAL_UNVERIFIED` is `unverified`). It is the last write of the run: it checks that the manifest is valid JSON for this version and names this version as its tag, sets `status` to `complete` and `lineage` to the given value, replaces the report's first line with `Status: complete`, and moves a `.new` pair over the final names (no file is deleted). The manifest is `complete` also when the return contract says `partial`, because the run finished and recorded every result it could, red ones included. A `REFUSED` word (`manifest-missing`, `manifest-invalid`, `manifest-other-version`, `manifest-other-tag`, `output-symlink` or `report-missing`) leaves the pair `incomplete`: fix what its `reason` names and run `finish` again; until it succeeds, report the run as `failed`, never `success`.
+When both files are filled, run `uv run --no-project python "<skill base>/scripts/resolve.py" finish <version> --dir <output-dir> --lineage <passed|failed|unverified>`, with the lineage result of Wave 1 (a run whose tag word was `TAG_LOCAL_UNVERIFIED` is `unverified`). It is the last write of the run: it checks that the manifest is valid JSON for this version and names this version as its tag, sets `status` to `complete` and `lineage` to the given value, replaces the report's first line with `Status: complete`, and moves a `.new` pair over the final names (no file is deleted). The manifest is `complete` also when the return contract says `partial`, because the run finished and recorded every result it could, red ones included. A `REFUSED` word (`manifest-missing`, `manifest-invalid`, `manifest-other-version`, `manifest-other-tag`, `manifest-anchor-dropped`, `manifest-anchor-invalid`, `output-symlink` or `report-missing`) leaves the pair `incomplete`: fix what its `reason` names and run `finish` again; until it succeeds, report the run as `failed`, never `success`.
+
+`manifest-anchor-dropped` means a tag-route rerun's pair lost, or changed, the `anchor_commit` of the finished manifest beside it; `manifest-anchor-invalid` means an anchored pair whose `anchor_commit` is not 40 hex characters. An anchor-route manifest still names `<version>` as its `tag`, so it finishes like any other.
 
 **Output:** `post-release-report.md` + `post-release-manifest.json` written; golden-rule honesty check passed; RUN/RESULT headers emitted at the right wave boundaries; 8 return-contract fields emitted (plus the convention-only `duration_sec` in the RESULT header).
 
@@ -257,6 +287,16 @@ When both files are filled, run `uv run --no-project python "<skill base>/script
 
 ---
 
+## Drift route
+
+**Entry:** the first word of the call is `drift`, with `--manifest <path>` and `--head <ref>`.
+
+Run only `uv run --no-project python "<skill base>/scripts/resolve.py" drift --manifest <path> --head <ref>` and print its lines as they are: one summary line, then one `PATH` line for every path that changed between the docs commit (the commit that added the manifest) and the head. Then add one plain sentence: the list is a prompt for the owner, not a gate; it cannot name exactly which documented surface a changed path touches, and it lists a fix that carried its doc edit exactly like one that did not.
+
+There is no wave, no agent, no write, no `audit.log` and no RUN or RESULT block. A `DRIFT_UNKNOWN` line is printed as it is; this route never stops a caller.
+
+---
+
 ## Outputs
 
 - Updated + newly-created **user docs (A)**, **technical docs (B)**, **install/deploy scripts (C)**.
@@ -264,7 +304,7 @@ When both files are filled, run `uv run --no-project python "<skill base>/script
 - **`post-release-manifest.json`** — the machine-readable record the *next* run diffs against: version, tag, previous tag, run mode, install-surface class, per-workstream files touched/created, feature inventory, and coverage checklist. Use `templates/post-release-manifest.json`.
 - **The report and manifest** land in a discoverable location, default `docs/testing/<version>/` (fall back to `.dev/releases/current/<version>/` if the repo keeps release artifacts under `.dev/`) so the pair travels together.
 
-Confirm the exact output directory with the user if the repo's convention is ambiguous; otherwise use the default and state where things went.
+Confirm the exact output directory with the user if the repo's convention is ambiguous; otherwise use the default and state where things went. On the anchor route the default is the same folder, and the report names the exact commit scanned.
 
 ## audit.log lifecycle
 
@@ -292,6 +332,9 @@ This protocol emits two HTML-comment header blocks (style follows `sc-auggie-rev
 <!-- SC:POST-RELEASE:RUN
 version: {{version}}
 previous_tag: {{previous_tag|none}}
+anchor_kind: {{commit|tag}}
+anchor_commit: {{sha|none}}
+since: {{sha|none}}
 run_mode: {{ground-up|additive}}
 install_surface_class: {{vm-e2e|local-deploy|package|no-install-surface}}
 output_dir: {{abs-output-dir}}
@@ -343,7 +386,13 @@ On completion, report these fields (and emit the RESULT header above) for a call
 |---|---|---|
 | No `<version>` argument | STOP with a clear message | none |
 | The helper cannot run (`uv` is not installed, or `scripts/resolve.py` is missing, or it prints no `RESOLVE` line) | STOP and say which; tag identity, lineage, the baseline and the stub are never decided by hand | install `uv` or reinstall the skill, then run the command again |
-| `<version>` not tagged (`TAG_MISSING`) | STOP (no tag locally or on origin); run it after the release step | none |
+| `<version>` not tagged (`TAG_MISSING`) | STOP (no tag locally or on origin); a tag run needs the tag. A release that is not tagged yet is started by release prep, which passes `--anchor` | none |
+| The `--anchor` value is not a commit (`ANCHOR_BAD_REF`) | STOP; nothing is written | run again with a commit |
+| The anchor commit holds another version (`ANCHOR_WRONG_VERSION`) | STOP; nothing is written; give `found=` | run again with the commit of this version |
+| The anchor commit holds no version metadata (`ANCHOR_VERSION_UNKNOWN`), or its `lineage=` is `failed` | WARN, record as a release-integrity finding, continue anchored to the commit | report the defect |
+| The baseline's stored anchor object is missing (`anchor_check=OBJECT_MISSING`) | that workstream runs ground-up, never as a diff from the tag | none |
+| A protected path needs a change | record a gap entry (workstream, path, why, remedy), never an edit | the caller decides |
+| A `drift` list cannot be computed (`DRIFT_UNKNOWN`) | print the line as it is; the route never stops a caller | none |
 | Only longer names start with `<version>` (a partial match) | STOP, list the `similar` names, never pick one | run again with the exact tag |
 | The tag name is not a valid tag name (`TAG_BAD_NAME`) | STOP: `<version>` is not a valid tag name | run again with the exact tag |
 | The tag is local and origin did not answer (`TAG_LOCAL_UNVERIFIED`) | go on with the local tag; record the lineage as `unverified`, never as passed | run again when origin answers, for a verified result |
@@ -357,7 +406,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 | `audit.log` cannot be opened for append (the output directory is not writable) | STOP in Wave 0; nothing is written and the reason is stated in chat only | choose another output directory |
 | The output directory is unclear | WARN and ask the user to confirm; otherwise use the default and say where the artifacts landed | the default `docs/testing/<version>/` |
 | An interrupted run leaves a stub | the stub is `incomplete` and never a baseline; `baseline` counts it in `skipped_incomplete`, and the next run of the same version replaces it | run the command again |
-| `finish` is refused | the pair stays `incomplete`; fix what the `reason` names, run `finish` again, and report the run as `failed` until it succeeds | none |
+| `finish` is refused | the pair stays `incomplete`; fix what the `reason` names (`manifest-anchor-dropped` and `manifest-anchor-invalid` included), run `finish` again, and report the run as `failed` until it succeeds | none |
 | A discovery surface is absent (no deploy assets) | Record as a finding; propose the artifact where useful | honest "none", never fabricate |
 | Workstream C e2e cannot reach green | Report RED with the failure point + transcript; do NOT mark C done | valid honest outcome |
 | A fan-out scanner/subagent fails | Retry once, then proceed with the remaining scanners; note reduced coverage | narrow the partition |
@@ -381,7 +430,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 
 **Will:**
 
-- Scan the real code **at the release tag**, fan out read-only scanners, consolidate a coverage matrix + gap list, then update/create the external-surface artifacts (A to C).
+- Scan the real code **at the release tag** or, before the tag, at the `--anchor` commit, fan out read-only scanners, consolidate a coverage matrix + gap list, then update/create the external-surface artifacts (A to C).
 - Run the new-user install/deploy path to green on the classified target and capture the transcript as evidence.
 - Report gaps, stale docs, and RED installs honestly, and write a manifest that makes the next release additive.
 
@@ -391,6 +440,8 @@ On completion, report these fields (and emit the RESULT header above) for a call
 - Write source/docs/scripts before the consolidated-plan gate (the two stub output files of Wave 2 are the one named exception), or let a read-only scanner mutate the repo.
 - Commit, push, open a PR, provision a VM, or run installs against a shared/real target without confirmation (or standing authorization).
 - Stage a host repo's machine-generated / sync-output directories, retarget a PR at anything other than the repo's own `origin`, or write secrets into any artifact.
+- Print a command for a person to run it: its callers start it themselves.
+- Commit, push or open a pull request on the anchor route: the caller's own commit and pull request carry the edits.
 - Run as a worker. `/sc:post-release` is a person-run command that writes docs and may open a pull request, so it is on the never-as-worker list (`~/.claude/WORKER-CONTRACT.md`) and has no `--unattended` mode. That list cannot guard a governed work agent's brief or a command that another command calls; the supported caller is a person's own session, directly or through a command that person ran.
 
 ---
@@ -398,6 +449,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 ## Guardrails
 
 - **Branch discipline** — work on a feature branch off the default branch resolved in Wave 1; never commit directly to that branch. Commit/push only when the user asks.
+- **Anchor route working tree** (the anchor route only): on the anchor route the edits stay in the caller's working tree on the caller's branch; this protocol makes no branch, no worktree and no commit of its own.
 - **PR target** — open PRs against the repo's own `origin`, with `--base <default-branch>` (the Wave 1 value; a value that came from the offline fallback is never used as a PR base: ask the user) and its contribution conventions. Also name the target repository explicitly on every pull request command, set from the `origin` remote, because in a fork the default can be the parent; if the host repo names a PR command, use it. **Never retarget a PR at anything other than `origin`** (a fork's upstream, or any other repo) without explicit user authorization in the same session. A wrong PR target is a high-cost mistake — especially when a plausible sibling repo exists in the same org, which is exactly when a hardcoded owner/name would misfire. Resolve the target from `git remote -v` at runtime, never from memory.
 - **Never stage machine-generated / sync-output dirs** — respect whatever the host repo marks as generated or vendored (check its `.gitignore` and docs) and don't `git add` those paths. Note the convention varies: some repos gitignore such dirs, others commit them — follow the host repo's actual practice, don't assume.
 - **No secrets, ever** — deploy creds/tokens live only on the target host. Never write them into docs, scripts, transcripts, or the manifest. Scrub any that appear in an e2e transcript before saving it.
diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md b/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
index 7a6cb8551..217cc713e 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
@@ -10,12 +10,18 @@ Mode detection (in SKILL.md) found a prior manifest. Read it. It tells you the l
 
 Only a manifest whose `status` is `complete`, or one that has no `status` key and `schema_version` 1 (a schema 1 manifest was written once, at the end of its run), can be the baseline. A complete manifest that records a red install, a `failed` or `unverified` lineage or open gaps stays usable: honest results are the point of the manifest. An `incomplete` manifest, the stub of an interrupted run, is never a baseline. The return contract's `partial` means the run finished and recorded everything it could, so its manifest is `complete`. `scripts/resolve.py baseline` applies these rules: it picks the highest tag strictly below `<version>` (a prerelease tag such as `v6.2.0-rc.1` sorts below its release and above the release before it) and breaks a tie between two manifests of one tag by the later `generated_at`, compared as a point in time (a zone is honored, a time with no zone counts as UTC, and text that is not an ISO 8601 time sorts last), then by path.
 
+## Diff base
+
+The base of the diff is, in order: the `--since` commit when the run was given one; else the baseline manifest's stored `anchor_commit` when `baseline` says `anchor_check=OBJECT_OK`; else the baseline tag when its `tag_check=` word says it can be used; else there is no base and the workstream runs ground-up. A stored anchor whose object is missing (`anchor_check=OBJECT_MISSING`) makes the workstream ground-up, never a diff from the tag: the tag's tree already holds every release-testing fix, so a diff from it would skip what merged between the old anchor and the tag.
+
+Subtract the baseline's own outputs from the delta: the paths its `updated` and `created` lists name, and its output folder. They are the previous sync's own edits, so they are not new delta every release.
+
 ## Step 1 — Establish the delta
 
 Compute what changed between the previous release and this one from two sources:
 
-1. **Code diff:** with `<prev_tag>` the published tag (`tag_check=TAG_OK`, or fetched by `lineage <prev_tag>` as Wave 1 of the skill says), `git diff <prev_tag>..<this_tag>` (name-only first to scope, then per-file where a workstream needs detail). This is the ground truth for "what actually changed."
-2. **Release intent:** the new version's PRD/TDD/spec under the release directory, plus every `CHANGELOG.md` section above the baseline up to `<version>`, read from the file at the tag (`git show <tag>:CHANGELOG.md`; the headings may omit the leading `v`). This tells you *why* it changed and which changes are user- vs. sysop- vs. internally-facing.
+1. **Code diff:** `git diff <prev_base>..<this_ref>` (name-only first to scope, then per-file where a workstream needs detail), where `<prev_base>` is the diff base of the "Diff base" section below and `<this_ref>` is this release's tag or, before the tag, its anchor commit. Call the range `<prev_base>..<this_ref>`. When the base is `<prev_tag>`, it is the published tag (`tag_check=TAG_OK`, or fetched by `lineage <prev_tag>` as Wave 1 of the skill says). This is the ground truth for "what actually changed."
+2. **Release intent:** the new version's PRD/TDD/spec under the release directory, plus every `CHANGELOG.md` section above the baseline up to `<version>`, read from the file at the scanned ref (`git show <this_ref>:CHANGELOG.md`; the headings may omit the leading `v`). This tells you *why* it changed and which changes are user- vs. sysop- vs. internally-facing.
 
 Cross the two: the code diff catches changes the PRD forgot to mention; the PRD catches intent the diff can't express. Build a **delta feature list** — new capabilities, changed capabilities, removed capabilities — each tagged with the audience(s) it touches (user / sysop / implementer / installer).
 
@@ -43,7 +49,7 @@ For **created** artifacts (a new capability with no existing doc/guide), follow
 
 ## Step 4 — Workstream C in additive mode
 
-Only re-run the e2e install if the install/deploy/packaging surface actually changed in `<prev_tag>..<this_tag>` (or if the prior manifest recorded C as red/incomplete). If nothing install-related changed, you may carry forward the prior green result **but must say so explicitly** in the report ("install surface unchanged since `<prev_tag>`; prior green transcript carried forward, not re-run"). Never imply a fresh run happened when it didn't — that's the same honesty rule as everywhere else. If the version number changed, at minimum re-verify the entry point reports `<version>`.
+Only re-run the e2e install if the install/deploy/packaging surface actually changed in the diff (or if the prior manifest recorded C as red/incomplete). If nothing install-related changed, you may carry forward the prior green result **but must say so explicitly** in the report ("install surface unchanged since `<prev_tag>`; prior green transcript carried forward, not re-run"). Never imply a fresh run happened when it didn't: that is the same honesty rule as everywhere else. On the anchor route there is no run at all; the proof belongs to release testing (see SKILL.md Wave 4). If the version number changed, at minimum re-verify the entry point reports `<version>`.
 
 ## Step 5 — Reconcile the manifest
 
@@ -57,6 +63,7 @@ Produce the new `post-release-manifest.json` for `<version>` by evolving the pri
 - Re-open every gap of workstreams A and B that the baseline still lists as open: each becomes an item of this run's worklist, and it stays in `gaps` until a run closes it. Earlier gaps are not carried forward silently.
 - Set `schema_version` to 2, `status` to `incomplete` while the run works (`scripts/resolve.py finish` makes it `complete`), and `lineage` to the result of the lineage check.
 - Set `previous_version`/`previous_tag` to the baseline you diffed against, `run_mode: "additive"`, and refresh `generated_at`.
+- Set `anchor_kind`, `anchor_commit` and `since`: the anchor route stores the commit it scanned as `anchor_commit` (`anchor_kind: commit`) and the `--since` commit as `since`, and that stored anchor is the next run's diff base; the tag route sets `anchor_kind: tag` and carries a stored `anchor_commit` forward unchanged.
 
 The report still summarizes all three workstreams, but each section leads with the delta ("since `<prev_tag>`: 2 new user features, 1 changed flag, install unchanged") so a reader sees at a glance what this release moved.
 
diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md b/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md
index fccf0930d..cf4249f72 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md
@@ -34,6 +34,7 @@ Each writer takes **one** consolidated, approved item (update this stale doc; cr
 - Scanners parallelize freely (read-only, no conflicts).
 - Writers that touch **different** files parallelize freely. Writers that might touch the **same** file (e.g. two features documented in one README) must be serialized, or given disjoint sections, to avoid clobbering each other. When in doubt, serialize edits to a shared file.
 - If a workstream's writers run as parallel repo-mutating agents and could collide, prefer a git worktree per writer (in whatever location the host repo uses for worktrees) or serialize them.
+- On the anchor route the writers edit the caller's working tree and make no worktree: the caller's own commit carries the edits, so serialize writers that might touch the same file.
 
 ## Why not just do it in one pass?
 
diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md b/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
index fe2c821e7..8061386e0 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
@@ -22,7 +22,7 @@ Detailed procedure for each of the three workstreams. SKILL.md gives the summary
 4. **Create** the `missing` artifacts.
 5. **Verify.** Run the workstream's acceptance check (below), and — for decompose-path workstreams — a reflection/verification pass (the project's gate if it has one, else a self-review) over the produced/edited files against the coverage plan.
 
-The feature/capability list that seeds the matrix comes from the release: the version's PRD/TDD, `CHANGELOG.md` for `<version>`, and (additive mode) the `<prev_tag>..<this_tag>` code diff. In ground-up mode with no PRD, derive the capability list by scanning the actual feature surface (CLI commands, public API, entry points, user-facing flags).
+The feature/capability list that seeds the matrix comes from the release: the version's PRD/TDD, `CHANGELOG.md` for `<version>`, and (additive mode) the diff from the diff base to the scanned ref. In ground-up mode with no PRD, derive the capability list by scanning the actual feature surface (CLI commands, public API, entry points, user-facing flags).
 
 ---
 
@@ -93,6 +93,7 @@ The rule is identical across classes: **start from a clean state, follow the doc
 - **VM/e2e:** provision/reset the VM per the runbook (get coordinates from the runbook — never hardcode, never store creds in-repo). Build the release artifact for the tag, run the install script(s) clean-state → working, smoke-test the running service, save the transcript. *Worked example (compiled service, e.g. a Go/Rust binary + systemd):* on a clean host, `make build` (or `go build`/`cargo build`) at the tag → run the repo's `deploy/install.sh` (or the deploy runbook's steps) → confirm the service's `--version` reports `<version>` and its start/pre-flight check passes (e.g. `./svc serve --check`, an SSH/HTTP health probe) → capture the transcript. For an N→N+1 release, follow the repo's **upgrade** runbook (signature-verify → drain → swap binary → migration boundary → rollback path) rather than a fresh install.
 - **Local-deploy:** build/run in a clean container or throwaway directory. *Worked example (Docker service):* `docker build` (or `make docker`) the tagged source → `docker compose up` (or run the image) → smoke via the service's `--version`/health endpoint (and any `make docker-verify`) → tear down → save the transcript.
 - **Package:** create a **fresh** throwaway env (a clean venv / container / temp prefix — *not* the dev environment). Install the package the way a new user would for `<version>` (from the tag/build — `pip`/`pipx install .`, `npm i -g`, `go install`, `cargo install`, as the ecosystem dictates), then exercise the entry point: `--version` (must report `<version>`), `--help`, and one real smoke command. Save the transcript. Validate against the tagged build in an environment that does not inherit the dev install.
+- **Anchor route:** on the anchor route there is no run: see SKILL.md Wave 4.
 - **No-install-surface:** do not fabricate a run. Write an honest gap entry and, where useful, a proposed install-quickstart the maintainers can later make real.
 
 For a **stateful service**, the new-user path includes bringing the schema up — run the repo's migrations the way the deploy path does (a `migrate` step, or in-process auto-migration at boot) and confirm they applied. Missing/broken migrations are a workstream-C failure just like a broken install script.
@@ -101,6 +102,8 @@ For a **stateful service**, the new-user path includes bringing the schema up 
 
 Fix install scripts/config that the run proved broken or stale for `<version>` (wrong version pins, missing steps, changed prerequisites). Create the guided-setup doc a new user needs (`deploy.md`/quickstart) if it's missing. Every scripted change must be re-validated by another run — **a change you didn't re-run to green is not done.**
 
+Exception: on the anchor route the change is handed to release testing's install rows, and the report says so.
+
 ### Honesty
 
 A red result is a valid outcome. If the install can't reach green, report exactly where it failed with the transcript, and do not mark C complete. Never write "validated" without a real green transcript behind it. Scrub any secrets from the transcript before saving.
diff --git a/tests/commands/test_post_release_command.py b/tests/commands/test_post_release_command.py
index befed8d93..fc2b3e843 100644
--- a/tests/commands/test_post_release_command.py
+++ b/tests/commands/test_post_release_command.py
@@ -141,6 +141,7 @@ def test_will_not_agrees_with_the_skill_by_phrase():
         "Stage a host repo's machine-generated / sync-output directories",
         "retarget a PR at anything other than the repo's own `origin`",
         "Run as a worker",
+        "Print a command for a person to run it",
     ):
         needle = phrase.lower()
         assert needle in command.lower(), phrase
diff --git a/tests/skills/test_post_release_base_branch.py b/tests/skills/test_post_release_base_branch.py
index ceb907474..8c07f8eff 100644
--- a/tests/skills/test_post_release_base_branch.py
+++ b/tests/skills/test_post_release_base_branch.py
@@ -75,5 +75,6 @@ def test_guardrails_name_the_offline_fallback_and_ask_the_user():
 
 
 def test_post_release_command_has_no_base_flag():
-    # A static guard: the command takes no base-branch flag.
+    # A static guard: the command gained flags for the anchor route and the drift route, and none of
+    # them is a base-branch flag.
     assert "--base" not in _COMMAND.read_text(encoding="utf-8")
diff --git a/tests/skills/test_post_release_contract.py b/tests/skills/test_post_release_contract.py
index fc6a8655d..6feefbb16 100644
--- a/tests/skills/test_post_release_contract.py
+++ b/tests/skills/test_post_release_contract.py
@@ -93,7 +93,7 @@ def _call(subcommand: str) -> str:
 @pytest.mark.parametrize(
     "subcommand",
     ["tag <version>", "lineage <version>", "baseline <version>", "stub <version> --dir"]
-    + ["finish <version> --dir"],
+    + ["finish <version> --dir", "anchor <version> --commit", "drift --manifest"],
 )
 def test_skill_names_every_helper_subcommand_with_its_call(subcommand):
     assert _call(subcommand) in _skill()
@@ -530,7 +530,8 @@ def test_baseline_is_the_tag_of_a_prior_manifest():
     text = _skill()
     assert "newest first" not in text
     assert "under the repo's version scheme" not in text
-    assert "git show <tag>:CHANGELOG.md" in _additive()
+    # The anchor route reads the changelog at the scanned ref: the tag, or the anchor commit.
+    assert "git show <this_ref>:CHANGELOG.md" in _additive()
 
 
 # Patterns that find a leftover of the deleted guide workstreams D and E. Case-sensitive on purpose
@@ -681,3 +682,259 @@ def test_a_message_that_waits_for_the_person_ends_with_the_decision_needed_line(
     assert "ends with one line that starts exactly" in guardrails
     for waiting in ("output-directory question", "confirmation above"):
         assert waiting in guardrails
+
+
+# --- the anchor route and the drift route (issue 1374) -------------------------------------------
+# The tag route text above stays word for word where a case pins it; the cases below pin the text
+# that is added beside it.
+
+
+def test_the_front_matter_and_the_files_table_name_the_anchor_and_drift_forms():
+    head = _skill().split("\n---\n", 1)[0]
+    (hint,) = [ln for ln in head.splitlines() if ln.startswith("argument-hint:")]
+    for word in ("--anchor <commit>", "--since <commit>", "--protect <paths>", "drift"):
+        assert word in hint, word
+    (description,) = [ln for ln in head.splitlines() if ln.startswith("description:")]
+    assert "before the tag" in description and "as a repair" in description
+    rows = {
+        ln.split("`")[1]: ln
+        for ln in _section("Files of this skill").splitlines()
+        if ln.startswith("| `")
+    }
+    assert (
+        "`anchor`" in rows["scripts/resolve.py"]
+        and "drift" in rows["scripts/resolve.py"]
+    )
+
+
+def test_triggers_and_purpose_say_release_prep_starts_it_before_the_tag():
+    text = _skill()
+    triggers = _section("Triggers")
+    assert (
+        "`/sc:release-prep` runs `/sc:post-release" in triggers
+        and "--anchor" in triggers
+    )
+    purpose = _section("Purpose & Identity")
+    assert (
+        "Release prep runs this protocol before the tag, anchored on a commit; "
+        "after the tag it is the repair run." in purpose
+    )
+    assert "its tag or, before the tag exists, the `--anchor` commit" in purpose
+    assert "The release step tags the version and merges" not in text
+
+
+def test_wave_zero_picks_the_route_and_calls_anchor_instead_of_tag_on_the_anchor_route():
+    wave = _wave(0)
+    assert "**Which route.**" in wave
+    assert "first word `drift` is the Drift route" in wave
+    assert "`--anchor <commit>` is the anchor route" in wave
+    assert _call("anchor <version> --commit <anchor>") in wave
+
+
+@pytest.mark.parametrize(
+    "word",
+    ["ANCHOR_OK", "ANCHOR_BAD_REF", "ANCHOR_WRONG_VERSION", "ANCHOR_VERSION_UNKNOWN"],
+)
+def test_wave_zero_says_what_each_anchor_word_causes(word):
+    (row,) = [ln for ln in _wave(0).splitlines() if ln.startswith(f"| `{word}`")]
+    assert row.count("|") == 3 and row.split("|")[2].strip()
+
+
+def test_a_missing_tag_no_longer_tells_the_reader_to_run_this_after_the_release_step():
+    assert "run this after it" not in _skill()
+    sentence = (
+        "A tag run needs the tag. A release that is not tagged yet is started by release "
+        "prep, which passes `--anchor`."
+    )
+    (row,) = [ln for ln in _wave(0).splitlines() if "`TAG_MISSING`" in ln]
+    assert sentence in row
+    (error_row,) = [
+        ln for ln in _section("Error handling").splitlines() if "`TAG_MISSING`" in ln
+    ]
+    assert "a tag run needs the tag" in error_row and "`--anchor`" in error_row
+
+
+def test_the_anchor_route_has_its_own_warn_that_ends_with_the_commit():
+    (line,) = [
+        ln
+        for ln in _wave(0).splitlines()
+        if "then continue, anchored to the commit" in ln
+    ]
+    assert line.rstrip().rstrip(".").endswith("then continue, anchored to the commit")
+    assert "`lineage=failed`" in line and "`ANCHOR_VERSION_UNKNOWN`" in line
+    # the tag route's own ending stays on its own single line (test_warn_line_still_ends_with_the_tag)
+    assert _skill().count("then continue, anchored to the tag") == 1
+
+
+def test_the_baseline_call_names_the_new_diff_base_and_the_stored_anchor_keys():
+    line = _line_starting("- **Detect previous release tag**")
+    assert "`<prev_base>..<this_ref>`" in line
+    assert "`anchor_commit=`" in line and "`anchor_check=`" in line
+
+
+def test_wave_one_reads_the_anchor_commit_with_git_show_and_never_checks_it_out():
+    wave = _wave(1)
+    assert "**Anchor route.**" in wave
+    assert "`git show <anchor>:<path>`" in wave and "`git ls-tree <anchor>`" in wave
+    assert "no checkout of any kind on this route" in wave
+    assert "do not call `lineage`" in wave
+    # the tag route's own step 3 stays word for word (a worker-contract row is keyed by its text)
+    assert "3. **Anchor the scan to the tagged commit.**" in wave
+
+
+def test_the_diff_base_rule_is_in_order_and_a_missing_anchor_object_means_ground_up():
+    wave = _wave(1)
+    assert "**The diff base.**" in wave
+    paragraph = wave[wave.index("**The diff base.**") :]
+    order = [
+        paragraph.index(word)
+        for word in (
+            "`--since` when given",
+            "`anchor_check=OBJECT_OK`",
+            "else the baseline tag when",
+        )
+    ]
+    assert order == sorted(order)
+    assert (
+        "`anchor_check=OBJECT_MISSING`" in wave and "never a diff from the tag" in wave
+    )
+    assert (
+        "own `updated` and `created` paths and its output folder are left out" in wave
+    )
+
+
+def test_the_additive_bullet_and_the_baseline_bullet_use_the_one_diff_base():
+    wave = _wave(1)
+    (bullet,) = [ln for ln in wave.splitlines() if ln.startswith("- **Additive")]
+    assert "compute the delta from the diff base to this release's ref" in bullet
+    assert "between that baseline tag and this one" not in bullet
+    assert "neither `--since` nor a stored anchor" in bullet
+    baseline = _line_starting("- **Detect previous release tag**")
+    assert "`<prev_base>` is the diff base of Wave 1" in baseline
+    assert "stored anchor, else" not in baseline
+
+
+def test_the_stub_call_passes_the_anchor_and_the_run_header_records_it():
+    wave = _wave(2)
+    assert "`--anchor <anchor>`" in wave and "`--since <commit>`" in wave
+    assert "carries that manifest's stored `anchor_commit`" in wave
+    header = _section("Machine-readable headers")
+    for key in ("anchor_kind:", "anchor_commit:", "since:"):
+        assert key in header.split("<!-- SC:POST-RELEASE:RUN", 1)[1].split("-->", 1)[0]
+
+
+def test_protected_paths_are_read_only_for_every_agent_and_a_needed_change_is_a_gap():
+    wave = _wave(3)
+    assert "**Protected paths.**" in wave and "`--protect`" in wave
+    assert "read-only" in wave
+    assert "gap entry (workstream, path, why, remedy), never an edit" in wave
+    assert "make no worktree" in wave
+
+
+def test_workstream_c_on_the_anchor_route_runs_no_install_and_hands_the_proof_over():
+    wave = _wave(4)
+    assert "### Workstream C on the anchor route" in wave
+    assert "runs no install and no VM" in wave
+    # the report names the rows; the manifest note is the one `stub` writes (resolve.py)
+    assert (
+        "install proof owned by release testing, rows U1 to U3 and A1 to A4, " in wave
+    )
+    for sentence in (
+        "which run on the commit that holds these edits",
+        "A1 to A4, on the commit that holds these edits",
+    ):
+        assert sentence in wave, sentence
+    assert "`c_e2e_result` is `not-applicable`" in wave and "`ran: false`" in wave
+    assert "never presented as a pass" in wave
+
+
+def test_wave_five_lists_the_two_anchor_refusals_of_finish():
+    wave = _wave(5)
+    assert "`manifest-anchor-dropped`" in wave and "`manifest-anchor-invalid`" in wave
+    assert "`Needs the tag:`" in wave
+
+
+def test_the_drift_route_is_its_own_section_after_wave_five_and_before_outputs():
+    text = _skill()
+    start = text.index("\n## Drift route")
+    assert text.index("\n## Wave 5:") < start < text.index("\n## Outputs")
+    section = _section("Drift route")
+    assert _call("drift --manifest <path> --head <ref>") in section
+    for required in (
+        "no wave, no agent, no write, no `audit.log` and no RUN or RESULT block",
+        "a prompt for the owner, not a gate",
+        "A `DRIFT_UNKNOWN` line is printed as it is",
+    ):
+        assert required in section, required
+    assert "## Drift route" not in _wave(5)
+
+
+@pytest.mark.parametrize(
+    "scenario",
+    [
+        "`ANCHOR_BAD_REF`",
+        "`ANCHOR_WRONG_VERSION`",
+        "`ANCHOR_VERSION_UNKNOWN`",
+        "`anchor_check=OBJECT_MISSING`",
+        "A protected path needs a change",
+        "`DRIFT_UNKNOWN`",
+    ],
+)
+def test_error_table_has_a_row_for_each_anchor_and_drift_path(scenario):
+    rows = [ln for ln in _section("Error handling").splitlines() if ln.startswith("| ")]
+    (row,) = [ln for ln in rows if scenario in ln.split("|")[1]]
+    behavior, fallback = row.split("|")[2:4]
+    assert behavior.strip() and fallback.strip()
+
+
+def test_the_finish_row_names_the_two_anchor_refusals():
+    (row,) = [
+        ln
+        for ln in _section("Error handling").splitlines()
+        if ln.split("|")[1:2] and "`finish` is refused" in ln.split("|")[1]
+    ]
+    assert "`manifest-anchor-dropped`" in row and "`manifest-anchor-invalid`" in row
+
+
+def test_boundaries_and_guardrails_name_the_anchor_route():
+    boundaries = _section("Boundaries")
+    assert "or, before the tag, at the `--anchor` commit" in boundaries
+    will_not = boundaries[boundaries.index("**Will Not:**") :]
+    assert (
+        "Print a command for a person to run it: its callers start it themselves."
+        in will_not
+    )
+    assert (
+        "Commit, push or open a pull request on the anchor route: the caller's own "
+        "commit and pull request carry the edits." in will_not
+    )
+    guardrails = _section("Guardrails")
+    assert (
+        "on the anchor route the edits stay in the caller's working tree on the caller's branch"
+        in guardrails
+    )
+
+
+def test_the_fan_out_ref_says_anchor_route_writers_make_no_worktree():
+    text = _ref("fan-out-pattern.md")
+    assert "On the anchor route" in text
+    assert "edit the caller's working tree and make no worktree" in text
+
+
+def test_the_additive_ref_has_the_diff_base_section_and_the_anchor_keys():
+    text = _additive()
+    assert "`<prev_base>..<this_ref>`" in text
+    assert "## Diff base" in text
+    assert "`git show <this_ref>:CHANGELOG.md`" in text
+    for key in ("`anchor_kind`", "`anchor_commit`", "`since`"):
+        assert key in text, key
+
+
+def test_the_playbook_hands_the_install_proof_over_on_the_anchor_route():
+    text = _ref("workstream-playbook.md")
+    assert "the diff from the diff base to the scanned ref" in text
+    assert "on the anchor route there is no run: see SKILL.md Wave 4" in text
+    assert (
+        "on the anchor route the change is handed to release testing's install rows, "
+        "and the report says so" in text
+    )
diff --git a/tests/skills/test_release_prep_runs_post_release.py b/tests/skills/test_release_prep_runs_post_release.py
index e6649e133..60cb3fa10 100644
--- a/tests/skills/test_release_prep_runs_post_release.py
+++ b/tests/skills/test_release_prep_runs_post_release.py
@@ -16,6 +16,16 @@ def _post_release_options_table() -> str:
     return text.split("## Options", 1)[1].split("\n## ", 1)[0]
 
 
+def test_post_release_command_says_a_protect_path_ending_in_a_slash_is_a_folder():
+    """Regression guard: holds since the command file was updated (case 9, second half).
+
+    It pins the folder rule that the `protect:` line of release prep relies on.
+    """
+    table = _post_release_options_table()
+    (row,) = [ln for ln in table.splitlines() if ln.startswith("| `--protect")]
+    assert "a path ending in `/` is a folder" in row
+
+
 def test_post_release_command_options_name_the_new_inputs_and_hold_no_base_flag():
     table = _post_release_options_table()
     for flag in (

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-green.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-green.log
index f4b24f5f1..b3d69fdd9 100644
--- a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-green.log
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-green.log
@@ -1,15 +1,15 @@
-# T6 green run
+# T6 green run (after the fix pass)
 ============================= test session starts ==============================
 platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
 SuperClaude: 6.4.1
 rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
 configfile: pyproject.toml
 plugins: anyio-4.16.0, superclaude-6.4.1
-collected 2631 items
+collected 2632 items
 
 tests/skills/test_post_release_contract.py ............................. [  1%]
 ........................................................................ [  3%]
-.................                                                        [  4%]
+..................                                                       [  4%]
 tests/skills/test_post_release_base_branch.py ........                   [  4%]
 tests/skills/test_post_release_manifest.py ............................. [  5%]
 ..............................................                           [  7%]
@@ -19,7 +19,7 @@ tests/skills/test_post_release_anchor.py ............................... [ 10%]
 .......................                                                  [ 11%]
 tests/skills/test_worker_contract.py ................................... [ 12%]
 ........................................................................ [ 15%]
-........................................................................ [ 17%]
+........................................................................ [ 18%]
 ........................................................................ [ 20%]
 ........................................................................ [ 23%]
 ........................................................................ [ 26%]
@@ -82,4 +82,4 @@ tests/recommend/test_routing_refresh.py ................................ [ 95%]
 .......................................                                  [ 99%]
 tests/recommend/test_telemetry.py .........                              [100%]
 
-======================= 2630 passed, 1 skipped in 39.15s =======================
+======================= 2631 passed, 1 skipped in 36.35s =======================
diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-red-fix.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-red-fix.log
new file mode 100644
index 000000000..24aec23b5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-red-fix.log
@@ -0,0 +1,9 @@
+# T6 red run of the fix pass: SKILL.md restored to the reviewed tree e104d92a7a8b95b843ee24932b5ee76e0b5bfd64 for this run only
+tests/skills/test_post_release_contract.py::test_the_additive_bullet_and_the_baseline_bullet_use_the_one_diff_base FAILED [100%]
+
+=================================== FAILURES ===================================
+E   assert "compute the delta from the diff base to this release's ref" in '- **Additive (subsequent runs)** \u2014 `FOUND`: a complete manifest names a tag below `<version>`. Judge the baseline tag f
+/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/tests/skills/test_post_release_contract.py:808: assert "compute the delta from the diff base to this release's ref" in '- 
+=========================== short test summary info ============================
+FAILED tests/skills/test_post_release_contract.py::test_the_additive_bullet_and_the_baseline_bullet_use_the_one_diff_base - assert "compute the delta from the diff base to this release's ref" in '- **
+====================== 1 failed, 118 deselected in 1.06s =======================
diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 0c8663ec7..54ad20e76 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -115,7 +115,7 @@ Paths are relative to `<skill base>` (the folder that holds this `SKILL.md`; Wav
 - **WARN** (and record as a release-integrity finding) if the resolved tag is not an ancestor of the mainline, or the working tree's version metadata disagrees with the tag — then continue, anchored to the tag.
 - **WARN** on the anchor route (and record as a release-integrity finding) if the `anchor` line says `lineage=failed` or `ANCHOR_VERSION_UNKNOWN`, or the working tree's version metadata disagrees with the anchor commit's, then continue, anchored to the commit.
 - **WARN** if the output-directory convention is ambiguous — confirm, else use the default and state where artifacts landed.
-- **Detect previous release tag** (for additive mode): call `uv run --no-project python "<skill base>/scripts/resolve.py" baseline <version> --output <output-dir>` (Wave 1 calls it again with the default branch). Among prior manifests that name a `tag` it takes the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field); only a manifest whose `status` is `complete` can be a baseline (`refs/additive-diff.md`, "Which manifest is a baseline"). `FOUND tag=<t> path=<p>`: read that manifest as the baseline state and record its tag as `<prev_tag>`; the diff uses `<prev_base>..<this_ref>` (`<prev_base>` is the baseline's stored anchor, else `<prev_tag>`; `<this_ref>` is this release's tag, or its anchor commit before the tag); the line also carries `anchor_commit=` and `anchor_check=` when that manifest stores an anchor; the `tag_check=` word on that line says whether that tag can be used as the diff base, and Wave 1 acts on it. `NONE`: there is no baseline and the run is ground-up.
+- **Detect previous release tag** (for additive mode): call `uv run --no-project python "<skill base>/scripts/resolve.py" baseline <version> --output <output-dir>` (Wave 1 calls it again with the default branch). Among prior manifests that name a `tag` it takes the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field); only a manifest whose `status` is `complete` can be a baseline (`refs/additive-diff.md`, "Which manifest is a baseline"). `FOUND tag=<t> path=<p>`: read that manifest as the baseline state and record its tag as `<prev_tag>`; the diff uses `<prev_base>..<this_ref>` (`<prev_base>` is the diff base of Wave 1; `<this_ref>` is this release's tag, or its anchor commit before the tag); the line also carries `anchor_commit=` and `anchor_check=` when that manifest stores an anchor; the `tag_check=` word on that line says whether that tag can be used as the diff base, and Wave 1 acts on it. `NONE`: there is no baseline and the run is ground-up.
 - **Locate release artifacts** for this version: PRD/TDD/spec under the discovered release directory (commonly `.dev/releases/current/<version>/` or `.dev/releases/complete/<version>/`), plus `CHANGELOG.md` and `RELEASES.md` if present. Release dirs may be **tag-fuzzy** — a dir named `v1.3` for tag `v1.3.0`, or `v1-MVP` for the first GA — and may all live under `current/` (no `complete/`). If no per-version dir maps to the tag, treat `CHANGELOG.md` + `RELEASES.md` (and the version's section within them) as the release-intent source rather than assuming there is none.
 
 **Golden-rule honesty discipline:** acknowledge up front (load `refs/golden-rule-evidence.md` once) that this protocol never fabricates coverage, expected results, or an e2e pass; a documented gap is a correct outcome.
@@ -147,7 +147,7 @@ Work through these steps in order. Each is a separate decision, and the script a
 Detect the mode from whether a usable earlier manifest exists for this repo. Call `uv run --no-project python "<skill base>/scripts/resolve.py" baseline <version> --output <output-dir> --default-branch <default-branch>`, with the `default_branch=` of step 1 (add `--also <release-dir>` for each discovered release directory, which can hold a manifest too). It searches `.dev/releases/**`, `docs/testing/**`, the output directory and each `--also` directory for `post-release-manifest.json`, skips a manifest that names no tag, is broken or is `incomplete`, and counts what it skipped (`skipped_incomplete`, `skipped_no_tag`, `skipped_bad_json`, `skipped_unordered`). Its answer replaces the one from Wave 0: `behind` is known now, and an `--also` directory can add a manifest the first call could not see.
 
 - **Ground-up (first run)** — `NONE`: no complete manifest names a tag below `<version>`. Treat the whole external surface as needing a from-scratch pass across all three workstreams.
-- **Additive (subsequent runs)** — `FOUND`: a complete manifest names a tag below `<version>`. Judge the baseline tag first, the way the release tag is judged: the line carries `tag_check=` with a tag word, and the run acts on it. `TAG_OK`: the local baseline tag is the published tag; go on. `TAG_ORIGIN_ONLY`: only origin has it (a `git clone --no-tags` checkout has the manifest but not the tag), so call `uv run --no-project python "<skill base>/scripts/resolve.py" lineage <prev_tag>` before the diff; it fetches that one tag by itself, never with `--tags`, and the tag is local when its line carries a `tag_commit=` other than `-` (ignore that line's `PASSED`, `FAILED` or `UNVERIFIED` word, which is about `<prev_tag>` and is never recorded as this release's lineage). `TAG_DIFFERS`: the local baseline tag is not the published tag, so a diff from it can omit or misattribute changes: report a release-integrity finding that gives both commits (`local_commit` and `origin_commit` on the line); the run never moves, retargets or deletes the tag. `TAG_LOCAL_UNVERIFIED`: origin could not be reached, so the local baseline tag cannot be shown to be the published tag (it may have been moved) and is not used. When the baseline tag is not usable (`TAG_DIFFERS`, `TAG_LOCAL_UNVERIFIED`, any other `TAG_*` word, or a fetch that left no local tag), the run is ground-up, `<prev_tag>` is recorded as none, and the report header says the baseline tag from `path=` was not usable, with that word and any `fetch_error=`. Otherwise compute the delta between that baseline tag and this one and do **incremental** updates only. Do **not** rewrite unchanged docs/scripts. The additive procedure — how to diff code + release PRD/TDD, map the delta to workstreams, and reconcile the manifest — is in `refs/additive-diff.md`.
+- **Additive (subsequent runs)** (`FOUND`): a complete manifest names a tag below `<version>`. Judge the baseline tag first, the way the release tag is judged: the line carries `tag_check=` with a tag word, and the run acts on it. `TAG_OK`: the local baseline tag is the published tag; go on. `TAG_ORIGIN_ONLY`: only origin has it (a `git clone --no-tags` checkout has the manifest but not the tag), so call `uv run --no-project python "<skill base>/scripts/resolve.py" lineage <prev_tag>` before the diff; it fetches that one tag by itself, never with `--tags`, and the tag is local when its line carries a `tag_commit=` other than `-` (ignore that line's `PASSED`, `FAILED` or `UNVERIFIED` word, which is about `<prev_tag>` and is never recorded as this release's lineage). `TAG_DIFFERS`: the local baseline tag is not the published tag, so a diff from it can omit or misattribute changes: report a release-integrity finding that gives both commits (`local_commit` and `origin_commit` on the line); the run never moves, retargets or deletes the tag. `TAG_LOCAL_UNVERIFIED`: origin could not be reached, so the local baseline tag cannot be shown to be the published tag (it may have been moved) and is not used. When the baseline tag is not usable (`TAG_DIFFERS`, `TAG_LOCAL_UNVERIFIED`, any other `TAG_*` word, or a fetch that left no local tag) and neither `--since` nor a stored anchor whose line says `anchor_check=OBJECT_OK` gives another base (see "The diff base" below), the run is ground-up, `<prev_tag>` is recorded as none, and the report header says the baseline tag from `path=` was not usable, with that word and any `fetch_error=`. Otherwise compute the delta from the diff base to this release's ref and do **incremental** updates only. Do **not** rewrite unchanged docs/scripts. The additive procedure (how to diff code + release PRD/TDD, map the delta to workstreams, and reconcile the manifest) is in `refs/additive-diff.md`.
 
 `behind=<n>` is how many commits `refs/remotes/origin/<default-branch>` has that this checkout's `HEAD` lacks. When it is more than 0, newer manifests may exist on the default branch that this checkout cannot see (typical when the run starts from an old branch): say so in the report header. `behind=unknown` means the count could not be made: say that instead. State the detected mode and the evidence for it (the `path=` of the manifest, or `NONE` with its `reason=` → ground-up) in the report's header, with the skipped counts. When in genuine doubt, prefer ground-up for a workstream (a full pass is safe; a skipped delta is a silent gap).
 
diff --git a/tests/skills/test_post_release_contract.py b/tests/skills/test_post_release_contract.py
index 15ff89010..6feefbb16 100644
--- a/tests/skills/test_post_release_contract.py
+++ b/tests/skills/test_post_release_contract.py
@@ -785,8 +785,9 @@ def test_wave_one_reads_the_anchor_commit_with_git_show_and_never_checks_it_out(
 def test_the_diff_base_rule_is_in_order_and_a_missing_anchor_object_means_ground_up():
     wave = _wave(1)
     assert "**The diff base.**" in wave
+    paragraph = wave[wave.index("**The diff base.**") :]
     order = [
-        wave.index(word)
+        paragraph.index(word)
         for word in (
             "`--since` when given",
             "`anchor_check=OBJECT_OK`",
@@ -802,6 +803,17 @@ def test_the_diff_base_rule_is_in_order_and_a_missing_anchor_object_means_ground
     )
 
 
+def test_the_additive_bullet_and_the_baseline_bullet_use_the_one_diff_base():
+    wave = _wave(1)
+    (bullet,) = [ln for ln in wave.splitlines() if ln.startswith("- **Additive")]
+    assert "compute the delta from the diff base to this release's ref" in bullet
+    assert "between that baseline tag and this one" not in bullet
+    assert "neither `--since` nor a stored anchor" in bullet
+    baseline = _line_starting("- **Detect previous release tag**")
+    assert "`<prev_base>` is the diff base of Wave 1" in baseline
+    assert "stored anchor, else" not in baseline
+
+
 def test_the_stub_call_passes_the_anchor_and_the_run_header_records_it():
     wave = _wave(2)
     assert "`--anchor <anchor>`" in wave and "`--since <commit>`" in wave

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T6.AC1 at=src/superclaude/skills/sc-post-release-protocol/SKILL.md:150 anchor=src/superclaude/skills/sc-post-release-protocol/SKILL.md:154 chk=n,y,n,n family=diff-base-order fix=reword the Additive bullet so the delta runs from the diff base of the paragraph below instead of that baseline tag, and say an unusable baseline tag makes the run ground-up only when neither --since nor an anchor_check=OBJECT_OK anchor gives a base first=A1 origin=inherited: the unchanged Additive bullet still tells the run to diff from the baseline tag while the new diff base paragraph puts --since and a stored anchor first
F1.2 sev=blocking trigger=B2 ac=T6.AC1 at=src/superclaude/skills/sc-post-release-protocol/SKILL.md:118 anchor=src/superclaude/skills/sc-post-release-protocol/SKILL.md:154 chk=n,y,n,n family=diff-base-order fix=replace the parenthetical with (<prev_base> is the diff base of Wave 1; <this_ref> is this release's tag, or its anchor commit before the tag) first=A1 origin=new: the new parenthetical defines prev_base as the stored anchor else prev_tag, leaving out --since and the missing-anchor-object rule

Saved-probe re-check hit locations (may be empty): 118:- **Detect previous release tag** (for additive mode): call `uv run --no-project python "<skill base>/scri
150:- **Additive (subsequent runs)** (`FOUND`): a complete manifest names a tag below `<version>`. Judge the b
154:**The diff base.** It is, in order: `--since` when given; else the baseline's stored `anchor_commit` when 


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
