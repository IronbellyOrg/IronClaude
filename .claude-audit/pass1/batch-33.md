# Batch 33 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/cli/eval/test_signal_handling.py` — [wiring] Helper `_make_runner` has `deploy_hooks: Optional[Callable[[Path], None]] = None` (line 389). Otherwise live: targets `CancellationToken`, `SignalHandlerInstaller` exist at src/superclaude/cli/eval/signal_handler.py:56, :136.
- [ ] `tests/cli/eval/test_validation_commands.py` — Structure check of docs/eval/validation-commands.md (exists). Uncertain: the doc links logs under `.dev/releases/current/cliEval/evidence/T06.11/` (doc:33), Glob found 0 files there, and the test's `EVIDENCE_ROOT` (line 27) is never used.

## Keep (verified legitimate)

All files below are also collected by pytest discovery (pyproject.toml:103-104, `testpaths = ["tests"]`, `python_files = ["test_*.py"]`).

- `tests/cli/eval/test_schema_load.py` — tests the suite JSON schema (referenced by: src/superclaude/cli/eval/suites/__init__.py:12 `SCHEMA_PATH`; fixtures in tests/cli/eval/fixtures/)
- `tests/cli/eval/test_schema_validate.py` — tests manifest validation (referenced by: src/superclaude/cli/eval/loader.py:298 `validate_manifest`)
- `tests/cli/eval/test_scratch_root_allowlist.py` — tests the scratch-folder allowlist (referenced by: src/superclaude/cli/eval/config.py:165 `resolve_scratch_root`)
- `tests/cli/eval/test_scratch_root_policy.py` — tests the policy text and its doc (referenced by: src/superclaude/cli/eval/config.py:42, :251; docs/eval/scratch-roots.md exists)
- `tests/cli/eval/test_scratch_snapshot_race.py` — pins the parallel-test leak snapshot fix (referenced by: src/superclaude/cli/eval/loader.py:298; sibling tests/cli/eval/test_schema_id_rejection.py exists)
- `tests/cli/eval/test_single_command.py` — smoke test of `eval run --suite real --eval E1` (referenced by: src/superclaude/cli/eval/suites/real.yaml exists; docstring about "pre-E1" skips is out of date, skip logic at line 219 still valid)
- `tests/cli/eval/test_suite_loader.py` — tests the suite loader chain (referenced by: src/superclaude/cli/eval/loader.py:455 `SuiteLoader`)
- `tests/cli/eval/test_suite_runtime.py` — wall-clock budget test for 15 evals (referenced by: src/superclaude/cli/eval/orchestrator.py:110 `RunOrchestrator`)
- `tests/cli/eval/test_summary_schema.py` — tests the summary JSON schema (referenced by: src/superclaude/cli/eval/models.py:62 `EVAL_STATUSES`; src/superclaude/cli/eval/schemas/summary.schema.json exists)
- `tests/cli/eval/test_symlink_attacks.py` — symlink escape tests for eval isolation (referenced by: src/superclaude/cli/eval/isolation.py exists; pytest discovery)
- `tests/cli/eval/test_tavily_eval_capability.py` — drift guard for the Tavily capability row (referenced by: src/superclaude/cli/eval/capabilities.py:184; src/superclaude/cli/eval/commands.py:1091)
- `tests/cli/reflect/__init__.py` — empty package marker, needed for relative and dotted imports (referenced by: tests/cli/reflect/test_ensemble_unit.py:231; tests/cli/reflect/test_base_precedence.py:20)
- `tests/cli/reflect/conftest.py` — shared fixtures for the reflect tests, loaded by pytest convention (referenced by: tests/cli/reflect/test_cli_smoke.py:23; tests/cli/reflect/test_verdict_mapping.py:15)
- `tests/cli/reflect/fixtures/__init__.py` — empty package marker in a fixture folder that tests read (convention; folder read at tests/cli/reflect/conftest.py:17, :119). No `from .fixtures` import found (0 hits in tests/cli/reflect).
- `tests/cli/reflect/test_base_precedence.py` — tests `--base` precedence (referenced by: src/superclaude/cli/reflect/config.py:279 `resolve_config`)
- `tests/cli/reflect/test_classify_fix.py` — tests the auto-fix classifier (referenced by: src/superclaude/cli/reflect/contract.py:384 `classify_fix`, :137)
- `tests/cli/reflect/test_claudeprocess_reflect_children_restricted.py` — tests reviewer children launch restricted (referenced by: src/superclaude/cli/reflect/ensemble.py:514; src/superclaude/cli/pipeline/process.py exists)
- `tests/cli/reflect/test_cli_smoke.py` — CLI help, dry-run and print-command tests (referenced by: src/superclaude/cli/reflect/commands.py:54, :529)
- `tests/cli/reflect/test_contract_fallback_metadata.py` — tests fallback metadata in the contract (referenced by: src/superclaude/cli/reflect/fallback.py:111; ensemble.py:722)
- `tests/cli/reflect/test_contract_status_cli.py` — tests `reflect contract-status` (referenced by: src/superclaude/cli/reflect/commands.py:101)
- `tests/cli/reflect/test_docs_cli_parity.py` — keeps the reflect guide in step with the CLI flags (referenced by: src/superclaude/cli/reflect/commands.py:336; docs/guides/reflect-cli-tools-guide.md exists)
- `tests/cli/reflect/test_ensemble_fallback_engage.py` — tests the fallback on/off gate (referenced by: src/superclaude/cli/reflect/ensemble.py:296 `run_tier2_ensemble`)
- `tests/cli/reflect/test_ensemble_fallback_stub.py` — network-free replay of the fallback ladder (referenced by: src/superclaude/cli/reflect/fallback.py:411; ensemble.py:201)
- `tests/cli/reflect/test_ensemble_stub_integration.py` — integration tests of the second-tier reviewer ensemble (referenced by: src/superclaude/cli/reflect/ensemble.py:296)
- `tests/cli/reflect/test_ensemble_unit.py` — ensemble unit tests (referenced by: src/superclaude/cli/reflect/ensemble.py:722; src/superclaude/cli/swarm/lenses/reflect_review.py exists)
- `tests/cli/reflect/test_fallback_classify.py` — tests outcome classification (referenced by: src/superclaude/cli/reflect/fallback.py:152)
- `tests/cli/reflect/test_fallback_config.py` — tests fallback config defaults (referenced by: src/superclaude/cli/reflect/config.py:279)
- `tests/cli/reflect/test_fallback_plan.py` — tests fallback planning (referenced by: src/superclaude/cli/reflect/fallback.py:182, :263)
- `tests/cli/reflect/test_fallback_select.py` — tests quorum and reviewer selection (referenced by: src/superclaude/cli/reflect/fallback.py:161, :229)
- `tests/cli/reflect/test_fallback_slot_factory.py` — tests slot-to-model binding (referenced by: src/superclaude/cli/reflect/fallback.py:263)
- `tests/cli/reflect/test_fix_loop.py` — tests the audit, fix, re-check loop (referenced by: src/superclaude/cli/reflect/runner.py:450 `ReflectRunner`)
- `tests/cli/reflect/test_grader_yaml_root.py` — tests the reflect eval grader, loaded by path (referenced by: .dev/eval-workspaces/sc-reflect/grader.py exists; note the target lives in the `.dev/` archive area)
- `tests/cli/reflect/test_isolate_reviewers_cli.py` — tests `--isolate-reviewers` (referenced by: src/superclaude/cli/reflect/config.py:190, :147)
- `tests/cli/reflect/test_marker_suppression.py` — tests the recursion-breaker env marker (referenced by: src/superclaude/cli/reflect/commands.py:54; src/superclaude/skills/sc-reflect-protocol/SKILL.md exists)
- `tests/cli/reflect/test_no_nesting_guard.py` — source scan banning agent calls in the reflect package (referenced by: tests/cli/reflect/test_ensemble_unit.py:231; src/superclaude/cli/reflect/runner.py:450)
- `tests/cli/reflect/test_panel_contract_lint.py` — tests the panel contract lint (referenced by: src/superclaude/cli/reflect/panel_lint.py:307; fixtures/panel_lint_legacy/ exists)
- `tests/cli/reflect/test_panel_engine.py` — pins the `--t2-engine panel` skill text (referenced by: src/superclaude/cli/reflect/panel_lint.py:307; src/superclaude/cli/review/panel.py and manifest.py exist)
- `tests/cli/reflect/test_preflight_phase_complete.py` — tests the unfinished-phase guard (referenced by: src/superclaude/cli/reflect/runner.py:383 `preflight`)
- `tests/cli/reflect/test_preview_matches_process.py` — checks the preview equals the real launch (referenced by: src/superclaude/cli/reflect/commands.py:54; src/superclaude/cli/pipeline/process.py exists)
- `tests/cli/reflect/test_promote_plumbing.py` — tests `--no-promote` prompt wiring (referenced by: src/superclaude/cli/reflect/runner.py:450)
- `tests/cli/reflect/test_remediation_route_table.py` — pins the single remediation route (referenced by: src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md and src/superclaude/commands/reflect.md, both exist)
- `tests/cli/reflect/test_remediation_source_template.py` — pins remediation templates across three skills (referenced by: src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md and the 4 other refs it reads, all exist)
- `tests/cli/reflect/test_reviewer_brief_constraints.py` — pins read-only reviewer text (referenced by: src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md and SKILL.md, both exist)
- `tests/cli/reflect/test_reviewer_finding_parity.py` — checks seeded defects are findable read-only (referenced by: .dev/eval-workspaces/sc-reflect/cases/uc2-surface-dynamic-dispatch/expected.yaml exists; target is in the `.dev/` area)
- `tests/cli/reflect/test_reviewer_isolation_gate.py` — tests the snapshot isolation gate (referenced by: src/superclaude/cli/reflect/runner.py:450; config.py:279)
- `tests/cli/reflect/test_reviewer_readonly_tools.py` — checks the reviewer agent's tool list (referenced by: src/superclaude/agents/reflect-reviewer.md and tests/cli/reflect/fixtures/reviewer-personas/reviewer-persona-no-tools.md, both exist)
- `tests/cli/reflect/test_reviewer_swarm_target_grounding.py` — tests the honest isolation label (referenced by: src/superclaude/cli/reflect/runner.py:450; config.py:279)
- `tests/cli/reflect/test_runner_e2e.py` — mocked end-to-end runner tests (referenced by: src/superclaude/cli/reflect/runner.py:450; tests/cli/reflect/conftest.py:17)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: I read the first 30 lines of all 50 files (two are empty `__init__.py`). Import targets were confirmed by definition grep or file existence, not by running the tests. No reference to `tests/cli/eval` or `tests/cli/reflect` in Makefile, `.github/workflows/*.yml` or `.pre-commit-config.yaml` (0 hits); collection is by pytest discovery only. `.dev/` was not grepped for history.

## Summary

- DELETE: 0 | REVIEW: 2 | KEEP: 48 | .gitignore: 0
