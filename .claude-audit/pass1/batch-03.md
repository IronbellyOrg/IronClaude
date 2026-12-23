# Batch 03 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` - src/superclaude/skills/sc-release-testing-protocol/SKILL.md:39
- `src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh` - src/superclaude/skills/sc-release-testing-protocol/SKILL.md:41
- `src/superclaude/skills/sc-validate-tests-protocol/classification-algorithm.yaml` - src/superclaude/commands/validate-tests.md:72
- `tests/ci_support/lanes.yaml` - tests/ci_support/lanes.py:22
- `tests/ci_support/ledger.yaml` - scripts/ci_selection.py:154
- `tests/cli/eval/fixtures/coverage_gate/suite.yaml` - tests/cli/eval/test_coverage_gate_integration.py:49
- `tests/cli/eval/fixtures/invalid_eval_entry_suite.yaml` - tests/cli/eval/test_describe.py:392
- `tests/cli/eval/fixtures/missing_name_suite.yaml` - tests/cli/eval/test_describe.py:189
- `tests/cli/eval/fixtures/no_parameterize_suite.yaml` - tests/cli/eval/test_describe.py:72
- `tests/cli/eval/fixtures/unknown_top_level_suite.yaml` - tests/cli/eval/test_schema_load.py:92
- `tests/cli/eval/fixtures/valid_suite.yaml` - tests/cli/eval/test_describe.py:66
- `tests/cli/reflect/fixtures/autofixable_drift.yaml` - tests/cli/reflect/test_fix_loop.py:43
- `tests/cli/reflect/fixtures/autofixable_drift_both.yaml` - tests/cli/reflect/test_fix_loop.py:202
- `tests/cli/reflect/fixtures/autofixable_drift_no_path.yaml` - tests/cli/reflect/test_fix_loop.py:97
- `tests/cli/reflect/fixtures/autofixable_drift_plan.yaml` - tests/cli/reflect/test_fix_loop.py:178
- `tests/cli/reflect/fixtures/autofixable_drift_task_only.yaml` - tests/cli/reflect/test_fix_loop.py:220
- `tests/cli/reflect/fixtures/blocked_unknown_major.yaml` - tests/cli/reflect/test_verdict_mapping.py:160
- `tests/cli/reflect/fixtures/blocked_with_drift.yaml` - tests/cli/reflect/test_fix_loop.py:139
- `tests/cli/reflect/fixtures/degraded_graph_absent.yaml` - tests/cli/reflect/test_verdict_mapping.py:642
- `tests/cli/reflect/fixtures/degraded_reviewer_shortfall.yaml` - tests/cli/reflect/test_verdict_mapping.py:583
- `tests/cli/reflect/fixtures/degraded_single_vendor.yaml` - tests/cli/reflect/test_verdict_mapping.py:108
- `tests/cli/reflect/fixtures/degraded_tier1.yaml` - tests/cli/reflect/test_runner_e2e.py:71
- `tests/cli/reflect/fixtures/degraded_with_drift.yaml` - tests/cli/reflect/test_fix_loop.py:125
- `tests/cli/reflect/fixtures/halted_regression.yaml` - tests/cli/reflect/test_runner_e2e.py:58
- `tests/cli/reflect/fixtures/human_required_needs_decision.yaml` - tests/cli/reflect/test_fix_loop.py:111
- `tests/cli/reflect/fixtures/panel_lint_legacy/adversarial/merged-verdict.yaml` - tests/cli/reflect/test_panel_contract_lint.py:39 (copies whole fixture folder)
- `tests/cli/reflect/fixtures/panel_lint_legacy/return-contract.yaml` - tests/cli/reflect/test_panel_contract_lint.py:21
- `tests/cli/reflect/fixtures/panel_lint_legacy/reviewer-cards/reviewer-1-card.yaml` - tests/cli/reflect/test_panel_contract_lint.py:347
- `tests/cli/reflect/fixtures/panel_lint_legacy/reviewer-cards/reviewer-2-card.yaml` - tests/cli/reflect/test_panel_engine.py:261
- `tests/cli/reflect/fixtures/panel_lint_legacy/reviewer-cards/reviewer-3-card.yaml` - tests/cli/reflect/test_panel_engine.py:248
- `tests/cli/reflect/fixtures/pass.yaml` - tests/cli/reflect/conftest.py:104
- `tests/cli/reflect/fixtures/pass_no_t2_fallback.yaml` - tests/cli/reflect/test_verdict_mapping.py:37
- `tests/cli/reflect/fixtures/pass_with_t2_fallback.yaml` - tests/cli/reflect/test_verdict_mapping.py:57
- `tests/cli/reflect/fixtures/postfix_pass.yaml` - tests/cli/reflect/test_fix_loop.py:45
- `tests/cli/reflect/fixtures/reachability_1_7_0_gate_ran.yaml` - tests/cli/reflect/test_verdict_mapping.py:310
- `tests/cli/reflect/fixtures/reachability_proxy_oracle_unproven.yaml` - tests/cli/reflect/test_verdict_mapping.py:363
- `tests/cli/reflect/fixtures/reachability_semantic_fallback_advisory.yaml` - tests/cli/reflect/test_verdict_mapping.py:349
- `tests/cli/reflect/fixtures/reachability_skip_no_reachability.yaml` - tests/cli/reflect/test_verdict_mapping.py:321
- `tests/cli/reflect/fixtures/reachability_skip_spec_absent.yaml` - tests/cli/reflect/test_verdict_mapping.py:335
- `tests/cli/reflect/fixtures/reachability_unwired_surface_regression.yaml` - tests/cli/reflect/test_verdict_mapping.py:382
- `tests/cli/reflect/fixtures/tolerant_unknown_field.yaml` - tests/cli/reflect/test_verdict_mapping.py:172
- `tests/cli/reflect/fixtures/vacuous_no_verify.yaml` - tests/cli/reflect/test_verdict_mapping.py:599
- `tests/hooks/fixtures/launch-level-pre-push-v4.sh` - tests/hooks/test_launch_level_pre_push.py:1329
- `tests/hooks/fixtures/launch-level-pre-push-v5.sh` - tests/hooks/test_launch_level_pre_push.py:1332
- `tests/hooks/fixtures/launch_level/ob_h1/log-only-probe.sh` - tests/hooks/test_launch_level_observations.py:27
- `tests/review/fixtures/reflect_cards/synthetic-stoprule.yaml` - tests/review/test_review_card_convert.py:43
- `tests/review/fixtures/reflect_cards/yaml-blocking-minor.yaml` - tests/review/test_review_card_convert.py:208
- `tests/review/fixtures/reflect_cards/yaml-deviation-class.yaml` - tests/review/test_review_card_convert.py:228
- `tests/review/fixtures/reflect_cards/yaml-priority.yaml` - tests/review/test_review_card_convert.py:153
- `tests/skills/fixtures/review_severity_cap_edits.yaml` - tests/skills/test_review_severity_rule.py:263

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
