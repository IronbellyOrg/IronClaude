# Batch 18 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- [ ] `src/superclaude/__version__.py` - stale 0.4.0, superseded by __init__.py:8 (grep: 0 references outside .dev, pattern: "from superclaude\.__version__|__version__\.py"); dynamic loading checked

## Need Decision
- [ ] `src/superclaude/cli/asks/relay.py` - [wiring] line 547 has `ready: Callable[[], bool] | None = None`; actively imported (commands.py:20); verify wiring
- [ ] `src/superclaude/cli/audit/reachability.py` - no import or test found; only mention is docs/memory/solutions_learned.jsonl:2; 37 .dev mentions, possibly unfinished feature

## Keep (verified legitimate)
- `src/superclaude/__init__.py` - src/superclaude/cli/main.py:15
- `src/superclaude/agents/__init__.py` - empty package marker; src/superclaude/cli/install_agents.py:14
- `src/superclaude/cli/__init__.py` - pyproject.toml:66
- `src/superclaude/cli/asks/__init__.py` - src/superclaude/cli/main.py:604
- `src/superclaude/cli/asks/commands.py` - src/superclaude/cli/asks/__init__.py:3
- `src/superclaude/cli/asks/decide_commands.py` - src/superclaude/cli/asks/commands.py:21
- `src/superclaude/cli/asks/decision_commands.py` - src/superclaude/cli/asks/commands.py:22
- `src/superclaude/cli/asks/decision_decide.py` - src/superclaude/cli/asks/decide_commands.py:26
- `src/superclaude/cli/asks/decision_fold.py` - src/superclaude/cli/asks/decide_commands.py:36
- `src/superclaude/cli/asks/decision_ingest.py` - src/superclaude/cli/asks/module.py:61
- `src/superclaude/cli/asks/decision_match.py` - src/superclaude/cli/asks/decision_commands.py:42
- `src/superclaude/cli/asks/decision_record.py` - src/superclaude/cli/asks/decide_commands.py:27
- `src/superclaude/cli/asks/decision_store.py` - src/superclaude/cli/asks/decide_commands.py:27
- `src/superclaude/cli/asks/decision_view.py` - src/superclaude/cli/asks/decide_commands.py:28
- `src/superclaude/cli/asks/module.py` - src/superclaude/cli/asks/commands.py:19
- `src/superclaude/cli/asks/net.py` - src/superclaude/cli/asks/commands.py:20
- `src/superclaude/cli/asks/policy.py` - src/superclaude/cli/asks/commands.py:30
- `src/superclaude/cli/asks/store.py` - src/superclaude/cli/asks/commands.py:20
- `src/superclaude/cli/audit/__init__.py` - tests/audit/test_dead_code.py:5; whole package: no production importer found
- `src/superclaude/cli/audit/already_tracked.py` - tests only: tests/audit/test_already_tracked.py:5
- `src/superclaude/cli/audit/anti_lazy.py` - tests only: tests/audit/test_anti_lazy.py:5
- `src/superclaude/cli/audit/artifact_emitter.py` - tests only: tests/audit/test_artifact_emitter.py:6
- `src/superclaude/cli/audit/auto_config.py` - tests only: tests/audit/test_auto_config.py:9
- `src/superclaude/cli/audit/batch_decomposer.py` - tests only: tests/audit/test_batch_decomposer.py:5
- `src/superclaude/cli/audit/batch_retry.py` - tests only: tests/audit/test_batch_retry.py:9
- `src/superclaude/cli/audit/budget.py` - tests only: tests/audit/test_budget.py:8
- `src/superclaude/cli/audit/budget_caveat.py` - tests only: tests/audit/test_budget_caveat.py:3
- `src/superclaude/cli/audit/checkpoint.py` - tests only: tests/audit/test_checkpoint.py:11
- `src/superclaude/cli/audit/classification.py` - tests only: tests/audit/test_classification.py:10
- `src/superclaude/cli/audit/consolidation.py` - tests only: tests/audit/test_consolidation.py:8
- `src/superclaude/cli/audit/coverage.py` - tests only: tests/audit/test_coverage.py:9
- `src/superclaude/cli/audit/credential_scanner.py` - tests only: tests/skills/test_closeout_protocol.py:32
- `src/superclaude/cli/audit/dead_code.py` - tests only: tests/audit/test_dead_code.py:5
- `src/superclaude/cli/audit/dependency_graph.py` - tests only: tests/audit/test_dependency_graph.py:5
- `src/superclaude/cli/audit/dir_assessment.py` - tests only: tests/audit/test_dir_assessment.py:5
- `src/superclaude/cli/audit/docs_audit.py` - tests only: tests/audit/test_docs_audit.py:7
- `src/superclaude/cli/audit/dry_run.py` - tests only: tests/audit/test_dry_run.py:5
- `src/superclaude/cli/audit/duplication.py` - tests only: tests/audit/test_duplication.py:5
- `src/superclaude/cli/audit/dynamic_imports.py` - tests only: tests/audit/test_dynamic_imports.py:11
- `src/superclaude/cli/audit/env_matrix.py` - tests only: tests/audit/test_env_matrix.py:5
- `src/superclaude/cli/audit/escalation.py` - tests only: tests/audit/test_escalation.py:11
- `src/superclaude/cli/audit/filetype_rules.py` - tests only: tests/audit/test_filetype_rules.py:11
- `src/superclaude/cli/audit/gitignore_checker.py` - tests only: tests/audit/test_gitignore_checker.py:10
- `src/superclaude/cli/audit/known_issues.py` - tests only: tests/audit/test_known_issues.py:7
- `src/superclaude/cli/audit/profile_generator.py` - tests only: tests/audit/test_profile_generator.py:7
- `src/superclaude/cli/audit/profiler.py` - tests only: tests/audit/test_profiler.py:5
- `src/superclaude/cli/audit/report_completeness.py` - tests only: tests/audit/test_report_completeness.py:3

Tests are discovered through pyproject.toml:103 (testpaths).

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 1 | REVIEW: 2 | KEEP: 47 | .gitignore: 0
