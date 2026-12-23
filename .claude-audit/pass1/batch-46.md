# Batch 46 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `tests/swarm/test_bare_review_golden_regen.py` — Regenerates saved expected output using `t2_normalize.py`, which no longer exists; skipped by default, cannot regenerate.

## Keep (verified legitimate)
- `tests/skills/test_review_loop_extension.py` — pyproject.toml:103 (pytest discovery); tests/ci_support/timings.json:3128
- `tests/skills/test_review_old_rule_scan.py` — pyproject.toml:103; tests/ci_support/timings.json:3132
- `tests/skills/test_review_prompt_overrides.py` — pyproject.toml:103; tests/ci_support/timings.json:3136
- `tests/skills/test_review_severity_mapping.py` — pyproject.toml:103; tests/ci_support/timings.json:3140
- `tests/skills/test_review_severity_rule.py` — pyproject.toml:103; imported at tests/skills/test_spec_panel_review_loop.py:15
- `tests/skills/test_run_use_procedure.py` — pyproject.toml:103; docs/developer-guide/orca-run-use-test.md:5
- `tests/skills/test_sc_recommend_routing_contract.py` — pyproject.toml:103; tests/ci_support/timings.json:3152
- `tests/skills/test_spec_panel_diffgate_fold.py` — pyproject.toml:103; tests/ci_support/timings.json:3156
- `tests/skills/test_spec_panel_review_loop.py` — pyproject.toml:103; tests/ci_support/timings.json:3160
- `tests/skills/test_spec_panel_stoprule.py` — pyproject.toml:103; docs/designs/spec-panel-stoprule.md:52
- `tests/skills/test_spec_panel_stoprule_unattended.py` — pyproject.toml:103; tests/ci_support/timings.json:3168
- `tests/skills/test_stoprule_script.py` — pyproject.toml:103; imported at tests/skills/test_spec_panel_stoprule_unattended.py:18
- `tests/skills/test_task_workspace_lifecycle.py` — pyproject.toml:103; tests/ci_support/timings.json:3176
- `tests/skills/test_task_workspace_smoke.py` — pyproject.toml:103; tests/ci_support/timings.json:3180
- `tests/skills/test_tier2_tavily_consistency.py` — pyproject.toml:103; tests/ci_support/timings.json:3184
- `tests/skills/test_turn_end_marker.py` — pyproject.toml:103; tests/skills/test_issue_allowed_files.py:20
- `tests/skills/test_worker_contract.py` — pyproject.toml:103; tests/ci_support/timings.json:3192
- `tests/skills/test_worker_contract_decide.py` — pyproject.toml:103 (pytest discovery); no other live mention in the index.
- `tests/skills/test_workflow_archive.py` — pyproject.toml:103; tests/commands/test_workflow_command.py:5
- `tests/skills/test_workflow_criteria_citation.py` — pyproject.toml:103; tests/skills/test_workflow_launch_context.py:9
- `tests/skills/test_workflow_launch_context.py` — pyproject.toml:103; tests/ci_support/timings.json:3204
- `tests/skills/test_workflow_remediation.py` — pyproject.toml:103; tests/ci_support/timings.json:3208
- `tests/swarm/__init__.py` — Empty package marker; relative import needs it at tests/swarm/test_battle_resume_20261120.py:16
- `tests/swarm/conftest.py` — Loaded automatically by pytest (pyproject.toml:103); .github/workflows/test.yml:172
- `tests/swarm/fixtures/bare_review_v1/golden/_review_target.py` — tests/swarm/test_bare_review_parity.py:72
- `tests/swarm/test_amalgamation_modes.py` — pyproject.toml:103; tests/ci_support/timings.json:3212
- `tests/swarm/test_attach_cmd.py` — pyproject.toml:103; tests/ci_support/timings.json:3216
- `tests/swarm/test_auto_inject_guard.py` — pyproject.toml:103; tests/ci_support/timings.json:3220
- `tests/swarm/test_bare_review_parity.py` — pyproject.toml:103; tests/swarm/test_recipe_bare_review.py:19
- `tests/swarm/test_battle_resume_20261120.py` — pyproject.toml:103; tests/ci_support/timings.json:3232
- `tests/swarm/test_bundled_lenses.py` — pyproject.toml:103; tests/ci_support/timings.json:3236
- `tests/swarm/test_caller_metadata.py` — pyproject.toml:103; docs/swarm/oq-resolutions.md:343
- `tests/swarm/test_cli_registration.py` — pyproject.toml:103; tests/ci_support/timings.json:3244
- `tests/swarm/test_coder_tier_env_2026_10.py` — pyproject.toml:103; tests/ci_support/timings.json:3248
- `tests/swarm/test_commands_run.py` — pyproject.toml:103; tests/swarm/test_crash_recovery_e2e.py:86
- `tests/swarm/test_concurrency_python_only.py` — pyproject.toml:103; tests/ci_support/ledger.yaml:772
- `tests/swarm/test_config.py` — pyproject.toml:103; tests/swarm/test_models_frozen.py:20
- `tests/swarm/test_contract_emission.py` — pyproject.toml:103; tests/swarm/test_non_claude_caller.py:40
- `tests/swarm/test_contract_surface.py` — pyproject.toml:103; docs/swarm/transport-limits.md:109
- `tests/swarm/test_crash_recovery_e2e.py` — pyproject.toml:103; tests/ci_support/timings.json:3272
- `tests/swarm/test_custom_prompt_dir.py` — pyproject.toml:103; tests/swarm/test_auto_inject_guard.py:23
- `tests/swarm/test_custom_prompt_dir_injection_guard.py` — pyproject.toml:103; tests/ci_support/ledger.yaml:880
- `tests/swarm/test_dispatch.py` — pyproject.toml:103; tests/ci_support/timings.json:3284
- `tests/swarm/test_done_sentinel.py` — pyproject.toml:103; tests/ci_support/timings.json:3288
- `tests/swarm/test_dual_log_emission.py` — pyproject.toml:103; tests/swarm/test_three_layer_artifacts.py:94
- `tests/swarm/test_e2e_real_proxy.py` — pyproject.toml:103; run by scripts/run_swarm_real_e2e.sh:73
- `tests/swarm/test_e2e_user_guide.py` — pyproject.toml:103; docs/swarm/observability-procedure.md:28
- `tests/swarm/test_escape_hatch_guard_parity.py` — pyproject.toml:103; tests/ci_support/ledger.yaml:934
- `tests/swarm/test_force_relens.py` — pyproject.toml:103; tests/swarm/test_manifest_durable.py:24

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
- Limits: judged from file headers, the evidence index and targeted searches; most index line citations were not reopened, and no tests were run.
