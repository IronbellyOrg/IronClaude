---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-091912
version: "1"
priority: High
created_date: "2026-12-27"
---

# Retire the hand-kept plugin copy and its build

Source: ./source.md
Goal: `plugins/superclaude/` and its build no longer exist, no built package carries a `superclaude/_plugins` folder, and tests and current documents say so.

## Constraints

- The retire answer (D1-a) is chosen, so the rebuild answer is not built. The owner did not answer this question himself or herself: `/sc:decide` picked it (run `20261227T091114Z-1671-1667-1786`, question d3), relayed by the coordinator on 2026-12-27, quoting the owner's chat words of that day: "for my approvals coming up, run /sc:decide and decide for yourself". It covers edits outside the issue's file list and a diff over 400 changed lines. Nothing is merged until the coordinator has told the owner and they have had the chance to stop it.
- One pull request. The deletion, the packaging lines and the tests that read the tree must land together, so the work is not split into parts.
- Remove plugin-only cases and mirror assertions only. Every check of a file under `src/superclaude/` stays as strong as it was.
- Do not edit the protected rule section of `CLAUDE.md` about hardcoded source paths (line 84); its text is checksum-pinned by `tests/core/test_project_claude_md_absolute_rules.py`.
- Do not touch the root `agents/`, `commands/`, `skills/` folders, `.claude-plugin/plugin.json`, `.dev/estimation/`, synthetic `plugins/...` strings in test fixtures, or historical records (`CHANGELOG.md`, `docs/testing/v*`, `docs/testing/master-*`, `docs/designs/`, `docs/architecture/`, `docs/generated/`, `docs/memory/`).
- Never run `make sync-plugin-repo` or any install on this machine. Ask the coordinator before running `make test`.
- File no follow-up issue. Record what is left as known notes in the pull request body.

## Phase 1: Free the tests from the plugin copy

## Task 1: Remove plugin-copy cases from the implement and workflow skill tests

While the tree still exists, remove every case, parameter and assertion that reads `plugins/superclaude` from these files in `tests/skills/`: `test_implement_commit_option.py`, `test_implement_commit_rules.py`, `test_implement_evidence.py`, `test_implement_saved_prompt_rule.py`, `test_implement_unattended.py`, `test_implement_unattended_report.py`, `test_task_workspace_lifecycle.py`, `test_task_workspace_smoke.py`, `test_reflect_input_snapshot.py`, `test_confirmation_channels.py`, `test_workflow_archive.py`, `test_workflow_criteria_citation.py`, `test_workflow_remediation.py`, `test_worker_contract.py`, `test_git_protocol.py`, `test_closeout_protocol.py`.

Acceptance criteria:
- A search for `plugins` in those files finds no line that builds or reads a path under `plugins/superclaude`.
- `uv run pytest` on exactly those files passes.
- The diff removes no assertion about a `src/superclaude/` file.

## Task 2: Remove plugin-copy cases from the review, issue and policy skill tests

Depends on: Task 1

Same rule for these files in `tests/skills/`: `test_codegraph_adoption.py`, `test_issue_protocol.py`, `test_issue_worker_agents.py`, `test_mcp_proxy_names.py`, `test_model_alias_policy.py`, `test_release_prep_ends_at_open_pr.py`, `test_review_brief_placement.py` (including its read of the build script), `test_review_loop_extension.py`, `test_review_old_rule_scan.py`, `test_review_prompt_overrides.py`, `test_review_severity_mapping.py`, `test_review_severity_rule.py`, `test_spec_panel_diffgate_fold.py`, `test_spec_panel_review_loop.py`, `test_spec_panel_stoprule_unattended.py`, `test_release_testing_build_template.py` (remove only `GUIDE_COPY`, defined near line 1803, and the byte comparison against it near line 1864; keep the source guide checks). Where a hash or allow list holds a row for a plugin path, drop that row too.

Acceptance criteria:
- A search for `plugins` in those files finds only synthetic fixture strings, each of which the task evidence names.
- `uv run pytest` on exactly those files passes.
- The diff removes no assertion about a `src/superclaude/` file.

## Task 3: Remove plugin-copy cases from the command, core, docs and recommend tests

Same rule for: `tests/commands/test_closeout_command.py`, `test_help_text_fixes.py`, `test_impact_command.py`, `test_routing_plugin_parity.py` (keep the file, because release step files name it; keep only a source check that the `sc-recommend` skill folder holds no routing-guide copy of its own, and drop the check that `src/superclaude/commands/README.md` names the mirrored commands, which Task 7 removes), `test_workflow_command.py`, `test_worktrees_command.py`; `tests/recommend/test_routing_refresh.py` (line 628) and `tests/recommend/fixtures/routing_refresh_cases.json` (entries T69 and T70, lines 468-469, must name tests that still exist); `tests/core/test_approved_plan_rule_copies.py`, `test_codegraph_guide.py`, `test_how_we_work_post_release_route.py`, `test_how_we_work_routing_table.py`, `test_how_we_work_worktree_policy.py`; `tests/docs/test_chrome_devtools_mcp_removed.py`, `test_retired_docs_absent.py`. Guards that only assert a retired file is absent may stay.

Acceptance criteria:
- A search for `plugins` in those files finds only absence guards, each of which the task evidence names.
- `uv run pytest tests/commands tests/core tests/docs tests/recommend -q` passes.

## Task 4: Remove plugin-copy cases from the CLI, hook, agent, identity and version-control tests

Same rule for: `tests/agents/test_agent_frontmatter_policy.py`, `test_workflow_reviser_readonly.py`; `tests/cli/test_install_hooks.py`, `test_install_mcp_registry.py`, `test_issue_body_templates.py`, `test_coordinator_standing_branch.py` (the `plugins` entry of its place list); `tests/hooks/test_auggie_flag_clear_mcp_prefix.py`, `test_launch_level_guard.py`, `test_launch_level_guard_l2_tokens.py`, `test_launch_level_guard_registration.py`; `tests/identity/test_roles_file.py`; `tests/vcs/test_evidence_policy.py`. The source copies of the launch guard and hook scripts keep all their tests.

Acceptance criteria:
- A search for `plugins/superclaude` in those files prints nothing.
- `uv run pytest tests/agents tests/cli tests/hooks tests/identity tests/vcs -q` passes.

## Phase 2: Remove the build and the tree

## Task 5: Remove the plugin build, its version file and the installer fallback

Depends on: Task 2

Delete `scripts/build_superclaude_plugin.py` and `VERSION`. In `Makefile` remove `PLUGIN_DIST`, `PLUGIN_REPO`, the `build-plugin` and `sync-plugin-repo` targets, their names on the `.PHONY` line and their two help lines. In `src/superclaude/cli/install_commands.py`, function `_get_commands_source`, remove the fallback to `plugins/superclaude/commands` and its docstring line, keeping the return of the package `commands` folder. Its callers `install_commands` and `list_available_commands` in the same file must behave the same in a source checkout.

Covers: REQ-1786012

Acceptance criteria:
- The regenerate check (`make build-plugin` exits 0 and a drift test) does not apply under the retire answer: the target is gone, and the task evidence says so.
- Before deleting, the evidence `./artifacts/t5-refs.md` records `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for both deleted files, and each current hit is updated or explained; unrelated names that only contain the text `VERSION` may be explained as one group.
- `uv run pytest tests/unit/test_cli_install.py tests/cli -q` passes, and `list_available_commands()` still returns the source commands.
- Start state: none, launch path unchanged: src/superclaude/cli/install_commands.py:145

## Task 6: Delete the plugin tree together with its packaging lines and baselines

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5

In one change: delete the whole `plugins/superclaude/` folder; in `pyproject.toml` remove `plugins/**`, the `"plugins" = "superclaude/_plugins"` force-include and `plugins/` from the source-archive list; in `tests/unit/test_cli_install.py` remove the `_PLUGIN_RESOURCES` baseline, the plugin root of `_force_include_roots` and the plugin-only tests, and add one test that fails when `pyproject.toml` packages a `plugins` folder again; in `tests/skills/test_release_testing_baselines.py` remove the plugin-copy half and keep the `gh` call scan; delete `docs/testing/release/plugin-drift.md`; change row P1 in `docs/testing/release/XC-cross-cutting.md` (its Do block at lines 408-416 and its expected result must stop listing the plugin folder and `plugin-drift.md`); in `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (line 34) keep the row id P1, remove the `plugins/**` path pattern and rename the row to what it still checks; update any line of `docs/testing/release/G01-routing-help.md` that describes a plugin copy; remove the `plugins/superclaude/core/RESEARCH_CONFIG.md` entry from `.secrets.baseline`.

Covers: REQ-1786001, REQ-1786007

Acceptance criteria:
- `uv run pytest tests/unit/test_cli_install.py -q` passes, including the new packaging test.
- `uv build` succeeds and the wheel listing has no `_plugins` folder; the listing summary is in `./artifacts/t6-wheel.md`.
- `uv run pytest tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_build_template.py tests/commands/test_release_testing_command.py -q` passes.
- The reference search for each removed file or folder is recorded in `./artifacts/t6-refs.md`, made before the deletion.
- Start state: none, launch path unchanged: pyproject.toml:82

## Phase 3: Documents and record

## Task 7: Update the current documents that describe the plugin copy

Depends on: Task 6

Edit so each says what is true now: `CLAUDE.md` (line 116 target list; line 186 routing-guide copy sentence; not line 84), `README.md` (lines 183 and 202), `PROJECT_INDEX.md` (line 26), the README files under `src/superclaude/agents/`, `commands/`, `hooks/` and `scripts/` (the hooks and scripts ones must name `src/superclaude/` as the place to edit); delete `docs/developer-guide/plugin-mirror.md` and its links in `docs/developer-guide/README.md` and `documentation-index.md`; update `SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, `agent-dispositions.md` (the plugin-copy column), `codegraph-integration.md`, `review-severity-rule.md` (row h), `test-suite-and-ci.md` (lines 40-41, including its link to the deleted page) and `technical-architecture.md` (only the note at line 625; the archived block at lines 627-669 is checksum-locked and stays unchanged) in the same folder; also `docs/reference/model-aliases.md` (line 35, R1), `docs/testing/release/README.md` (line 15) and `docs/user-guide/commands.md` (line 571).

Covers: REQ-1786008, REQ-1786002

Acceptance criteria:
- `docs/testing/release/plugin-drift.md` is gone and the `CLAUDE.md` routing-guide sentence no longer requires a plugin copy.
- R2: before deleting `plugin-mirror.md`, `./artifacts/t7-refs.md` records `git grep -n -F 'plugin-mirror.md' -- . ':!.dev' ':!.claude-audit'`, and each hit is updated or explained.
- `make sync-dev && make verify-sync` exits 0.
- `uv run pytest tests/core tests/docs tests/commands -q` passes, including the pinned `CLAUDE.md` sections.
- Start state: none, launch path unchanged: CLAUDE.md:186

## Task 8: Write the pull request record and check the whole change

Depends on: Task 7

Write `./artifacts/t8-pr-notes.md`, the text the pull request body is built from: one outcome for every finding id in the issue's Findings section (`.dev/issues/1786/worker-plan/issue-body.md`), being fixed by removal, not a defect (with the line that shows it) or a known note; the reference searches; every remaining `git grep -n 'plugins/superclaude'` hit explained; who decided the retire answer. Known notes include the root `.claude-plugin/plugin.json`, the root `agents/` and `commands/` README files that still name the plugin copy, the source `clean_command_names.py` twin, `CLAUDE.md` line 84, the `plugins/` entry in `scripts/release_prep.py` (line 113), and open pull request 1978 on the installer file.

Covers: REQ-1786003, REQ-1786004, REQ-1786005, REQ-1786006, REQ-1786009, REQ-1786010, REQ-1786011, REQ-1786013

Acceptance criteria:
- `uv run pytest -q` passes or each failure is shown to happen without this change; `make lint` exits 0.
- Every hit of `git grep -n 'plugins/superclaude' -- . ':!.dev' ':!docs/testing/v*' ':!CHANGELOG.md'` is explained in the notes.
- Every finding id in the issue has exactly one outcome, and none is moved to a new issue.
- `git diff --name-only` against the base lists no path under `.claude/` or `~/.claude/`, and every file outside the issue's allowed list has a one-line reason.
- The notes state that the pull request is opened only through `/sc:pr-submit --monitor 3`, against `IronbellyOrg/IronClaude`, base branch `integration`.
