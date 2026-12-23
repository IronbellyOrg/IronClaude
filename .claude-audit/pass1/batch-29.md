# Batch 29 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/audit/test_dry_run.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.dry_run`
- `tests/audit/test_duplication.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.duplication`
- `tests/audit/test_dynamic_enumeration_inv_010.py` — pytest-discovered (pyproject.toml:103); also named at tests/audit/test_sequencing_PR06_before_PR04.py:33
- `tests/audit/test_dynamic_imports.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.dynamic_imports`
- `tests/audit/test_env_matrix.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.env_matrix`
- `tests/audit/test_escalation.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.escalation`
- `tests/audit/test_eval_wiring_multifile.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.wiring_gate`
- `tests/audit/test_evidence_bound_tb_add_8.py` — pytest-discovered (pyproject.toml:103); also named at tests/audit/test_invariant_preservation_NFR_6_through_10.py:37
- `tests/audit/test_execution_context_full.py` — pytest-discovered (pyproject.toml:103); reads fixture `fully_populated.md`
- `tests/audit/test_execution_context_minimal_buildrequest.py` — pytest-discovered (pyproject.toml:103); reads fixture `minimal_buildrequest.md`
- `tests/audit/test_execution_context_no_file_paths.py` — pytest-discovered (pyproject.toml:103); reads execution-context fixtures
- `tests/audit/test_filetype_rules.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.filetype_rules`
- `tests/audit/test_five_axes_overlay.py` — pytest-discovered (pyproject.toml:103); checks the `rf-qa-qualitative.md` agent file
- `tests/audit/test_full_docs_audit.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.docs_audit`
- `tests/audit/test_gitignore_checker.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.gitignore_checker`
- `tests/audit/test_hidden_input_guard.py` — pytest-discovered (pyproject.toml:103); checks execution-context fixtures give identical output
- `tests/audit/test_inherited_verdict_freshness_inv_002.py` — pytest-discovered (pyproject.toml:103); also listed at .secrets.baseline:288
- `tests/audit/test_invariant_preservation_NFR_6_through_10.py` — pytest-discovered (pyproject.toml:103); combined check of five quality-gate rules
- `tests/audit/test_known_issues.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.known_issues`
- `tests/audit/test_known_issues_lifecycle.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.known_issues`
- `tests/audit/test_monotonicity_halt_F_5_5_5.py` — pytest-discovered (pyproject.toml:103); also named at tests/audit/_halt_emitter.py:6
- `tests/audit/test_nfr_conv_6_self_contained.py` — pytest-discovered (pyproject.toml:103); also named at tests/audit/test_invariant_preservation_NFR_6_through_10.py:29
- `tests/audit/test_nfr_conv_9_zero_trust.py` — pytest-discovered (pyproject.toml:103); also named at tests/audit/test_invariant_preservation_NFR_6_through_10.py:53
- `tests/audit/test_profile_generator.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.profile_generator`
- `tests/audit/test_profiler.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.profiler`
- `tests/audit/test_regression_halt_pass1_fail2.py` — pytest-discovered (pyproject.toml:103); also named at tests/audit/_halt_emitter.py:7
- `tests/audit/test_report_completeness.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.report_completeness`
- `tests/audit/test_report_depth.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.report_depth`
- `tests/audit/test_report_limitations.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.report_limitations`
- `tests/audit/test_resume.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.resume`
- `tests/audit/test_scanner_schema.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.scanner_schema`
- `tests/audit/test_self_audit_inv_019.py` — pytest-discovered (pyproject.toml:103); also cited at src/superclaude/agents/rf-qa-qualitative.md:1142
- `tests/audit/test_sequencing_PR06_before_PR04.py` — pytest-discovered (pyproject.toml:103); checks `rf-qa.md` rule-list handling
- `tests/audit/test_severity_floor_unweakened.py` — pytest-discovered (pyproject.toml:103); also referenced at tests/skills/fixtures/review_severity_cap_edits.yaml:458
- `tests/audit/test_slow_shrink_continues.py` — pytest-discovered (pyproject.toml:103); uses helper `_halt_emitter.py`
- `tests/audit/test_spot_check.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.spot_check`
- `tests/audit/test_synthetic_dnsp_dedup_not_regression.py` — pytest-discovered (pyproject.toml:103); tests that repeated failed findings are not regressions
- `tests/audit/test_tiered_keep.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.tiered_keep`
- `tests/audit/test_tool_orchestrator.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.tool_orchestrator`
- `tests/audit/test_validation.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.validation`
- `tests/audit/test_validation_output.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.validation_output`
- `tests/audit/test_wiring_analyzer.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.wiring_analyzer`
- `tests/audit/test_wiring_gate.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.wiring_gate`
- `tests/audit/test_wiring_integration.py` — pytest-discovered (pyproject.toml:103); imports `superclaude.cli.audit.wiring_gate`
- `tests/ci_support/__init__.py` — package marker for imports such as scripts/ci_selection.py:52
- `tests/ci_support/conftest.py` — pytest auto-loads it; its `cli` fixture is used at tests/ci_support/test_selection_check.py:105
- `tests/ci_support/lanes.py` — imported at scripts/ci_selection.py:52
- `tests/ci_support/record.py` — imported at scripts/ci_selection.py:1047; referenced at .github/workflows/test.yml:114
- `tests/ci_support/test_lanes.py` — pytest-discovered (pyproject.toml:103); also referenced at tests/ci_support/test_record.py:330
- `tests/ci_support/test_quiet_run.py` — pytest-discovered (pyproject.toml:103); no other live mention, checks failed tests are named

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
- Not checked: no tests were run. The wiring patterns matched in `tests/audit` test files are sample code or descriptions, so none is flagged.
