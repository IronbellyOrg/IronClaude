# Batch 31 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/audit/test_report_limitations.py` — tests the audit report limitations section (referenced by: pytest discovery `tests/**/test_*.py`; target `src/superclaude/cli/audit/report_limitations.py` exists, imported at line 5)
- `tests/audit/test_resume.py` — tests audit resume from checkpoint (pytest discovery; targets `src/superclaude/cli/audit/resume.py` and `checkpoint.py` exist, imported at lines 5-13)
- `tests/audit/test_scanner_schema.py` — tests scanner output schema checks (pytest discovery; target `src/superclaude/cli/audit/scanner_schema.py` exists, imported at line 8)
- `tests/audit/test_self_audit_inv_019.py` — pins the Self-Audit section of the rf-qa-qualitative agent (referenced by: tests/audit/test_nfr_conv_9_zero_trust.py:52, src/superclaude/agents/rf-qa-qualitative.md:1142)
- `tests/audit/test_sequencing_PR06_before_PR04.py` — pins catalogue extraction from the rf-qa agent file (pytest discovery; target `src/superclaude/agents/rf-qa.md` exists, read at line 63; referenced by: tests/ci_support/timings.json:360)
- `tests/audit/test_severity_floor_unweakened.py` — hash-pins the Critical Rules block of rf-qa-qualitative (referenced by: tests/skills/fixtures/review_severity_cap_edits.yaml:458; target agent file exists, line 39)
- `tests/audit/test_slow_shrink_continues.py` — tests the fix-loop halt rule for a slow shrink (pytest discovery; imports `tests/audit/_halt_emitter.py` at line 54, which exists; referenced by: tests/ci_support/timings.json:368)
- `tests/audit/test_spot_check.py` — tests the post-consolidation spot check (pytest discovery; target `src/superclaude/cli/audit/spot_check.py` exists, imported at line 13)
- `tests/audit/test_synthetic_dnsp_dedup_not_regression.py` — tests cross-cycle dedup in the fix loop (pytest discovery; imports `tests/audit/_halt_emitter.py` at line 70; referenced by: tests/ci_support/timings.json:376)
- `tests/audit/test_tiered_keep.py` — tests tiered KEEP evidence rules (pytest discovery; target `src/superclaude/cli/audit/tiered_keep.py` exists, imported at line 11)
- `tests/audit/test_tool_orchestrator.py` — tests static-tool orchestration and its cache (pytest discovery; target `src/superclaude/cli/audit/tool_orchestrator.py` exists, imported at line 5)
- `tests/audit/test_validation.py` — tests the 10% stratified consistency pass (pytest discovery; target `src/superclaude/cli/audit/validation.py` exists, imported at line 9)
- `tests/audit/test_validation_output.py` — tests validation report wording (pytest discovery; target `src/superclaude/cli/audit/validation_output.py` exists, imported at line 4)
- `tests/audit/test_wiring_analyzer.py` — tests the AST file analyzer (pytest discovery; target `src/superclaude/cli/audit/wiring_analyzer.py` exists, imported at line 14)
- `tests/audit/test_wiring_gate.py` — tests the wiring gate and its config (pytest discovery; targets `wiring_gate.py` and `wiring_config.py` exist, lines 17-23; its `Optional[Callable]` text is fixture strings only, no wiring signal)
- `tests/audit/test_wiring_integration.py` — integration test for the unwired step_runner bug (pytest discovery; target `src/superclaude/cli/audit/wiring_gate.py` exists, line 22; `Optional[Callable]` appears in fixture strings only)
- `tests/ci_support/__init__.py` — package marker for the CI selection tooling (referenced by: scripts/ci_selection.py:53, tests/conftest.py:13)
- `tests/ci_support/conftest.py` — `cli` fixture that loads scripts/ci_selection.py (pytest conftest convention; used by tests/ci_support/test_selection_lane.py:14)
- `tests/ci_support/lanes.py` — loader of the lane table lanes.yaml (referenced by: tests/conftest.py:13, scripts/ci_selection.py:53)
- `tests/ci_support/record.py` — recorder of what a pytest run collected and ran (referenced by: tests/conftest.py:14, scripts/ci_selection.py:1148, .github/workflows/test.yml:114)
- `tests/ci_support/test_lanes.py` — tests the lane table loader (pytest discovery; imports `tests.ci_support.lanes` at line 11)
- `tests/ci_support/test_quiet_run.py` — checks a run without -v still names failed tests (pytest discovery; reads the project `addopts`, pyproject.toml:107)
- `tests/ci_support/test_record.py` — tests the recorder through pytester (pytest discovery; imports `tests.ci_support.record` at line 18)
- `tests/ci_support/test_record_xdist.py` — tests the one-writer rule under parallel runs (pytest discovery; imports `tests.ci_support.record` at line 20, loads `tests.conftest` at line 24)
- `tests/ci_support/test_selection_check.py` — tests `ci_selection.py check` (pytest discovery; imports `tests.ci_support.lanes` at line 12; target scripts/ci_selection.py exists)
- `tests/ci_support/test_selection_inventory.py` — tests `ci_selection.py inventory` (pytest discovery; target scripts/ci_selection.py exists, line 14)
- `tests/ci_support/test_selection_lane.py` — tests `ci_selection.py lane`, behind `make ci-lane` (pytest discovery; Makefile:25; uses `cli` fixture of tests/ci_support/conftest.py:16)
- `tests/ci_support/test_selection_ledger.py` — tests `ci_selection.py ledger` (pytest discovery; target scripts/ci_selection.py exists, line 14)
- `tests/ci_support/test_selection_partition.py` — tests `ci_selection.py partition` and `timings` (pytest discovery; target scripts/ci_selection.py exists, line 16)
- `tests/ci_support/test_selection_report.py` — tests `ci_selection.py report` arithmetic (pytest discovery; uses `cli` fixture of tests/ci_support/conftest.py:16)
- `tests/ci_support/test_selection_trials.py` — tests `ci_selection.py trials` manifest checks (pytest discovery; uses `cli` fixture of tests/ci_support/conftest.py:16)
- `tests/ci_support/test_serial_guard.py` — checks the serial hook test refuses parallel collection (pytest discovery; target tests/cli/test_verify_sync_hooks.py exists, line 18)
- `tests/ci_support/test_speed_case_spread.py` — tests the ordering of the four long speed cases (pytest discovery; target `spread_speed_cases` at tests/conftest.py:94, imported at line 7)
- `tests/ci_support/test_trial_manifests.py` — checks the saved trial manifests S-01 to S-10 (pytest discovery; folder named at scripts/ci_selection.py:1526 and .github/workflows/ci-trial.yml:28)
- `tests/cli/eval/__init__.py` — empty package marker (Python package convention; needed for the `tests.cli.eval` package of the 13 test files below)
- `tests/cli/eval/conftest.py` — `allowlisted_output_dir` fixture for eval tests (pytest conftest convention; used by tests/cli/eval/test_coverage_gate_integration.py:242)
- `tests/cli/eval/fixtures/__init__.py` — docstring-only package marker of the fixture folder (package convention; folder read at tests/cli/eval/test_coverage_gate_integration.py:48)
- `tests/cli/eval/test_artifact_layout.py` — tests the eval run folder layout (pytest discovery; target `src/superclaude/cli/eval/artifact_layout.py` exists, imported at line 26)
- `tests/cli/eval/test_artifact_reproducibility.py` — tests eval artifacts are reproducible (pytest discovery; targets `artifact_layout.py`, `models.py`, `reporter.py` exist, lines 58-78)
- `tests/cli/eval/test_atomic_setup.py` — tests the isolated home setup failure contract (pytest discovery; target `src/superclaude/cli/eval/isolation.py` exists, imported at line 42)
- `tests/cli/eval/test_ban_import_rule.py` — checks the lint ban on `import anthropic` in the eval package (pytest discovery; target scripts/ruff.sh exists; overlaps point 2 of test_claude_process_adapter.py)
- `tests/cli/eval/test_capability_classifications.py` — tests the hard, skip, expected-fail capability matrix (pytest discovery; targets `capabilities.py` and `commands.py` exist, lines 56-64)
- `tests/cli/eval/test_capability_dataclass.py` — tests the Capability record (pytest discovery; target `src/superclaude/cli/eval/capabilities.py` exists, imported at line 19)
- `tests/cli/eval/test_capability_gates.py` — tests the capability gate checks (pytest discovery; target `src/superclaude/cli/eval/capabilities.py` exists, imported at line 26)
- `tests/cli/eval/test_capability_report.py` — tests the capability report and its JSON form (pytest discovery; target `src/superclaude/cli/eval/capabilities.py` exists, imported at line 22)
- `tests/cli/eval/test_claude_process_adapter.py` — tests the adapter that spawns the real claude binary (pytest discovery; imports `superclaude.cli.eval` at line 50 and `superclaude.cli.pipeline.process` at line 56)
- `tests/cli/eval/test_config.py` — tests the eval config record (pytest discovery; target `src/superclaude/cli/eval/config.py` exists, imported at line 24)
- `tests/cli/eval/test_containment.py` — tests scratch-folder containment of eval runs (pytest discovery; imports `superclaude.cli.eval` at line 56)
- `tests/cli/eval/test_coverage_gate.py` — unit tests of the hook coverage gate (pytest discovery; targets `coverage.py` and `commands.py` exist, lines 19-21)
- `tests/cli/eval/test_coverage_gate_integration.py` — end-to-end tests of the hook coverage gate (pytest discovery; target `coverage.py` exists, line 37; fixtures `tests/cli/eval/fixtures/coverage_gate/` exist, line 48)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 25-30 lines of all 50 files were read (`tests/cli/eval/__init__.py` is empty). The wiring check found no real `Optional[Callable]` signature and no registry dictionary in the batch. Not traced: which SKILL.md the three fix-loop tests under `tests/audit/` read, and the exact names imported from `superclaude.cli.eval` in three test files (only the package was confirmed). No test was run.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
