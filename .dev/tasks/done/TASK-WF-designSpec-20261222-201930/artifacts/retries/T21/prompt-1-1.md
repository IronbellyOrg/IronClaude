0e1f1b624fcb4a34d91d6f314fa8911c1f6dad3b
Review one task for spec compliance.

Task brief: ## Task 21: Add the run-folder ignore line, the change log entry and the user guide entry, then run the final gates

Depends on: Task 20

Serves: REQ-02, REQ-19, REQ-22, REQ-33, REQ-36, REQ-38, REQ-41, REQ-42, REQ-45 (design steps 10 and 11; section 9 R7 to R9 and the section 10 gates; Added: worker continuation, safe resume, extension coverage).

Covers: REQ-1572002

Edit `.gitignore`: after the `.dev/run-contracts/` line add the two lines of section 9 R7 (the comment line and `.dev/skill-creator/`). Edit `CHANGELOG.md`: under `## [Unreleased]`, before the first existing `###` heading, add the entry of section 9 R8 with the heading `### New: /sc:skill-creator creates a new command and protocol skill pair (issue 1572)` (the heading label `New:` is required by release prep). Edit `docs/user-guide/commands.md`: add the table row after the `/sc:design` row of `### 3. IMPLEMENTATION` and the new section (when to use, what it does, syntax, options, examples, who runs it with the worker and exclusive-use rules, MCP servers: none) before the heading of `/sc:analyze`, the section 9 R9 text. The developer guide is not edited. No entry types a branch name. Add the G13 test `test_gitignore_ignores_the_run_folder` to `tests/skills/test_skill_creator_protocol.py`.

This is the last task, so it also runs the gates of section 10 with the current tooling and writes one line per gate (the exact command and its exit code) to `./artifacts/t21-gates.log`: `make sync-dev`; `make verify-sync` (command activation and distribution copies agree); `make lint`; `scripts/ruff.sh check src/ tests/`; `scripts/ruff.sh format --check src/ tests/`; `make ci-check`; the targeted pytest line of section 10 gate 5 plus `tests/identity/test_no_typed_names.py`, `tests/identity/test_roles_file.py`, `tests/skills/test_primitive_dual_surface_lookup.py`, `tests/skills/test_mcp_proxy_names.py`, `tests/skills/test_model_alias_policy.py`, `tests/cli/test_install_retired_files.py` and `tests/cli/test_issue_body_templates.py`; `make test`. A failure that was present before this change is named apart and never recorded as a pass. It also writes `./artifacts/t21-added-proof.md` naming, for the worker-continuation requirement, the safe-resume requirements and the extension coverage requirement, the tests that ran and their observed results against the original need, so the final review can read the functional proof for each addition.

Acceptance criteria:
- `git check-ignore -q .dev/skill-creator/` exits 0 and `.dev/tasks` is not ignored by the new line.
- The CHANGELOG heading begins `### New:` and `uv run pytest tests/release_prep -q` passes, which exercises the heading-label rule of `scripts/release_prep.py` (`LABELS`).
- The user guide table row links to a heading anchor that exists, and the section lists the three options rows and the three examples of section 2.1.
- `./artifacts/t21-gates.log` has one line per gate with its exit code and every gate exits 0, or each failure is shown to exist on the base without this change and is listed apart.
- `./artifacts/t21-added-proof.md` lists for each of the three additions the stable requirement reference, the named tests (including `test_authorized_continuation`, `test_workers_can_start_and_transfer_within_authority`, the ownership and resume tests, `test_added_behaviour_reaches_verification`, `test_missing_addition_coverage` and `test_justified_variation_and_none`), the expected and observed values, and the result of the local both-starting-points rehearsal.
- `git status --porcelain --untracked-files=all` lists, beyond the folders that were already untracked before Task 1 (the brainstorm and issue working folders, which are recorded in `./artifacts/t01-baseline-untracked.txt`, written by Task 1), only the fifteen new files, the nine existing files of section 9, this plan's own package and the reflect output folders; no path under the `make sync-dev` mirror folders is staged or committed.

AC ids: T21.AC1, T21.AC2, T21.AC3, T21.AC4, T21.AC5, T21.AC6
Global constraints: ## Constraints

- `./source.md` is the design spec and is the only source. A "section" or "Appendix" named in a task is a part of `./source.md`. Where the design gives exact text (strings, tables, template files, test names), the file holds that text, except for the base adaptations listed below. The background files `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (sections R3 and R4) and `.dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md` may be read for the refs of Phase 4; the spec wins where they differ. Neither file is edited or committed.
- Scope is the fifteen new files of section 1 and the nine existing files of section 9. No edit of the developer guide, of `src/superclaude/templates/documents/skill_template.md`, of `src/superclaude/core/CLAUDE.md`, of `UNATTENDED_EXPECT`, or of any worker permission. No plugin copy of the new skill. No `## Unattended mode` section. No flag `--resume`, `--depth`, `--unattended`, `--name`, `--output`, `--brainstorm` or `--implement`.
- Worker eligibility (REQ-41, owner ruling 14): workers may invoke the command. There is no new worker flag, mode, permission or creator-specific ban. Before each action the session applies the existing worker contract (`src/superclaude/core/WORKER-CONTRACT.md`) including the effect of a nested call; before an action the worker may not perform, the saved run files go to the authorized coordinator, which continues the same run without a new intake; if that is impossible the run stops at that step with `E-SKC-STEP-FAILED`. Invocation, nesting and a passing review grant no rights.
- Safe start and continuation (REQ-39, REQ-42, REQ-44, owner ruling 15): a new run needs a dedicated, clean checkout on a feature branch with no unrelated commits; the creator makes no worktree; exclusive use through completion or resume is a condition of invocation, not a detected lock; a resume uses the saved baseline and records, never a fresh clean-start test; uncertain ownership stops before anything is published; no text may claim that isolation detects concurrent edits.
- Starters are not ceilings (REQ-45, owner rulings 16 and 17): the six templates are substantive starting points. Only mandatory repository checks and owner instructions bind a generated skill. Every accepted addition that no starter covers carries one stable requirement reference, its originating need, rationale, component or output, expected behaviour and functional test through the handoffs, Workflow tasks and acceptance criteria, Workflow's Reflect comparison, Implement's evidence and the final functional verification. A reasoned "Added: none" is valid; no addition is invented; no new routine pause.
- Base adaptation 1, branch roles: branch names are not typed in installed text. `tests/identity/test_no_typed_names.py` fails on a branch name in backticks, after `origin/` or `refs/heads/`, or after `--base`, anywhere under `src/superclaude/{commands,skills,agents,core,hooks,templates}`. The development, staging and release branches are read from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model: function `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`). Wherever `./source.md` types a branch name in text that lands under those roots (the spec lines that name the three protected names, `origin/<name>` and `--base <name>`), write a role phrase or a placeholder instead: "a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate), `origin/<development-branch>` for the base, and `--base <development-branch>` in the pr-submit call, where the value is read from `roles.development`. `scripts/creator.sh` reads the roles itself, so `pr-lookup` and `gate` take no base argument. A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`. The spec positions that type a protected-branch or base name in text that lands under the installed roots are `./source.md` lines 157, 197, 217, 218, 227, 281, 293, 485, 491, 536, 567, 580, 757 and 1098; each is rewritten as above (the spec's own test text at lines 828, 835, 858 and 861 describes fixtures in a temporary repository and may keep literal names there, but the fixture repository still reads the roles from its copy of the roles file). Where a test of group G5 or G13 pins a spec string that this adaptation changes (the protected-branch phrase, the base value in the pr-submit call, the roles-file clause of the first error row), the test pins the adapted text, never the spec's literal branch names. Test files under `tests/` may name branches of their own temporary repository, and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.
- Base adaptation 2, current tooling: the design predates 165 commits. Linting and formatting go through `scripts/ruff.sh` (`scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`), not `uv run ruff`. `make lint` runs `lint-architecture` then `scripts/ruff.sh check .`. `make ci-check` (the CI test selection of issue 1420) joins the gate list. Anchors the design gives as line numbers (the routing table, section 3.13 of the guide, the user guide, the catalogue, the G02 step file, `_POST_REFRESH_ADDITIONS`, the write-verb classification, the Makefile) have moved: locate each by its content. The grounded drift table is in `./artifacts/codegraph-grounding.md`.
- Shipped text carries no pointers into other files by line: the design cites many `file:line` positions (for example of the pr-submit skill, the worker contract and the test files) as evidence for the design only. Do not copy a line number, a change code or a requirement id into `SKILL.md`, a ref, the command, a template or the script; name the file and the rule in words (the text rules table of section 7, row "No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file", and the repository's own cross-file pointer test).
- Mirror order: run `make sync-dev` before any check that compares the `src/superclaude` folders with their mirror copies (`make verify-sync`, the parity tests), because those copies are generated and not committed.
- Local only: no test, rehearsal or task makes a live branch, a push to GitHub, a pull request or an account change. Rehearsals use a local bare `origin`, a fake `gh` that records attempted writes, a fake `uv` and stand-in proof files. The first real creation run is not part of this plan.
- Repository rules for new text: only the five classified write-verb lines of section 9 (R10) may match `WRITE_VERB_RE` (the git and gh write verbs, for example `git add`, `git commit`, `git push`, `gh pr`, as defined in `tests/skills/test_worker_contract.py`), so where an exact design sentence in `SKILL.md`, a ref other than the four git lines of `refs/submit.md`, the command or a template names such a command (for example the commit command in a Will Do item), reword it to name the action (stage, commit, push, look up the pull request) without the command text; every `gh` line names its repository; the one pause line `DECISION NEEDED:` is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none (the only other holders are the sentence of `templates/scaffold/ref.md` and the comment of `templates/run/intake.md`, carried byte for byte from Appendix A.3 and A.5); no double-brace placeholder outside `templates/`; no `src/superclaude/` path that tells an agent to read another primitive; every installed skill path under the home `.claude` folder has its project-folder twin named on the same line (the dual-surface rule that `_home_only_skill_lines` checks). The mirror copies that `make sync-dev` writes are not part of the change.
Start sha: 0e1f1b624fcb4a34d91d6f314fa8911c1f6dad3b
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t21-added-proof.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t21-added-proof.md
new file mode 100644
index 000000000..a80952e4a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t21-added-proof.md
@@ -0,0 +1,82 @@
+# Task 21 proof: the three additions reach a functional result
+
+All runs below were made on 2026-12-23 in this checkout with `uv run pytest ... -v -p no:cacheprovider`
+(full output kept in /tmp/t21/proof-script.out while this task ran). The rehearsals are local only: a
+bare local origin, a recording `gh` stand-in, a stand-in `uv` and stand-in proof files; no branch,
+push, pull request or account change was made on GitHub.
+
+Stable references are the ones the plan names in its Constraints (worker eligibility REQ-41; safe
+start and continuation REQ-39, REQ-42, REQ-44; starters are not ceilings REQ-45). The issue
+criterion this task closes is REQ-1572002 (the task's Covers line).
+
+## 1. Worker continuation (REQ-41)
+
+Original need: a worker may start the same run with no new flag, mode or permission; before a step it
+may not perform, the authorized coordinator continues the same saved run with no new intake; if that
+is impossible the run stops at that step with `E-SKC-STEP-FAILED`.
+
+| Test (file) | Expected | Observed |
+|---|---|---|
+| `test_workers_can_start_and_transfer_within_authority` (test_skill_creator_protocol.py) | only `--capture` and `--from` flags, no `## Unattended mode`, the exact worker, transfer and stop sentences in the command, `SKILL.md` and `refs/submit.md` | `PASSED [100%]`, `7 passed, 78 deselected` for the seven protocol-file tests run |
+| `test_authorized_continuation` (test_skill_creator_script.py) | ordinary session and full-submit worker finish with 1 commit, 1 push of the feature branch only, 1 stand-in `pr create`; a refused plan gate makes no push; a local-commit-only worker and a worker without staging authority hand off at wave 5 as `Handoff(5, ("stage",))` with no git write, no staged change, no build call and no `gh` call; the authorized coordinator then continues the same run with no new intake, name check, replanning or duplicate stand-in call | `test_authorized_continuation PASSED` |
+| `tests/skills/test_worker_contract.py` (existing contract and the five classified write-verb rows) | all pass | `1645 passed, 1 warning in 6.16s` |
+
+## 2. Safe resume (REQ-39, REQ-42, REQ-44)
+
+Original need: a rerun resumes from saved files and the saved baseline; a path of uncertain ownership
+stops before anything is staged or published (`E-SKC-OWNERSHIP`, `E-SKC-PARTIAL-STAGE`); the
+person's work is left as it was; a push is never repeated and never made when the branch moved.
+
+Ran (all `PASSED`, 65 passed in the whole selection, `exit=0`, 220.35 s): `test_baseline_and_snapshots_are_written_once`,
+`test_staged_user_work_survives_and_is_not_committed`, `test_branch_and_saved_run`,
+`test_partially_staged_unrelated_path_stops_untouched` (5 cases), `test_new_unrelated_file_mid_run_is_left_out`,
+`test_approved_path_dirty_before_the_run_stops`, `test_person_edit_before_the_build_is_told_apart` (direct, interrupted, transfer),
+`test_run_files_recorded_by_the_build_are_committed`, `test_approved_file_edited_after_the_build_stops` (matches, differs),
+`test_claude_paths_are_left_out`, `test_interrupted_build_without_edits_resumes_and_publishes_only_approved` (stop, cutoff),
+`test_cutoff_with_unproven_task_changes`, `test_person_edit_to_an_approved_file_during_the_interruption_stops` (stop, cutoff),
+`test_person_edit_to_a_path_no_task_names_stops`, `test_person_edit_to_a_completed_tasks_file_stops`,
+`test_person_edit_to_an_unapproved_file_is_left_out`, `test_restored_edit_resumes_automatically`,
+`test_second_interruption_is_checked_against_the_latest_attempt`, `test_crash_after_the_final_review_uses_its_state_digest` (same, changed),
+`test_edit_during_a_running_attempt_to_a_path_no_task_records_stops`, `test_commit_made_during_the_run_stops`,
+`test_missing_implement_snapshot_counts_as_uncertain`, `test_unrelated_package_stays_staged_and_out_of_the_commit`,
+`test_own_package_is_in_the_commit`, `test_index_after_the_commit_keeps_unrelated_staged_work`,
+`test_rerun_after_the_commit_adopts_it_and_never_commits_twice`, `test_push_landed_but_not_recorded_is_not_pushed_again`,
+`test_push_retry_refuses_when_the_branch_moved_or_the_commit_is_gone` (branch_moved, commit_gone, head_moved),
+`test_interruptions_after_the_commit_and_after_the_push_submit_once` (after-commit, after-push),
+`test_run_folder_survives_and_lists_what_was_left_out`.
+
+Also run and passed in test_skill_creator_protocol.py: `test_stop_lines_are_present`, `test_error_rows`, `test_will_do_states_the_write_scope`,
+`test_the_only_write_verb_lines_are_the_five_classified_lines`, `test_gitignore_ignores_the_run_folder`, `test_routing_row`
+(`7 passed, 78 deselected`).
+
+Expected and observed (from the assertions of these tests): a stop prints `E-SKC-OWNERSHIP` or
+`E-SKC-PARTIAL-STAGE` before any stage or push, the run files are unchanged by the stop, no second
+commit (`rev-list --count origin/<dev>..HEAD` is 1 after a finished run), exactly one push call and one
+`pr create`, and the left-out paths are listed in `stage.txt` or `commit.md`. Observed: every one of the
+tests above passed.
+
+## 3. Extension coverage (REQ-45)
+
+Original need: an accepted addition that no starter covers carries one stable reference from intake
+through the merged requirement, the spec's Added row, the plan task and criterion, the review's
+coverage, the delivered script and its test, to the final evidence; a missing link stops the run; a
+reasoned "Added: none" is valid and invents nothing.
+
+| Test | Expected | Observed |
+|---|---|---|
+| `test_added_behaviour_reaches_verification` | for `ADD-01` and again for `REQ-DEDUP-7`: every link covered; the briefing lists one pull request once: expected entries 1; test file prints `ok`; deduplication replaced by a pass-through: actual entries 2, test exit non-zero, gap `result`; test removed: gap `test` | `PASSED`; the freshly rewritten `artifacts/t17-added-proof.md` says, for both references: `expected entries: 1`, `actual entries ...: 1`, `delivered test file run on its own: prints ok, exit 0`, `actual entries 2, test exit non-zero, verification gap: result`, `verification gap: test` |
+| `test_missing_addition_coverage` (16 cases: requirement, rationale, component, behaviour, task, criterion, review, script, test, result, skipped_review, empty_added_row, unsupported_none, none_without_reason, disconnected_script, two_entries) | each case stops with `coverage: refused E-SKC-STEP-FAILED <wave> <link>` (or the mechanical `wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete ...`), nothing built or published, and the same stop again on a rerun | all 16 `PASSED` |
+| `test_justified_variation_and_none` | reasoned none: no `dedupe` file committed, the original need still verified (2 distinct pull requests give 2 entries), `next: 8 -`, no stand-in called twice; a long justified reference passes; the shared checks accept both valid shapes and fail a pair that lost its Activation | `PASSED` |
+
+## 4. Local rehearsal of both starting points
+
+`test_both_starting_points_end_to_end[idea]` and `test_both_starting_points_end_to_end[repeated]` (a
+`--capture --from notes.md` line): wave 0 gives `Next(1, "-")`; the same line rerun at every wave
+boundary resumes at the right wave (`open-run ... rerun`); the final `next` is `Next(8, "-")`; one
+run folder, one commit, one push of the feature branch only, one stand-in pull request; `commit.md`
+holds `plan gate: ok`, `pushed: yes` and the branch; `pr-lookup` ends `pr: done <number>`; the last
+`wave-check` is `wave-check: ok 7`. Observed: `test_both_starting_points_end_to_end[idea] PASSED` and
+`test_both_starting_points_end_to_end[repeated] PASSED`.
+
+The whole file `tests/skills/test_skill_creator_script.py` also ran once in full after the last comment edit of
+`creator.sh` (gate 7 of `t21-gates.log`: `2760 passed, 1 warning in 419.41s`), and again inside `make test`.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t21-gates.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t21-gates.log
new file mode 100644
index 000000000..72baa3c6e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t21-gates.log
@@ -0,0 +1,15 @@
+make sync-dev | exit=0
+make verify-sync | exit=0
+make lint | exit=0
+scripts/ruff.sh check src/ tests/ | exit=0
+scripts/ruff.sh format --check src/ tests/ | exit=0
+make ci-check | exit=0
+uv run pytest tests/skills/test_skill_creator_protocol.py tests/skills/test_skill_creator_script.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_step_files.py tests/skills/test_turn_end_marker.py tests/skills/test_review_severity_rule.py tests/agents/test_tavily_tool_parity.py tests/recommend/test_routing_refresh.py tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/commands/test_frontmatter_delimiters.py tests/skills/test_worker_contract.py tests/docs/test_post_release_docs.py tests/identity/test_no_typed_names.py tests/identity/test_roles_file.py tests/skills/test_primitive_dual_surface_lookup.py tests/skills/test_mcp_proxy_names.py tests/skills/test_model_alias_policy.py tests/cli/test_install_retired_files.py tests/cli/test_issue_body_templates.py -v -p no:cacheprovider | exit=0
+make test | exit=2
+# Listed apart (not passes): make test exit=2 is 3 failed, 46992 passed, 118 skipped, 8 xfailed. The 3 failures are file-mode tests of scripts this change does not touch:
+# FAILED tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755
+# FAILED tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755
+# FAILED tests/skills/test_release_testing_build_template.py::test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n
+# Cause: in this checkout those scripts are on disk with mode 0700 (the index says 100755; 55 files under src/, scripts/ and tests/ are 0700, dated 2026-12-21 17:26, before this work), and the tests want exactly 0755.
+# Base proof: git clone --local --no-hardlinks . /tmp/base-check (committed base 8f6e5411d); the same 3 tests in that clone: 3 passed (files there are 0755). The clone was removed. So the failure is not on the base and is not caused by this change: it is the file mode of this working checkout. Not a pass. Fix, for the coordinator to decide: chmod 755 on those files (no content or index change).
+# make ci-check needs no registration: lanes.yaml has no time or slow-test rule; tests/skills/test_skill_creator_script.py and test_skill_creator_protocol.py are inside lane "big" (paths: [tests], run with -n auto) and in the inventory; ledger ok: 191 row(s); check plan: ok.
diff --git a/.gitignore b/.gitignore
index ea39fd51e..9f2578bf0 100644
--- a/.gitignore
+++ b/.gitignore
@@ -263,6 +263,8 @@ uv.lock
 .dev/sweeps/
 # Kept worker return contracts (superclaude contract keep): operator-local copies, never tracked.
 .dev/run-contracts/
+# /sc:skill-creator run folders: the resume files of each run; the task package and the product files are committed instead.
+.dev/skill-creator/
 # e2e-reflect harness sprint-state (same ephemeral exitcode/state, nested
 # under per-scenario test dirs). FU-001 forbids tracking .sprint-exitcode.
 .dev/e2e-reflect/**/sprint-state/
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 7a34af2aa..d9d0af61a 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,12 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### New: `/sc:skill-creator` creates a new command and protocol skill pair (issue 1572)
+
+- `/sc:skill-creator "<what the skill should do>" [--capture] [--from <file>]...` captures an idea or work done by hand again and again, asks one batch of intake questions, rates the new skill's complexity, then runs `/sc:brainstorm` and `/sc:workflow` at the depth that rating picks, `/sc:design` and `/sc:implement`, commits and pushes the feature branch and opens the pull request with `/sc:pr-submit --monitor 3`, with no pause after intake. A rerun of the same line continues from its files in `.dev/skill-creator/<key>/`.
+- Its six starter templates carry the structure of the studied skills, and `tests/skills/skill_checks.py` gives every new skill ten shared structure checks.
+- IronClaude checkouts only; elsewhere it stops before any write.
+
 ### Changed: the launch-level pre-push hook refuses a committed ignored file (issue 1169)
 
 - The pre-push hook (`launch-level-pre-push.sh`) is bumped from version 4 to version 5. For a governed push it runs one new read-only check on the paths the push carries, with a cleared git environment, never over the network and writing no file. An ordinary actor, an unknown actor and a delete-only push still run no git.
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 44f588ddb..2a2211985 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -60,6 +60,7 @@ This page is the per-command reference: exact syntax, options, and what each com
 |---------|---------|------|----------------|
 | [`/sc:implement`](#scimplement---feature-implementation) | Write code | `implement.md` | Yes |
 | [`/sc:design`](#scdesign---system-and-component-design) | Architecture, API, schemas | `design.md` | Report only |
+| [`/sc:skill-creator`](#scskill-creator---create-a-new-skill) | Create a new command and protocol skill pair from an idea or repeated work, through brainstorm, design, workflow, implement and a pull request | `skill-creator.md` | Yes (commits, pushes and opens a pull request) |
 
 ### 4. QUALITY
 
@@ -1270,6 +1271,52 @@ Removed flags stop with `E-LEGACY`, even when a path is also present; pass a spe
 
 ---
 
+### `/sc:skill-creator` - Create a New Skill
+
+**When to use:** Need a new IronClaude skill or command, from an idea or from work you do by hand again and again. Run it in an IronClaude checkout on a feature branch. It is not for editing an existing skill; plan that change with `/sc:workflow`.
+
+**What it does:**
+
+- Wave 0, preflight: checks the checkout, the branch and the index, and opens the run folder `.dev/skill-creator/<key>/`
+- Wave 1, capture: asks one batch of intake questions (with `--capture` or `--from`, it reads the repeated work first), rates the skill's complexity and checks that the name is free
+- Wave 2, brainstorm: runs `/sc:brainstorm` at the depth the rating picks
+- Wave 3, design: runs `/sc:design` and checks that the spec covers the registration list and confirms a command and protocol skill pair
+- Wave 4, plan: runs `/sc:workflow` at the depth the rating picks and keeps the checked plan
+- Wave 5, build: runs `/sc:implement` on the plan, after an ownership check before every attempt
+- Wave 6, commit and push: stages all of `.dev/tasks`, commits only the approved files and this run's task package, and pushes the feature branch
+- Wave 7, pull request: opens one pull request with `/sc:pr-submit --monitor 3`, or attaches to the one that already exists for the branch
+- Wave 8, result: prints one result block, also after a stop
+
+There is no pause after the intake questions. To resume after a stop, fix the cause the stop names and run the same line again: it continues at the first unfinished wave from the files in the run folder.
+
+**Syntax:**
+
+```
+/sc:skill-creator "<what the skill should do>" [--capture] [--from <file>]...
+```
+
+**Options:**
+
+| Argument | Required | Meaning |
+|----------|----------|---------|
+| `"<what the skill should do>"` | yes | One quoted sentence, not empty. For repeated work it says which job to capture. Flag-like text inside it is data. |
+| `--capture` | no | Start from repeated work visible in this chat. At most once. |
+| `--from <file>` | no | A file that holds evidence of the repeated work (an exported conversation, notes, a runbook, a shell history excerpt, an earlier `.dev/` report). Repeatable, one file per flag. Implies `--capture`. |
+
+**Examples:**
+
+```bash
+/sc:skill-creator "summarize the review threads of a pull request into a checklist"
+/sc:skill-creator "turn the release-notes routine I just did by hand into a skill" --capture
+/sc:skill-creator "turn this runbook into a skill" --from <exported-notes.md>
+```
+
+**Who runs it:** a person or a worker, in a dedicated checkout that is clean at the start and on a feature branch with no unrelated commits. Keep exclusive use of the checkout until the run is complete or resumed: nobody else edits, stages or commits in it. There is no new worker flag and no new permission. Before a step the worker may not perform, the authorized coordinator automatically continues from the same files. If that is impossible, the run fails at that step.
+
+**MCP servers:** none
+
+---
+
 ### `/sc:analyze` - Code Analysis
 
 **When to use:** Need a code audit.
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
index 1c2250c34..67dd06faf 100755
--- a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+++ b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
@@ -1111,7 +1111,7 @@ v_wave_check() {
 }
 
 # ---------------------------------------------------------------------------------------
-# Build records and the ownership rule: snapshot, build-check, stage-plan (design 2.6)
+# Build records and the ownership rule: snapshot, build-check, stage-plan
 # The script only reads git and the run files. It never stages, reverts, resets, stashes or
 # deletes. A path whose owner cannot be shown is never published, and no flag overrides it.
 # It claims no detection of edits made while Implement runs: it compares what the records
diff --git a/tests/skills/test_skill_creator_protocol.py b/tests/skills/test_skill_creator_protocol.py
index ff178bbae..9c6fb4351 100644
--- a/tests/skills/test_skill_creator_protocol.py
+++ b/tests/skills/test_skill_creator_protocol.py
@@ -2487,6 +2487,49 @@ def test_routing_row() -> None:
     assert "stops before any write outside an IronClaude checkout" in cells[2]
 
 
+GITIGNORE_COMMENT = (
+    "# /sc:skill-creator run folders: the resume files of each run; "
+    "the task package and the product files are committed instead."
+)
+
+
+def _check_ignore(path: str) -> int | None:
+    """Exit code of `git check-ignore` for a path, or None outside a git checkout."""
+    done = subprocess.run(
+        ["git", "check-ignore", "-q", "--no-index", path],
+        cwd=REPO_ROOT,
+        capture_output=True,
+        text=True,
+        timeout=60,
+        check=False,
+    )
+    return done.returncode if done.returncode in (0, 1) else None
+
+
+def test_gitignore_ignores_the_run_folder() -> None:
+    lines = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
+    assert lines.count(".dev/skill-creator/") == 1
+    index = lines.index(".dev/skill-creator/")
+    # the two lines sit right after the kept-contract folder line
+    assert lines[index - 1] == GITIGNORE_COMMENT
+    assert lines[index - 2] == ".dev/run-contracts/"
+    # the rule ignores only the run folder: .dev/tasks is never ignored
+    rules = [
+        ln.strip()
+        for ln in lines
+        if ln.strip() and not ln.lstrip().startswith(("#", "!"))
+    ]
+    assert not [r for r in rules if r.startswith(".dev/tasks")]
+    # the folder the skill's own run writes is the one the line names
+    assert ".dev/skill-creator/<key>/" in _read(SKILL_MD)
+    ignored = _check_ignore(".dev/skill-creator/example-key/intake.md")
+    if ignored is not None:  # a git checkout: ask git itself
+        assert ignored == 0, "the run folder is not ignored"
+        assert _check_ignore(".dev/skill-creator/") == 0
+        assert _check_ignore(".dev/tasks/to-do/example/example.md") == 1
+        assert _check_ignore(".dev/tasks/to-do/example/artifacts/proof.md") == 1
+
+
 def test_no_plugin_copy_and_old_template_untouched() -> None:
     assert not (
         REPO_ROOT / "plugins" / "superclaude" / "skills" / CREATOR_DIR.name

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
