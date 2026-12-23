# Batch 33 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/cli/test_how_we_work_install.py`: pyproject.toml:103 (pytest discovery); tests/ci_support/timings.json:952
- `tests/cli/test_ic_launcher.py`: pyproject.toml:103; tests/ci_support/timings.json:956
- `tests/cli/test_init_lite.py`: pyproject.toml:103; tests/ci_support/timings.json:960
- `tests/cli/test_install_codegraph.py`: pyproject.toml:103; tests/ci_support/timings.json:964
- `tests/cli/test_install_failures.py`: pyproject.toml:103; tests/ci_support/timings.json:968
- `tests/cli/test_install_hooks.py`: pyproject.toml:103; tests/ci_support/timings.json:972
- `tests/cli/test_install_keep.py`: pyproject.toml:103; tests/ci_support/timings.json:976
- `tests/cli/test_install_mcp_cli.py`: pyproject.toml:103; tests/ci_support/timings.json:980
- `tests/cli/test_install_mcp_registry.py`: pyproject.toml:103; tests/ci_support/timings.json:984
- `tests/cli/test_install_mcp_tavily.py`: pyproject.toml:103; tests/ci_support/timings.json:988
- `tests/cli/test_install_retired_files.py`: pyproject.toml:103; tests/ci_support/timings.json:992
- `tests/cli/test_install_retired_mcp.py`: pyproject.toml:103; tests/ci_support/timings.json:996
- `tests/cli/test_install_user_setup.py`: pyproject.toml:103; tests/ci_support/timings.json:1000
- `tests/cli/test_issue_body_templates.py`: pyproject.toml:103; tests/ci_support/timings.json:1004
- `tests/cli/test_issue_pipeline_registered.py`: pyproject.toml:103; tests/ci_support/timings.json:1008
- `tests/cli/test_mcp_project_config.py`: pyproject.toml:103; tests/ci_support/timings.json:1012
- `tests/cli/test_pragmatic_helper.py`: pyproject.toml:103; tests/ci_support/timings.json:1016
- `tests/cli/test_ruff_launcher.py`: pyproject.toml:103; tests/ci_support/timings.json:1020
- `tests/cli/test_update_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1024
- `tests/cli/test_update_script.py`: pyproject.toml:103; tests/ci_support/timings.json:1028
- `tests/cli/test_verify_sync_hooks.py`: tests/ci_support/lanes.yaml:16 (serial-only run); pyproject.toml:103
- `tests/commands/test_auggie_review_remediation_chain.py`: pyproject.toml:103; tests/ci_support/timings.json:1032
- `tests/commands/test_auggie_review_revagent.py`: pyproject.toml:103; tests/ci_support/timings.json:1036
- `tests/commands/test_closeout_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1040
- `tests/commands/test_coordinator_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1044
- `tests/commands/test_frontmatter_delimiters.py`: pyproject.toml:103; tests/ci_support/timings.json:1048
- `tests/commands/test_git_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1052
- `tests/commands/test_graph_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1056
- `tests/commands/test_handoff_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1060
- `tests/commands/test_help_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1064
- `tests/commands/test_help_text_fixes.py`: pyproject.toml:103; tests/ci_support/timings.json:1068
- `tests/commands/test_impact_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1072
- `tests/commands/test_issue_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1076
- `tests/commands/test_iteration_clickup_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1080
- `tests/commands/test_iteration_plan_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1084
- `tests/commands/test_plain_language_rule.py`: pyproject.toml:103; tests/ci_support/timings.json:1088
- `tests/commands/test_post_release_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1092
- `tests/commands/test_pragmatic_plain_english.py`: pyproject.toml:103; tests/ci_support/timings.json:1096
- `tests/commands/test_release_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1100
- `tests/commands/test_release_prep_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1104
- `tests/commands/test_release_testing_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1108
- `tests/commands/test_research_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1112
- `tests/commands/test_routing_plugin_parity.py`: pyproject.toml:103; tests/ci_support/timings.json:1116
- `tests/commands/test_sweep_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1120
- `tests/commands/test_workflow_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1124
- `tests/commands/test_worktrees_command.py`: pyproject.toml:103; tests/ci_support/timings.json:1128
- `tests/complexity_facts/__init__.py`: pyproject.toml:103; package marker for the two tests beside it
- `tests/complexity_facts/test_complexity_facts.py`: pyproject.toml:103; docs/reference/complexity-framework.md:197
- `tests/complexity_facts/test_rescore_scripts.py`: pyproject.toml:103; line 22 needs `.dev/issues/923/rescore/`, so keep that folder
- `tests/conftest.py`: tests/ci_support/lanes.yaml:5; pytest loads it automatically

## Add to .gitignore
- none

## Remaining / Not Audited
- none (read depth: first 10-30 lines per file; `test_rescore_scripts.py` read in full)

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
