# Batch 45 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `tests/skills/test_issue_research_runner.py` — pytest runs it (pyproject.toml:103), but it only tests one-off research scripts in `.dev/issues/1104/research`.

## Keep (verified legitimate)
- `tests/skills/test_issue_handoff_agreement.py` — pyproject.toml:103
- `tests/skills/test_issue_judge_agents.py` — pyproject.toml:103
- `tests/skills/test_issue_l2_install.py` — pyproject.toml:103
- `tests/skills/test_issue_orca_worktree.py` — pyproject.toml:103; tests/skills/test_issue_l2_install.py:589
- `tests/skills/test_issue_post_guards.py` — pyproject.toml:103
- `tests/skills/test_issue_precedent.py` — pyproject.toml:103
- `tests/skills/test_issue_prepare.py` — pyproject.toml:103
- `tests/skills/test_issue_protocol.py` — pyproject.toml:103; tests/skills/test_issue_create_kinds.py:21
- `tests/skills/test_issue_repo_resolution.py` — pyproject.toml:103
- `tests/skills/test_issue_t1_fallback.py` — pyproject.toml:103
- `tests/skills/test_issue_template_consistency.py` — pyproject.toml:103
- `tests/skills/test_issue_worker_agents.py` — pyproject.toml:103; tests/skills/test_issue_judge_agents.py:20
- `tests/skills/test_iteration_clickup_protocol.py` — pyproject.toml:103
- `tests/skills/test_iteration_plan_protocol.py` — pyproject.toml:103
- `tests/skills/test_iteration_plan_return_contract.py` — pyproject.toml:103
- `tests/skills/test_launch_prompt_handoff.py` — pyproject.toml:103
- `tests/skills/test_mcp_proxy_names.py` — pyproject.toml:103
- `tests/skills/test_model_alias_policy.py` — pyproject.toml:103; tests/skills/test_issue_allowed_files_agent.py:12
- `tests/skills/test_plan_gate.py` — pyproject.toml:103
- `tests/skills/test_plan_gate_head.py` — pyproject.toml:103
- `tests/skills/test_plan_gate_record_schema.py` — pyproject.toml:103
- `tests/skills/test_post_release_anchor.py` — pyproject.toml:103
- `tests/skills/test_post_release_base_branch.py` — pyproject.toml:103
- `tests/skills/test_post_release_contract.py` — pyproject.toml:103
- `tests/skills/test_post_release_manifest.py` — pyproject.toml:103
- `tests/skills/test_post_release_resolve.py` — pyproject.toml:103
- `tests/skills/test_primitive_dual_surface_lookup.py` — pyproject.toml:103; CLAUDE.md:98
- `tests/skills/test_raw_output_spool_wording.py` — pyproject.toml:103
- `tests/skills/test_reflect_coverage_parsing.py` — pyproject.toml:103
- `tests/skills/test_reflect_input_snapshot.py` — pyproject.toml:103
- `tests/skills/test_release_prep_ends_at_open_pr.py` — pyproject.toml:103
- `tests/skills/test_release_prep_protocol.py` — pyproject.toml:103
- `tests/skills/test_release_prep_recovery.py` — pyproject.toml:103
- `tests/skills/test_release_prep_runs_post_release.py` — pyproject.toml:103
- `tests/skills/test_release_protocol.py` — pyproject.toml:103
- `tests/skills/test_release_testing_baselines.py` — pyproject.toml:103; tests/skills/test_release_testing_build_template.py:1616
- `tests/skills/test_release_testing_build_template.py` — pyproject.toml:103
- `tests/skills/test_release_testing_coverage.py` — pyproject.toml:103
- `tests/skills/test_release_testing_e2e_install.py` — pyproject.toml:103
- `tests/skills/test_release_testing_file_tests.py` — pyproject.toml:103
- `tests/skills/test_release_testing_live_session.py` — pyproject.toml:103
- `tests/skills/test_release_testing_promote.py` — pyproject.toml:103; tests/skills/test_release_testing_build_template.py:1636
- `tests/skills/test_release_testing_protocol.py` — pyproject.toml:103
- `tests/skills/test_release_testing_record.py` — pyproject.toml:103; tests/skills/test_release_testing_run_test.py:25
- `tests/skills/test_release_testing_run_test.py` — pyproject.toml:103
- `tests/skills/test_release_testing_step_files.py` — pyproject.toml:103
- `tests/skills/test_release_testing_templates.py` — pyproject.toml:103
- `tests/skills/test_repo_inventory_nongit.py` — pyproject.toml:103
- `tests/skills/test_review_brief_placement.py` — pyproject.toml:103

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
