# Batch 30 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/audit/test_evidence_bound_tb_add_8.py` — Test of a pure-Python model against fixtures in `tests/audit/fixtures/execution_context/`; reads no shipped file. Docstring line 12 cites `src/superclaude/skills/task-builder/SKILL.md`, which is gone. Still imported by `tests/audit/test_invariant_preservation_NFR_6_through_10.py:81`.
- [ ] `tests/audit/test_execution_context_full.py` — Checks only its own fixture `fixtures/execution_context/fully_populated.md`; no shipped code or agent file is read. The task-builder skill that produced this block was removed in 6.1.0 (`src/superclaude/rules/core/ib_agent_core.md:460`).
- [ ] `tests/audit/test_execution_context_minimal_buildrequest.py` — Checks only its own fixture `fixtures/execution_context/minimal_buildrequest.md`; no shipped file is read. The producer (task-builder skill) was removed in 6.1.0, so the test target may be gone.
- [ ] `tests/audit/test_execution_context_no_file_paths.py` — Runs a regex over three fixtures in `fixtures/execution_context/` only; no shipped file is read. The producer (task-builder skill) was removed in 6.1.0, so the test target may be gone.
- [ ] `tests/audit/test_hidden_input_guard.py` — Compares fixtures in `fixtures/hidden_input_guard/` only. Its own docstring (lines 11-13) says the rule-file layer was removed because the task-builder agent and skill no longer ship.
- [ ] `tests/audit/test_inherited_verdict_freshness_inv_002.py` — Synthetic two-cycle test of a helper defined in the test itself. It models a `SKILL.md §A.10.5` procedure of the removed task-builder skill; the "Static SKILL.md procedure checks" section (lines 276-279) is empty.
- [ ] `tests/audit/test_monotonicity_halt_F_5_5_5.py` — Tests `tests/audit/_halt_emitter.py`, a test-only model of the removed task-builder `SKILL.md §A.9` halt rule. Docstring point 5 promises a SKILL.md check, but `REPO_ROOT` (line 43) is never used to read any file.
- [ ] `tests/audit/test_regression_halt_pass1_fail2.py` — Tests `tests/audit/_halt_emitter.py`, a test-only model of the removed task-builder `SKILL.md §A.9` halt rule. Docstring point 5 promises a SKILL.md check, but `REPO_ROOT` (line 53) is never used to read any file.

## Keep (verified legitimate)

- `tests/audit/test_auto_config.py` — unit test of `src/superclaude/cli/audit/auto_config.py` (import at line 9; pytest discovery; referenced by: tests/ci_support/timings.json:144)
- `tests/audit/test_axis_column_populated.py` — pins the Axis column in `src/superclaude/agents/rf-qa-qualitative.md` (path at line 26, file exists; referenced by: tests/ci_support/timings.json:148)
- `tests/audit/test_batch_decomposer.py` — unit test of `src/superclaude/cli/audit/batch_decomposer.py` (import at line 5; referenced by: tests/ci_support/timings.json:152)
- `tests/audit/test_batch_retry.py` — unit test of `src/superclaude/cli/audit/batch_retry.py` and `checkpoint.py` (imports at lines 9, 14; referenced by: tests/ci_support/timings.json:156)
- `tests/audit/test_benchmark.py` — benchmark of the audit pipeline over 10 existing `superclaude.cli.audit` modules (imports at lines 9-30; referenced by: tests/ci_support/timings.json:160)
- `tests/audit/test_budget.py` — unit test of `src/superclaude/cli/audit/budget.py` (import at line 8; referenced by: tests/ci_support/timings.json:164)
- `tests/audit/test_budget_caveat.py` — unit test of `src/superclaude/cli/audit/budget_caveat.py` (import at line 3; referenced by: tests/ci_support/timings.json:168)
- `tests/audit/test_checkpoint.py` — unit test of `src/superclaude/cli/audit/checkpoint.py` (import at line 11; referenced by: tests/ci_support/timings.json:172)
- `tests/audit/test_classification.py` — unit test of `src/superclaude/cli/audit/classification.py` (import at line 10; referenced by: tests/ci_support/timings.json:176)
- `tests/audit/test_concurrent_isolation.py` — two-run isolation test over `batch_decomposer`, `checkpoint`, `known_issues`, `tool_orchestrator` (imports at lines 12-25; referenced by: tests/ci_support/timings.json:180)
- `tests/audit/test_consolidation.py` — unit test of `src/superclaude/cli/audit/consolidation.py` (import at line 8; referenced by: tests/ci_support/timings.json:184)
- `tests/audit/test_coverage.py` — unit test of `src/superclaude/cli/audit/coverage.py` (import at line 9; referenced by: tests/ci_support/timings.json:188)
- `tests/audit/test_credential_scanner.py` — unit test of `src/superclaude/cli/audit/credential_scanner.py` (import at line 8; referenced by: tests/ci_support/timings.json:192)
- `tests/audit/test_dead_code.py` — unit test of `src/superclaude/cli/audit/dead_code.py` (import at line 5; referenced by: tests/ci_support/timings.json:196)
- `tests/audit/test_dependency_graph.py` — unit test of `src/superclaude/cli/audit/dependency_graph.py` (import at line 5; referenced by: tests/ci_support/timings.json:200)
- `tests/audit/test_dir_assessment.py` — unit test of `src/superclaude/cli/audit/dir_assessment.py` (import at line 5; referenced by: tests/ci_support/timings.json:204)
- `tests/audit/test_dnsp_all_agents_fail_bypass.py` — pins the Fix Cycles rule in `rf-qa.md` and `rf-qa-qualitative.md` (paths at lines 60-61, both exist; referenced by: tests/skills/fixtures/review_severity_cap_edits.yaml:444)
- `tests/audit/test_dnsp_dedup_collapse.py` — pins the dedup-collapse rule in `rf-qa.md` and `rf-qa-qualitative.md` (paths at lines 53-54; referenced by: tests/ci_support/timings.json:212)
- `tests/audit/test_dnsp_does_not_serialize_cohort.py` — pins the cohort-concurrency rule in the two rf-qa agents (paths at lines 59-60; referenced by: tests/audit/test_invariant_preservation_NFR_6_through_10.py:75)
- `tests/audit/test_dnsp_twice_exhaust.py` — pins the synthetic finding schema in the two rf-qa agents (paths at lines 64-65; referenced by: tests/audit/test_dnsp_dedup_collapse.py:60)
- `tests/audit/test_docs_audit.py` — unit test of `src/superclaude/cli/audit/docs_audit.py` (import at line 7; referenced by: tests/ci_support/timings.json:224)
- `tests/audit/test_drift_axis_inactive_when_no_goal_baseline.py` — pins the `drift-axis-inactive` annotation in `rf-qa-qualitative.md` (path at line 26; referenced by: tests/ci_support/timings.json:228)
- `tests/audit/test_dry_run.py` — unit test of `src/superclaude/cli/audit/dry_run.py` (import at line 5; referenced by: tests/ci_support/timings.json:232)
- `tests/audit/test_duplication.py` — unit test of `src/superclaude/cli/audit/duplication.py` (import at line 5; referenced by: tests/ci_support/timings.json:236)
- `tests/audit/test_dynamic_enumeration_inv_010.py` — reads the check catalogue in `src/superclaude/agents/rf-qa.md` (line 62); has stale SKILL.md line constants (lines 76-77) (referenced by: tests/audit/test_sequencing_PR06_before_PR04.py:542)
- `tests/audit/test_dynamic_imports.py` — unit test of `src/superclaude/cli/audit/dynamic_imports.py` (import at line 11; referenced by: tests/ci_support/timings.json:244)
- `tests/audit/test_env_matrix.py` — unit test of `src/superclaude/cli/audit/env_matrix.py` (import at line 5; referenced by: tests/ci_support/timings.json:248)
- `tests/audit/test_escalation.py` — unit test of `src/superclaude/cli/audit/escalation.py` (import at line 11; referenced by: tests/ci_support/timings.json:252)
- `tests/audit/test_eval_wiring_multifile.py` — multi-file test of `wiring_gate.py` and `wiring_config.py` (imports at lines 18-19); `Optional[Callable]` appears only inside fixture source strings (referenced by: tests/ci_support/timings.json:256)
- `tests/audit/test_filetype_rules.py` — unit test of `src/superclaude/cli/audit/filetype_rules.py` (import at line 11; referenced by: tests/ci_support/timings.json:276)
- `tests/audit/test_five_axes_overlay.py` — pins the heading order in `src/superclaude/agents/rf-qa-qualitative.md` (path at line 24; referenced by: tests/ci_support/timings.json:280)
- `tests/audit/test_full_docs_audit.py` — unit test of `src/superclaude/cli/audit/docs_audit.py` full audit (import at line 7; referenced by: tests/ci_support/timings.json:284)
- `tests/audit/test_gitignore_checker.py` — unit test of `src/superclaude/cli/audit/gitignore_checker.py` (import at line 10; referenced by: tests/ci_support/timings.json:288)
- `tests/audit/test_invariant_preservation_NFR_6_through_10.py` — composite gate importing four sibling tests (lines 75-95) and reading `rf-qa.md`; docstring cites a `.dev/releases/` path (referenced by: tests/ci_support/timings.json:300)
- `tests/audit/test_known_issues.py` — unit test of `src/superclaude/cli/audit/known_issues.py` (import at line 7; referenced by: tests/ci_support/timings.json:304)
- `tests/audit/test_known_issues_lifecycle.py` — expiry and eviction test of `src/superclaude/cli/audit/known_issues.py` (import at line 7; referenced by: tests/ci_support/timings.json:308)
- `tests/audit/test_nfr_conv_6_self_contained.py` — checks the five-field item schema against `src/superclaude/agents/rf-qa.md` (line 32) (referenced by: tests/audit/test_invariant_preservation_NFR_6_through_10.py:87)
- `tests/audit/test_nfr_conv_9_zero_trust.py` — pins the PASS/FAIL wording in `src/superclaude/agents/rf-qa.md` (line 60) (referenced by: tests/audit/test_invariant_preservation_NFR_6_through_10.py:95)
- `tests/audit/test_profile_generator.py` — unit test of `src/superclaude/cli/audit/profile_generator.py` (import at line 7; referenced by: tests/ci_support/timings.json:324)
- `tests/audit/test_profiler.py` — unit test of `src/superclaude/cli/audit/profiler.py` (import at line 5; referenced by: tests/ci_support/timings.json:328)
- `tests/audit/test_report_completeness.py` — unit test of `src/superclaude/cli/audit/report_completeness.py` (import at line 3; referenced by: tests/ci_support/timings.json:336)
- `tests/audit/test_report_depth.py` — unit test of `src/superclaude/cli/audit/report_depth.py` (import at line 10; referenced by: tests/ci_support/timings.json:340)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 30 or more lines of all 50 files were read. Import targets were checked against a listing of `src/superclaude/cli/audit/*.py`. No test was run. No file has a real wiring trigger (no injectable callable parameter, no dispatch table, not in a provider folder).

## Summary

- DELETE: 0 | REVIEW: 8 | KEEP: 42 | .gitignore: 0
