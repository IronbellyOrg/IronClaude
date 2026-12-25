# Batch 35 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/commands/test_graph_command.py` — pins the /sc:graph command and its skill (referenced by: pytest discovery, pyproject.toml:103-104; targets `src/superclaude/commands/graph.md` and `skills/sc-graph-protocol/SKILL.md` exist)
- `tests/commands/test_handoff_command.py` — pins the temporary /sc:handoff command, version 0 (referenced by: pytest discovery, pyproject.toml:103-104; targets `commands/handoff.md` and `cli/install_commands.py` exist)
- `tests/commands/test_help_command.py` — content tests for the /sc:help command (referenced by: pytest discovery, pyproject.toml:103-104; target `src/superclaude/commands/help.md` exists)
- `tests/commands/test_help_text_fixes.py` — regression checks for help-text fixes, issues 505, 506, 536 (referenced by: pytest discovery, pyproject.toml:103-104; business-panel and cleanup command copies exist in src, plugins and `commands/`)
- `tests/commands/test_impact_command.py` — pins the /sc:impact command and its skill (referenced by: pytest discovery, pyproject.toml:103-104; targets `commands/impact.md` and `skills/sc-impact-protocol/SKILL.md` exist)
- `tests/commands/test_issue_command.py` — static tests for the /sc:issue command file (referenced by: pytest discovery, pyproject.toml:103-104; targets `commands/issue.md` and `skills/sc-issue-protocol/SKILL.md` exist)
- `tests/commands/test_iteration_clickup_command.py` — pins the /sc:iteration-clickup command file (referenced by: pytest discovery, pyproject.toml:103-104; target `commands/iteration-clickup.md` and its skill exist)
- `tests/commands/test_iteration_plan_command.py` — static tests for the /sc:iteration-plan command (referenced by: pytest discovery, pyproject.toml:103-104; imports `tests/skills/test_iteration_plan_protocol.py`, which exists; command and skill exist)
- `tests/commands/test_plain_language_rule.py` — pins the plain-language rule for documents a person decides on, issue 1298 (referenced by: pytest discovery, pyproject.toml:103-104; `output-styles/pragmatic.md` and `pragmatic-helper.md` exist)
- `tests/commands/test_post_release_command.py` — static tests for the /sc:post-release command (referenced by: pytest discovery, pyproject.toml:103-104; targets `commands/post-release.md` and `skills/sc-post-release-protocol/SKILL.md` exist)
- `tests/commands/test_pragmatic_plain_english.py` — drift guard for the plain-English bullets in the Pragmatic output style (referenced by: pytest discovery, pyproject.toml:103-104; target `output-styles/pragmatic.md` exists)
- `tests/commands/test_release_command.py` — static tests for the /sc:release command (referenced by: pytest discovery, pyproject.toml:103-104; targets `commands/release.md` and `skills/sc-release-protocol/SKILL.md` exist)
- `tests/commands/test_release_prep_command.py` — pins the /sc:release-prep command file (referenced by: pytest discovery, pyproject.toml:103-104; targets `commands/release-prep.md` and `skills/sc-release-prep-protocol/SKILL.md` exist)
- `tests/commands/test_release_testing_command.py` — static tests for the /sc:release-testing command (referenced by: pytest discovery, pyproject.toml:103-104; targets `commands/release-testing.md` and its skill exist)
- `tests/commands/test_research_command.py` — drift guards for the /sc:research command doc (referenced by: pytest discovery, pyproject.toml:103-104; targets `commands/research.md` and `core/RESEARCH_CONFIG.md` exist)
- `tests/commands/test_routing_plugin_parity.py` — checks the plugin copy of the sc-recommend skill mirrors src (referenced by: pytest discovery, pyproject.toml:103-104; both skill folders and `core/HOW-WE-WORK.md` exist)
- `tests/commands/test_sweep_command.py` — drift guards for /sc:sweep, its skill and the sweep chat exception (referenced by: pytest discovery, pyproject.toml:103-104; `commands/sweep.md`, `skills/sc-sweep-protocol/SKILL.md`, `pragmatic.md` exist)
- `tests/commands/test_workflow_command.py` — guards for the /sc:workflow command and skill refs (referenced by: pytest discovery, pyproject.toml:103-104; `commands/workflow.md`, `skills/sc-workflow-protocol/SKILL.md`, `cli/install_skill.py`, template 00 exist)
- `tests/commands/test_worktrees_command.py` — static tests for the /sc:worktrees command, issue 687 (referenced by: pytest discovery, pyproject.toml:103-104; `commands/worktrees.md`, `scripts/worktree_cleanup.py`, `docs/user-guide/commands.md` exist)
- `tests/complexity_facts/__init__.py` — one-line package marker for the complexity-facts tests (referenced by: Python package convention; folder holds 4 live test files)
- `tests/complexity_facts/test_complexity_facts.py` — tests for `scripts/complexity_facts.py`, loaded by file path with importlib (referenced by: pytest discovery, pyproject.toml:103-104; target script exists)
- `tests/complexity_facts/test_complexity_manifest_check.py` — tests for `scripts/complexity_manifest_check.py`, loaded by file path (referenced by: pytest discovery, pyproject.toml:103-104; target script exists)
- `tests/complexity_facts/test_disagreement_report.py` — checks the counts in `docs/reference/complexity-rating-disagreement-diagnosis.md`, issue 1630 (referenced by: pytest discovery, pyproject.toml:103-104; target doc exists)
- `tests/complexity_facts/test_rescore_scripts.py` — pins output of two scripts under `.dev/issues/923/rescore/` (referenced by: pytest discovery, pyproject.toml:103-104; both scripts and `rescore_expected/*.txt` exist; note: a live test that depends on the `.dev/` archive)
- `tests/conftest.py` — shared pytest configuration and fixtures (referenced by: pytest conftest convention; imports `tests/ci_support/lanes.py`, `tests/ci_support/record.py`, `tests/paid/budget.py`, all exist)
- `tests/contracts/__init__.py` — empty package marker (referenced by: Python package convention; folder holds `test_arch_lint.py`)
- `tests/contracts/test_arch_lint.py` — unit tests for the architecture lint walker (referenced by: pytest discovery, pyproject.toml:103-104; targets `src/superclaude/tools/arch_lint.py` and `src/superclaude/contracts/__init__.py` exist)
- `tests/coord_watch/__init__.py` — empty package marker, needed for the relative import of `dry_seed` (referenced by: tests/coord_watch/test_observation.py:42)
- `tests/coord_watch/dry_seed.py` — test-side helper that checks offline whether the watcher would seed on a copied sweep file (referenced by: tests/coord_watch/test_observation.py:42, used at :752 and :765)
- `tests/coord_watch/test_changes.py` — tests the watcher's change detector, issue 1347 (referenced by: pytest discovery, pyproject.toml:103-104; target `src/superclaude/cli/coord_watch/changes.py` exists)
- `tests/coord_watch/test_module.py` — tests the watcher module's four stages (referenced by: pytest discovery, pyproject.toml:103-104; targets `cli/coord_watch/module.py`, `cli/engine/orca.py`, `cli/sweep/classify.py` exist)
- `tests/coord_watch/test_observation.py` — tests the watcher's observation layer (referenced by: pytest discovery, pyproject.toml:103-104; targets `cli/coord_watch/observation.py`, `cli/sweep/probes.py` exist)
- `tests/coord_watch/test_pending.py` — tests the pending wake message and its delivery (referenced by: pytest discovery, pyproject.toml:103-104; target `cli/coord_watch/pending.py` exists)
- `tests/coord_watch/test_send.py` — tests the wake send through a fake Orca executable (referenced by: pytest discovery, pyproject.toml:103-104; targets `cli/coord_watch/send.py`, `policy.py`, `cli/engine/allowlist.py` exist)
- `tests/coord_watch/test_state.py` — tests the watcher's state file load, validate and save (referenced by: pytest discovery, pyproject.toml:103-104; target `cli/coord_watch/state.py` exists)
- `tests/coord_watch/test_target.py` — tests the lookup of the coordinator Run (referenced by: pytest discovery, pyproject.toml:103-104; target `cli/coord_watch/target.py` exists)
- `tests/core/test_approved_plan_rule_copies.py` — checks the copies of the approved-plan start rule agree, issue 1101 (referenced by: pytest discovery, pyproject.toml:103-104; `cli/recommend/prompts.py` and the 6 pinned files exist)
- `tests/core/test_claude_md_routing_block.py` — checks the level table in `core/CLAUDE.md` equals the one in the routing guide (referenced by: pytest discovery, pyproject.toml:103-104; both core files exist)
- `tests/core/test_claude_md_worktree_rule.py` — pins the worktree rule of the project `CLAUDE.md` (referenced by: pytest discovery, pyproject.toml:103-104; target root `CLAUDE.md` exists)
- `tests/core/test_codegraph_guide.py` — drift guards for `core/CODEGRAPH.md` and its plugin copy (referenced by: pytest discovery, pyproject.toml:103-104; both copies and `cli/install_codegraph.py` exist)
- `tests/core/test_default_branch_agreement.py` — checks CLAUDE.md, the PR template, the pre-push hook and reflect name one base branch (referenced by: pytest discovery, pyproject.toml:103-104; `cli/branch_roles.py`, `cli/reflect/config.py`, hook script exist)
- `tests/core/test_how_we_work_post_release_route.py` — pins the post-release wording of the routing guide, issue 1374 (referenced by: pytest discovery, pyproject.toml:103-104; guide and plugin copy exist)
- `tests/core/test_how_we_work_routing_table.py` — contract tests for the routing guide's two machine-read tables (referenced by: pytest discovery, pyproject.toml:103-104; target `core/HOW-WE-WORK.md` exists)
- `tests/core/test_how_we_work_worktree_policy.py` — policy checks for the guide's worktree and branch naming section (referenced by: pytest discovery, pyproject.toml:103-104; guide, plugin copy and `docs/onboarding/ironclaude-onboarding.html` exist)
- `tests/core/test_orca_session_launch_guidance.py` — pins the Orca session launch guidance in two installed files (referenced by: pytest discovery, pyproject.toml:103-104; `core/CLAUDE.md` and `skills/ccsession-tag/README.md` exist)
- `tests/core/test_pr_template_headings.py` — checks the PR template keeps its headings in order, issue 1436 (referenced by: pytest discovery, pyproject.toml:103-104; target `.github/PULL_REQUEST_TEMPLATE.md` exists)
- `tests/core/test_pr_template_launch_contexts.py` — checks the PR template keeps two checklist lines, issue 1272 (referenced by: pytest discovery, pyproject.toml:103-104; target `.github/PULL_REQUEST_TEMPLATE.md` exists)
- `tests/core/test_project_claude_md_absolute_rules.py` — pins checksums of the rule sections of the project `CLAUDE.md`, issue 769 (referenced by: pytest discovery, pyproject.toml:103-104; `CLAUDE.md` and `docs/developer-guide/technical-architecture.md` exist)
- `tests/core/test_research_config.py` — drift guards for the depth profiles in `core/RESEARCH_CONFIG.md` (referenced by: pytest discovery, pyproject.toml:103-104; target exists)
- `tests/core/test_research_routing_rule.py` — pins the research-routing rule in `core/CLAUDE.md`, issue 597 (referenced by: pytest discovery, pyproject.toml:103-104; target exists)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 40 lines of all 50 files were read (the two empty `__init__.py` files have no content). Test targets were checked for existence by file name only; no test was run, and assertions past line 40 were not checked against their targets. Wiring check: grep for `Callable ... = None` and for module-level `*_REGISTRY|_DISPATCH|_HANDLERS|_ROUTER|_BUILDERS` names in the five batch folders returned 0 matches, and no file sits in a provider folder.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
