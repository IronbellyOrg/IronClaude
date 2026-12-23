# Batch 17 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- [ ] `docs/Templates/__init__.py`: empty, outside package and tests, no loader found (grep: 0 references outside `.dev/`, pattern: "docs/Templates|docs\.Templates")

## Need Decision
- [ ] `repro/boundary_fork_repro.py`: crash reproduction, no live referrers; `src/superclaude/cli/pipeline/process.py:213` still uses the reproduced pattern.
- [ ] `scripts/ab_test_workflows.py`: manual A/B tool, referenced only by `docs/memory/` notes; no code or test uses it.
- [ ] `scripts/analyze_workflow_metrics.py`: manual metrics tool, referenced only by `docs/memory/` notes; no code or test uses it.
- [ ] `scripts/merged_pr_log.py`: [wiring] optional callable defaulting to None (line 626); tested at `tests/merged_pr_log/test_merged_pr_log.py:24`.
- [ ] `scripts/worktree_cleanup.py`: [wiring] optional callables defaulting to None (lines 1779, 4265, 4793, 4795); used by `src/superclaude/commands/worktrees.md:56`.

## Keep (verified legitimate)
- `tests/worktree_cleanup/fixtures/README.md`: tests/worktree_cleanup/test_git_facts.py:5
- `tests/worktree_cleanup/fixtures/gh_issue_view.json`: tests/worktree_cleanup/test_git_facts.py:57
- `tests/worktree_cleanup/fixtures/gh_pr_list.json`: tests/worktree_cleanup/test_git_facts.py:51
- `tests/worktree_cleanup/fixtures/gh_pr_view.json`: tests/worktree_cleanup/test_git_facts.py:55
- `tests/worktree_cleanup/fixtures/orca_reference_list.json`: tests/worktree_cleanup/test_facts.py:54
- `tests/worktree_cleanup/fixtures/orca_repo_list.json`: tests/worktree_cleanup/test_facts.py:26
- `tests/worktree_cleanup/fixtures/orca_terminal_list.json`: tests/worktree_cleanup/test_facts.py:56
- `tests/worktree_cleanup/fixtures/orca_worktree_ps.json`: tests/worktree_cleanup/test_facts.py:36
- `plugins/superclaude/__init__.py`: tests/unit/test_cli_install.py:350 (packaged-file baseline)
- `plugins/superclaude/agents/__init__.py`: tests/unit/test_cli_install.py:355
- `plugins/superclaude/commands/__init__.py`: tests/unit/test_cli_install.py:365
- `plugins/superclaude/core/__init__.py`: tests/unit/test_cli_install.py:374
- `plugins/superclaude/examples/__init__.py`: tests/unit/test_cli_install.py:379
- `plugins/superclaude/hooks/__init__.py`: tests/unit/test_cli_install.py:384
- `plugins/superclaude/mcp/__init__.py`: tests/unit/test_cli_install.py:394
- `plugins/superclaude/mcp/configs/__init__.py`: tests/unit/test_cli_install.py:394
- `plugins/superclaude/modes/__init__.py`: tests/unit/test_cli_install.py:402
- `plugins/superclaude/scripts/__init__.py`: tests/unit/test_cli_install.py:407
- `plugins/superclaude/scripts/clean_command_names.py`: tests/unit/test_cli_install.py:407
- `plugins/superclaude/skills/__init__.py`: tests/unit/test_cli_install.py:412
- `plugins/superclaude/skills/confidence-check/__init__.py`: tests/unit/test_cli_install.py:412
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py`: tests/skills/test_implement_commit_rules.py:73
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`: tests/vcs/test_evidence_policy.py:16
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`: plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py:121
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py`: plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py:132
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py`: plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py:133
- `plugins/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`: tests/unit/test_cli_install.py:416
- `plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`: tests/skills/test_implement_unattended.py:1008
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`: tests/skills/test_spec_panel_stoprule_unattended.py:176
- `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`: tests/skills/test_workflow_remediation.py:3153
- `scripts/apply_org_rulesets.py`: tests/identity/test_github_files_and_floors.py:38
- `scripts/build_superclaude_plugin.py`: Makefile:86
- `scripts/ci_selection.py`: .github/workflows/test.yml:48
- `scripts/complexity_facts.py`: tests/complexity_facts/test_complexity_facts.py:16
- `scripts/gen_retired_install_data.py`: scripts/release_prep.py:88
- `scripts/reflect_cluster_pairs.py`: tests/review/test_reflect_cluster_pairs.py:14
- `scripts/reflect_consumer_inventory.py`: tests/review/test_reflect_consumer_inventory.py:12
- `scripts/reflect_shadow_exit.py`: tests/cli/reflect/test_shadow_exit_script.py:19
- `scripts/reflect_stage0a_replay.py`: tests/review/test_reflect_stage0a_replay.py:13
- `scripts/reflect_verdict_replay.py`: tests/cli/reflect/test_verdict_replay_script.py:13
- `scripts/release_prep.py`: tests/release_prep/conftest.py:20
- `scripts/release_prep_write.py`: tests/release_prep/conftest.py:32
- `scripts/staging_parity.py`: tests/identity/conftest.py:238
- `scripts/verify_deps.py`: Makefile:410

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 1 | REVIEW: 5 | KEEP: 44 | .gitignore: 0
