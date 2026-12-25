# Batch 19 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

Shared finding for every `src/superclaude/cli/audit/` line below: grep `cli\.audit|\.audit\b|cli/audit` in `src/` outside the package found 0 imports, no Click registration in `src/superclaude/cli/main.py` (grep `wiring|reachab|audit`: 0), and no entry in `scripts/`, `plugins/`, `Makefile`, `pyproject.toml` or `.github/`. "Tests only" means the only importer found is the cited test.

- [ ] `src/superclaude/cli/asks/relay.py` — [wiring] ask relay, imported by src/superclaude/cli/asks/commands.py:20; has `ready: Callable[[], bool] | None = None` at relay.py:544, wiring path needs checking
- [ ] `src/superclaude/cli/audit/already_tracked.py` — report section for suppressed findings; tests only (tests/audit/test_already_tracked.py:5), no production importer
- [ ] `src/superclaude/cli/audit/anti_lazy.py` — uniform-classification guard; tests only (tests/audit/test_anti_lazy.py:5), no production importer
- [ ] `src/superclaude/cli/audit/artifact_emitter.py` — coverage/validation JSON emitter; tests only (tests/audit/test_artifact_emitter.py:6), no production importer
- [ ] `src/superclaude/cli/audit/auto_config.py` — cold-start config generator (`.cleanup-audit.json`); tests only (tests/audit/test_auto_config.py:9), no production importer
- [ ] `src/superclaude/cli/audit/batch_decomposer.py` — monorepo batch splitter; used by dry_run.py:12 and tests/audit/test_batch_decomposer.py:5 only, no production importer
- [ ] `src/superclaude/cli/audit/batch_retry.py` — batch retry policy; tests only (tests/audit/test_batch_retry.py:9), no production importer
- [ ] `src/superclaude/cli/audit/budget.py` — token budget tracker; tests only (tests/audit/test_budget.py:8), no production importer
- [ ] `src/superclaude/cli/audit/budget_caveat.py` — budget caveat text constants; tests only (tests/audit/test_budget_caveat.py:3), no production importer
- [ ] `src/superclaude/cli/audit/checkpoint.py` — progress.json checkpointing; used by batch_retry.py:16, resume.py:12 and tests/audit/test_checkpoint.py:11 only
- [ ] `src/superclaude/cli/audit/classification.py` — two-tier classification engine; used by 9 sibling modules (e.g. consolidation.py:13) and tests/audit/test_classification.py:10 only
- [ ] `src/superclaude/cli/audit/consolidation.py` — cross-phase finding dedup; used by siblings (anti_lazy.py:13) and tests/audit/test_consolidation.py:8 only
- [ ] `src/superclaude/cli/audit/coverage.py` — per-tier coverage tracker; used by artifact_emitter.py:14 and tests/audit/test_coverage.py:9 only
- [ ] `src/superclaude/cli/audit/dead_code.py` — dead-code candidate detector; tests only (tests/audit/test_dead_code.py:5), no production importer
- [ ] `src/superclaude/cli/audit/dependency_graph.py` — 3-tier dependency graph; used by dead_code.py:16 and tests/audit/test_dependency_graph.py:5 only
- [ ] `src/superclaude/cli/audit/dir_assessment.py` — large-directory assessment blocks; used by report_depth.py:19 and tests/audit/test_dir_assessment.py:5 only
- [ ] `src/superclaude/cli/audit/docs_audit.py` — docs broken-ref and staleness audit; tests only (tests/audit/test_docs_audit.py:7), no production importer
- [ ] `src/superclaude/cli/audit/dry_run.py` — dry-run cost estimate; tests only (tests/audit/test_dry_run.py:5), no production importer
- [ ] `src/superclaude/cli/audit/duplication.py` — duplication matrix; tests only (tests/audit/test_duplication.py:5), no production importer
- [ ] `src/superclaude/cli/audit/dynamic_imports.py` — dynamic-import KEEP:monitor policy; tests only (tests/audit/test_dynamic_imports.py:11), no production importer
- [ ] `src/superclaude/cli/audit/env_matrix.py` — env-key drift matrix; tests only (tests/audit/test_env_matrix.py:5), no production importer
- [ ] `src/superclaude/cli/audit/escalation.py` — low-confidence escalation; tests only (tests/audit/test_escalation.py:11), no production importer
- [ ] `src/superclaude/cli/audit/filetype_rules.py` — per-file-type evidence rules; tests only (tests/audit/test_filetype_rules.py:11), no production importer
- [ ] `src/superclaude/cli/audit/gitignore_checker.py` — tracked-but-ignored detector; tests only (tests/audit/test_gitignore_checker.py:10), no production importer
- [ ] `src/superclaude/cli/audit/known_issues.py` — known-issues suppression registry; used by already_tracked.py:15 and tests/audit/test_known_issues.py:7 only
- [ ] `src/superclaude/cli/audit/profile_generator.py` — 8-field file profile generator; tests only (tests/audit/test_profile_generator.py:7), no production importer
- [ ] `src/superclaude/cli/audit/profiler.py` — domain/risk profiler; used by auto_config.py:15, dry_run.py:13 and tests/audit/test_profiler.py:5 only
- [ ] `src/superclaude/cli/audit/reachability.py` — AST reachability gate; no importer at all: grep `audit\.reachability|ReachabilityAnalyzer|run_reachability_gate` in src, tests, scripts, plugins: 0 outside the file; no test found
- [ ] `src/superclaude/cli/audit/report_completeness.py` — mandated-section check; tests only (tests/audit/test_report_completeness.py:3), no production importer
- [ ] `src/superclaude/cli/audit/report_depth.py` — report depth modes; tests only (tests/audit/test_report_depth.py:10), no production importer
- [ ] `src/superclaude/cli/audit/report_limitations.py` — known-limitations report section; tests only (tests/audit/test_report_limitations.py:5), no production importer
- [ ] `src/superclaude/cli/audit/resume.py` — resume of interrupted runs; tests only (tests/audit/test_resume.py:13), no production importer
- [ ] `src/superclaude/cli/audit/scanner_schema.py` — scanner output schema; used by profile_generator.py:28 and tests/audit/test_scanner_schema.py:8 only
- [ ] `src/superclaude/cli/audit/spot_check.py` — [wiring] stratified spot-check; `reclassify_fn: Callable[...] | None = None` at spot_check.py:81; importers are siblings and tests/audit/test_spot_check.py:13 only
- [ ] `src/superclaude/cli/audit/tiered_keep.py` — graduated KEEP evidence rule; tests only (tests/audit/test_tiered_keep.py:11), no production importer
- [ ] `src/superclaude/cli/audit/tool_orchestrator.py` — [wiring] static-tool cache layer; `analyzer: AnalysisTool | None = None` (a Callable alias, line 105) at :160; importers are siblings and tests/audit/test_tool_orchestrator.py:5 only
- [ ] `src/superclaude/cli/audit/validation.py` — 10% consistency validation; tests only (tests/audit/test_validation.py:9); overlaps spot_check.py (same 10% stratified sample idea), possible duplicate
- [ ] `src/superclaude/cli/audit/validation_output.py` — consistency-rate wording; used by artifact_emitter.py:16 and tests/audit/test_validation_output.py:4 only
- [ ] `src/superclaude/cli/audit/wiring_analyzer.py` — AST analyzer plugin for the tool orchestrator; tests only (tests/audit/test_wiring_analyzer.py:14), no production importer
- [ ] `src/superclaude/cli/audit/wiring_config.py` — wiring-gate config and whitelist loader; used by wiring_gate.py:29 and tests/audit/test_wiring_gate.py:17 only
- [ ] `src/superclaude/cli/audit/wiring_gate.py` — unwired-callable/orphan/registry gate; tests only (tests/audit/test_wiring_gate.py:23); grep `WIRING_GATE|run_wiring_analysis` in src outside the package: 0 code hits

## Keep (verified legitimate)

- `src/superclaude/cli/asks/decision_store.py` — locked writer of the decision ledger (referenced by: src/superclaude/cli/asks/module.py:61)
- `src/superclaude/cli/asks/decision_view.py` — shared read model of the decision ledger (referenced by: src/superclaude/cli/observe/decision_adapter.py:46)
- `src/superclaude/cli/asks/module.py` — ask relay engine module (referenced by: src/superclaude/cli/engine/registry.py:15, loaded with importlib at registry.py:30)
- `src/superclaude/cli/asks/net.py` — retired ask-net name, limits and status line (referenced by: src/superclaude/cli/asks/commands.py:20)
- `src/superclaude/cli/asks/policy.py` — checked Orca runners and ask policies (referenced by: src/superclaude/cli/coord_watch/policy.py:19)
- `src/superclaude/cli/asks/store.py` — ask ledger file (referenced by: src/superclaude/cli/asks/relay.py:35)
- `src/superclaude/cli/audit/__init__.py` — package marker, loaded by convention while tests import the package (referenced by: tests/audit/test_classification.py:10)
- `src/superclaude/cli/audit/credential_scanner.py` — secret patterns, pinned against the live closeout script (referenced by: tests/skills/test_closeout_protocol.py:32; src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:195)
- `src/superclaude/cli/branch_roles.py` — reader of .github/branch-roles.conf (referenced by: src/superclaude/cli/reflect/config.py:24; scripts/apply_org_rulesets.py:27)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 20 to 35 lines of all 50 files were read. `.dev/` was not searched. The callers inside each test file were not opened; test imports were taken from grep output only.

## Summary

- DELETE: 0 | REVIEW: 41 | KEEP: 9 | .gitignore: 0
