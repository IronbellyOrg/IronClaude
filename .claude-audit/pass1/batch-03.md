# Batch 03 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

Method note: every file was checked for references by grep over `src/`, `tests/`, `scripts/`, `docs/`, `plugins/`, `.github/`. The first lines were read for 5 files only (`run-test.sh`, `classification-algorithm.yaml`, `degraded_graph_absent.yaml`, `degraded_reviewer_shortfall.yaml`, `vacuous_no_verify.yaml`). The other 45 were confirmed non-empty by line count (11 to 2035 lines each), not read. No wiring check applied: the batch has no Python files.

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` — posts test evidence and builds the release record (referenced by: src/superclaude/skills/sc-release-protocol/SKILL.md:44; docs/developer-guide/release-procedure.md:119)
- `src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh` — plans or runs the scripted steps of one release test row (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:41; tests/skills/test_release_testing_run_test.py:1)
- `src/superclaude/skills/sc-validate-tests-protocol/classification-algorithm.yaml` — tier classification reference, version 1.0.0 (referenced by: src/superclaude/commands/validate-tests.md:72; tests/unit/test_cli_install.py:287). Its own SKILL.md does not name it.
- `tests/ci_support/lanes.yaml` — CI lane table and shard count (referenced by: tests/ci_support/lanes.py:22; .github/workflows/test.yml:18)
- `tests/ci_support/ledger.yaml` — CI test ledger (referenced by: scripts/ci_selection.py:155)
- `tests/cli/eval/fixtures/coverage_gate/suite.yaml` — eval suite fixture for the coverage gate (referenced by: tests/cli/eval/test_coverage_gate_integration.py:49)
- `tests/cli/eval/fixtures/invalid_eval_entry_suite.yaml` — bad eval entry fixture (referenced by: tests/cli/eval/test_describe.py:392)
- `tests/cli/eval/fixtures/missing_name_suite.yaml` — suite with no name (referenced by: tests/cli/eval/test_describe.py:189)
- `tests/cli/eval/fixtures/no_parameterize_suite.yaml` — suite with no parameters (referenced by: tests/cli/eval/test_describe.py:72)
- `tests/cli/eval/fixtures/unknown_top_level_suite.yaml` — suite with an unknown field (referenced by: tests/cli/eval/test_schema_id_rejection.py:158)
- `tests/cli/eval/fixtures/valid_suite.yaml` — valid reference suite (referenced by: tests/cli/eval/test_describe.py:66)
- `tests/cli/reflect/fixtures/autofixable_drift.yaml` — reflect contract fixture (referenced by: tests/cli/reflect/test_fix_loop.py:43)
- `tests/cli/reflect/fixtures/autofixable_drift_both.yaml` — reflect contract fixture (referenced by: tests/cli/reflect/test_fix_loop.py:202)
- `tests/cli/reflect/fixtures/autofixable_drift_no_path.yaml` — reflect contract fixture (referenced by: tests/cli/reflect/test_fix_loop.py:97)
- `tests/cli/reflect/fixtures/autofixable_drift_plan.yaml` — reflect contract fixture (referenced by: tests/cli/reflect/test_fix_loop.py:178)
- `tests/cli/reflect/fixtures/autofixable_drift_task_only.yaml` — reflect contract fixture (referenced by: tests/cli/reflect/test_fix_loop.py:220)
- `tests/cli/reflect/fixtures/blocked_unknown_major.yaml` — unknown major version contract (referenced by: tests/cli/reflect/test_verdict_mapping.py:160)
- `tests/cli/reflect/fixtures/blocked_with_drift.yaml` — blocked contract with drift (referenced by: tests/cli/reflect/test_fix_loop.py:139)
- `tests/cli/reflect/fixtures/degraded_graph_absent.yaml` — pass contract plus code-graph-missing tokens (referenced by: tests/cli/reflect/test_verdict_mapping.py:642)
- `tests/cli/reflect/fixtures/degraded_reviewer_shortfall.yaml` — contract with a reviewer shortfall (referenced by: tests/cli/reflect/test_verdict_mapping.py:583)
- `tests/cli/reflect/fixtures/degraded_single_vendor.yaml` — single-vendor contract (referenced by: tests/cli/reflect/test_verdict_mapping.py:108)
- `tests/cli/reflect/fixtures/degraded_tier1.yaml` — tier 1 degraded contract (referenced by: tests/cli/reflect/test_runner_e2e.py:71)
- `tests/cli/reflect/fixtures/degraded_with_drift.yaml` — degraded contract with drift (referenced by: tests/cli/reflect/test_fix_loop.py:125)
- `tests/cli/reflect/fixtures/halted_regression.yaml` — regression contract (referenced by: tests/cli/reflect/test_runner_e2e.py:58)
- `tests/cli/reflect/fixtures/human_required_needs_decision.yaml` — contract needing a human decision (referenced by: tests/cli/reflect/test_fix_loop.py:111)
- `tests/cli/reflect/fixtures/panel_lint_legacy/adversarial/merged-verdict.yaml` — recorded merged verdict of a legacy run (referenced by: tests/cli/reflect/test_panel_contract_lint.py:54, copied from the folder at line 16)
- `tests/cli/reflect/fixtures/panel_lint_legacy/return-contract.yaml` — recorded contract of a legacy run (referenced by: tests/cli/reflect/test_panel_contract_lint.py:21)
- `tests/cli/reflect/fixtures/panel_lint_legacy/reviewer-cards/reviewer-1-card.yaml` — recorded reviewer card (referenced by: tests/cli/reflect/test_panel_contract_lint.py:60, name built from a number; folder at line 16)
- `tests/cli/reflect/fixtures/panel_lint_legacy/reviewer-cards/reviewer-2-card.yaml` — recorded reviewer card (referenced by: tests/cli/reflect/test_panel_contract_lint.py:60, name built from a number)
- `tests/cli/reflect/fixtures/panel_lint_legacy/reviewer-cards/reviewer-3-card.yaml` — recorded reviewer card (referenced by: tests/cli/reflect/test_panel_contract_lint.py:60, name built from a number)
- `tests/cli/reflect/fixtures/pass.yaml` — passing contract, the default stub (referenced by: tests/cli/reflect/conftest.py:104)
- `tests/cli/reflect/fixtures/pass_no_t2_fallback.yaml` — pass contract without fallback data (referenced by: tests/cli/reflect/test_verdict_mapping.py:37)
- `tests/cli/reflect/fixtures/pass_with_t2_fallback.yaml` — pass contract with fallback data (referenced by: tests/cli/reflect/test_verdict_mapping.py:57)
- `tests/cli/reflect/fixtures/postfix_pass.yaml` — pass contract after a fix round (referenced by: tests/cli/reflect/conftest.py:150)
- `tests/cli/reflect/fixtures/reachability_1_7_0_gate_ran.yaml` — contract with the 1.7.0 reachability fields (referenced by: tests/cli/reflect/test_verdict_mapping.py:310)
- `tests/cli/reflect/fixtures/reachability_proxy_oracle_unproven.yaml` — unproven reachability contract (referenced by: tests/cli/reflect/test_verdict_mapping.py:363)
- `tests/cli/reflect/fixtures/reachability_semantic_fallback_advisory.yaml` — advisory fallback contract (referenced by: tests/cli/reflect/test_verdict_mapping.py:349)
- `tests/cli/reflect/fixtures/reachability_skip_no_reachability.yaml` — reachability skipped by flag (referenced by: tests/cli/reflect/test_verdict_mapping.py:321)
- `tests/cli/reflect/fixtures/reachability_skip_spec_absent.yaml` — reachability skipped, no spec (referenced by: tests/cli/reflect/test_verdict_mapping.py:335)
- `tests/cli/reflect/fixtures/reachability_unwired_surface_regression.yaml` — unreachable surface contract (referenced by: tests/cli/reflect/test_verdict_mapping.py:382)
- `tests/cli/reflect/fixtures/tolerant_unknown_field.yaml` — contract with an unknown field (referenced by: tests/cli/reflect/test_verdict_mapping.py:172)
- `tests/cli/reflect/fixtures/vacuous_no_verify.yaml` — contract where verification never ran (referenced by: tests/cli/reflect/test_verdict_mapping.py:599)
- `tests/hooks/fixtures/launch-level-pre-push-v4.sh` — vendored version 4 of the pre-push hook, pinned by hash (referenced by: tests/hooks/test_launch_level_pre_push.py:1356)
- `tests/hooks/fixtures/launch-level-pre-push-v5.sh` — vendored version 5 of the pre-push hook, pinned by hash (referenced by: tests/hooks/test_launch_level_pre_push.py:1359)
- `tests/hooks/fixtures/launch_level/ob_h1/log-only-probe.sh` — logging probe for hook observations (referenced by: tests/hooks/test_launch_level_observations.py:27)
- `tests/review/fixtures/reflect_cards/synthetic-stoprule.yaml` — review card fixture (referenced by: tests/review/test_review_card_convert.py:43)
- `tests/review/fixtures/reflect_cards/yaml-blocking-minor.yaml` — review card fixture (referenced by: tests/review/test_review_card_convert.py:208)
- `tests/review/fixtures/reflect_cards/yaml-deviation-class.yaml` — review card fixture (referenced by: tests/review/test_review_card_convert.py:210)
- `tests/review/fixtures/reflect_cards/yaml-priority.yaml` — review card fixture (referenced by: tests/review/test_review_card_convert.py:153)
- `tests/skills/fixtures/review_severity_cap_edits.yaml` — table of 51 severity-rule edits a test asserts (referenced by: tests/skills/test_review_severity_rule.py:263)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
