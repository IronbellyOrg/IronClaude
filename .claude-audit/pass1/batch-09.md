# Batch 09 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/templates/documents/release-spec-template.md` — only the install test (tests/unit/test_cli_install.py:303) names this path; spec-panel commands read the `examples/` copy instead.

## Keep (verified legitimate)
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json` — src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:26
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md` — src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:25
- `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md` — src/superclaude/commands/validate-tests.md:135
- `tests/audit/fixtures/execution_context/evidence_bound_bare_path.md` — tests/audit/test_evidence_bound_tb_add_8.py:27
- `tests/audit/fixtures/execution_context/evidence_bound_file_line.md` — tests/audit/test_evidence_bound_tb_add_8.py:28
- `tests/audit/fixtures/execution_context/evidence_bound_justified_absence.md` — tests/audit/test_evidence_bound_tb_add_8.py:29
- `tests/audit/fixtures/execution_context/fully_populated.md` — tests/audit/test_execution_context_full.py:16
- `tests/audit/fixtures/execution_context/hidden_input_leak.md` — tests/audit/test_execution_context_no_file_paths.py:25
- `tests/audit/fixtures/execution_context/minimal_buildrequest.md` — tests/audit/test_execution_context_minimal_buildrequest.py:18
- `tests/audit/fixtures/fix-cycles-rule.txt` — tests/audit/test_dnsp_all_agents_fail_bypass.py:71
- `tests/audit/fixtures/hidden_input_guard/header_empty_done.md` — tests/audit/test_hidden_input_guard.py:52
- `tests/audit/fixtures/hidden_input_guard/header_populated_done.md` — tests/audit/test_hidden_input_guard.py:53
- `tests/audit/fixtures/hidden_input_guard/populated_done_inventory.md` — tests/audit/test_hidden_input_guard.py:54
- `tests/audit/fixtures/nfr_conv_6/full_fields.md` — tests/audit/test_nfr_conv_6_self_contained.py:30
- `tests/audit/fixtures/nfr_conv_6/stripped.md` — tests/audit/test_nfr_conv_6_self_contained.py:31
- `tests/audit/fixtures/nfr_conv_9/inherited_verdict_no_semantic.md` — tests/audit/test_nfr_conv_9_zero_trust.py:67
- `tests/audit/fixtures/nfr_conv_9/inherited_verdict_with_semantic.md` — tests/audit/test_nfr_conv_9_zero_trust.py:68
- `tests/audit/fixtures/nfr_conv_9/one_important_finding.md` — tests/audit/test_nfr_conv_9_zero_trust.py:65
- `tests/audit/fixtures/nfr_conv_9/one_low_finding.md` — tests/audit/test_nfr_conv_9_zero_trust.py:64
- `tests/audit/fixtures/nfr_conv_9/zero_findings_baseline.md` — tests/audit/test_nfr_conv_9_zero_trust.py:66
- `tests/ci_support/timings.json` — scripts/ci_selection.py:331
- `tests/ci_support/trials/S-01.txt` — tests/docs/test_test_suite_and_ci_page.py:29
- `tests/ci_support/trials/S-02.txt` — tests/ci_support/test_trial_manifests.py:18 (glob `S-??.txt`)
- `tests/ci_support/trials/S-03.txt` — .github/workflows/ci-trial.yml:28
- `tests/ci_support/trials/S-04.txt` — tests/ci_support/test_trial_manifests.py:18 (glob)
- `tests/ci_support/trials/S-05.txt` — tests/ci_support/test_trial_manifests.py:18 (glob); required by scripts/ci_selection.py:1322
- `tests/ci_support/trials/S-06.txt` — tests/ci_support/test_trial_manifests.py:18 (glob); required by scripts/ci_selection.py:1322
- `tests/ci_support/trials/S-07.txt` — tests/ci_support/test_trial_manifests.py:18 (glob); required by scripts/ci_selection.py:1322
- `tests/ci_support/trials/S-08.txt` — tests/ci_support/test_trial_manifests.py:18 (glob); required by scripts/ci_selection.py:1322
- `tests/ci_support/trials/S-09.txt` — tests/ci_support/test_trial_manifests.py:18 (glob); required by scripts/ci_selection.py:1322
- `tests/ci_support/trials/S-10.txt` — tests/docs/test_test_suite_and_ci_page.py:30
- `tests/cli/eval/fixtures/coverage_gate/settings_complete.json` — tests/cli/eval/test_coverage_gate_integration.py:50
- `tests/cli/eval/fixtures/coverage_gate/settings_missing.json` — tests/cli/eval/test_coverage_gate_integration.py:51
- `tests/cli/eval/fixtures/summary_schema/invalid_bad_status.json` — tests/cli/eval/test_summary_schema.py:167
- `tests/cli/eval/fixtures/summary_schema/invalid_missing_counts_subfield.json` — tests/cli/eval/test_summary_schema.py:178
- `tests/cli/eval/fixtures/summary_schema/invalid_missing_required.json` — tests/cli/eval/test_summary_schema.py:158
- `tests/cli/eval/fixtures/summary_schema/valid_full.json` — tests/cli/eval/test_summary_schema.py:149
- `tests/cli/eval/fixtures/summary_schema/valid_minimal.json` — tests/cli/eval/test_summary_schema.py:142
- `tests/cli/reflect/fixtures/reviewer-personas/reviewer-persona-no-tools.md` — tests/cli/reflect/test_reviewer_readonly_tools.py:27
- `tests/cli/reflect/fixtures/stable_contract_1_9_0_block.yaml.txt` — tests/cli/reflect/test_shadow_skill_contract.py:44
- `tests/complexity_facts/rescore_expected/compare-all12.stdout.txt` — tests/complexity_facts/test_rescore_scripts.py:173
- `tests/complexity_facts/rescore_expected/compare.stdout.txt` — tests/complexity_facts/test_rescore_scripts.py:172
- `tests/hooks/fixtures/launch_level/ob_h1/README.md` — tests/hooks/test_launch_level_observations.py:60 (asserts it exists)
- `tests/hooks/fixtures/launch_level/ob_h1/item1-subagent-ids.json` — tests/hooks/test_launch_level_observations.py:53 (glob)
- `tests/hooks/fixtures/launch_level/ob_h1/item2-skill-keys.json` — tests/hooks/test_launch_level_observations.py:66
- `tests/hooks/fixtures/launch_level/ob_h1/item3-agent-isolation.json` — tests/hooks/test_launch_level_observations.py:53 (glob)
- `tests/hooks/fixtures/launch_level/ob_h1/item4-typed-implement-prompt.json` — tests/hooks/test_launch_level_observations.py:53 (glob)
- `tests/hooks/fixtures/launch_level/ob_h1/item5-monitor-approved-line.json` — tests/hooks/test_launch_level_guard.py:4030
- `tests/hooks/fixtures/launch_level/ob_h1/item6-taskcreate.json` — tests/hooks/test_launch_level_observations.py:53 (glob)

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
