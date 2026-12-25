# Batch 44 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/skills/api_error_coordinator_sim.py` — [wiring] Test helper (simulated coordinator, issue 901) with `on_sweep: Callable[...] | None = None` at line 712. It is in use (imported by tests/skills/test_api_error_recovery_run.py:29 and test_api_error_detection_run.py:22); only the wiring path needs Pass 2.

## Keep (verified legitimate)

- `tests/review/decide/test_preflight.py` — tests `review decide preflight` (pytest discovery `tests/**/test_*.py`; target src/superclaude/cli/review/decide/pipeline/preflight.py exists)
- `tests/review/decide/test_quick_pipeline.py` — tests `review decide quick-run` (pytest discovery; target src/superclaude/cli/review/decide/pipeline/quick.py exists)
- `tests/review/decide/test_run.py` — tests Decide run assembly (pytest discovery; referenced by: tests/skills/test_decide_pipeline_suite.py:52; target decide/pipeline/run.py exists)
- `tests/review/decide/test_shadow_tally.py` — tests the weekly side-by-side tally (pytest discovery; target src/superclaude/cli/review/decide/invoke/shadow.py exists)
- `tests/review/decide/test_subcommand_registry.py` — tests the `review decide` subcommand list (pytest discovery; target src/superclaude/cli/review/decide/commands.py:119 `_NEW_COMMANDS`)
- `tests/review/decide/test_switched_off.py` — tests that only `v0` runs (pytest discovery; target src/superclaude/cli/review/decide/contract.py:65 `NOT_READY`)
- `tests/review/review_panel_golden.py` — shared loader for golden panel tests (referenced by: tests/review/test_review_panel_exclusion.py:15, tests/review/test_review_panel_reflect_profile.py:17)
- `tests/review/test_decide_panels.py` — pins Decide panels to golden-resolution.json (pytest discovery; src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json exists)
- `tests/review/test_decide_seat_files.py` — checks a seat agent file exists per Decide model (pytest discovery; target src/superclaude/cli/review/panel.py and src/superclaude/agents exist)
- `tests/review/test_grader_evaluation.py` — tests the grader evaluation study, issue 1438 (pytest discovery; target src/superclaude/cli/review/grader_eval/ exists)
- `tests/review/test_reflect_cluster_pairs.py` — tests scripts/reflect_cluster_pairs.py (pytest discovery; script exists). Note: the sheet test at line 505 always skips, because the `.dev/tasks/to-do/TASK-WF-implementStages0-20261111-202912` CSV was not found under `.dev/tasks`.
- `tests/review/test_reflect_consumer_inventory.py` — tests scripts/reflect_consumer_inventory.py (pytest discovery; script exists)
- `tests/review/test_reflect_stage0a_replay.py` — tests scripts/reflect_stage0a_replay.py (pytest discovery; script exists)
- `tests/review/test_review_card_convert.py` — tests the reflect card converter (pytest discovery; target src/superclaude/cli/review/card_convert.py:333)
- `tests/review/test_review_cli.py` — tests the `superclaude review` command surface (pytest discovery; referenced by: tests/review/test_review_cluster.py:15)
- `tests/review/test_review_cluster.py` — tests path-aware clustering (pytest discovery; target src/superclaude/cli/review/cluster.py exists)
- `tests/review/test_review_cluster_cmd.py` — tests `review cluster` command (pytest discovery; target src/superclaude/cli/review/cluster_cmd.py exists)
- `tests/review/test_review_cross_caller.py` — checks spec-panel and reflect share one review kernel (pytest discovery; referenced by: tests/review/test_review_panel_reflect_profile.py:18)
- `tests/review/test_review_default_template.py` — tests the default-panel pointer file (pytest discovery; target src/superclaude/cli/review/panel.py exists)
- `tests/review/test_review_findings.py` — tests findings-v1 parsing (pytest discovery; referenced by: tests/review/test_review_findings_v2.py:9)
- `tests/review/test_review_findings_v2.py` — tests findings-v2 checker (pytest discovery; target src/superclaude/cli/review/findings_v2.py exists)
- `tests/review/test_review_fixcheck.py` — tests `review fixcheck` (pytest discovery; target src/superclaude/cli/review/fixcheck.py exists)
- `tests/review/test_review_grader.py` — tests grader verdict aggregation (pytest discovery; target src/superclaude/cli/review/panel_cmd.py:260 `aggregate_cmd`)
- `tests/review/test_review_ledger.py` — tests the typed finding ledger (pytest discovery; target src/superclaude/cli/review/ledger.py exists)
- `tests/review/test_review_loop_end_to_end.py` — runs one full review loop through the real commands (pytest discovery; uses tests/review/fixtures/seeded.md, which exists)
- `tests/review/test_review_manifest.py` — tests the panel run manifest (pytest discovery; referenced by: tests/skills/test_decide_pipeline_suite.py:39)
- `tests/review/test_review_panel.py` — tests panel templates and tier resolution (pytest discovery; target src/superclaude/cli/review/panel.py exists)
- `tests/review/test_review_panel_exclusion.py` — tests hard exclusion in panel resolution (pytest discovery; fixture tests/review/fixtures/review-tiers.frozen-1.0.0.json exists)
- `tests/review/test_review_panel_live7.py` — tests the 7-reviewer `live7` panel (pytest discovery; target src/superclaude/cli/review/panel.py exists)
- `tests/review/test_review_panel_reflect_profile.py` — tests class map and reflect profile (pytest discovery; fixture tests/review/fixtures/panel-golden-packaged-tiers.json exists)
- `tests/review/test_review_reflect_templates.py` — tests the packaged reflect panel templates (pytest discovery; target src/superclaude/cli/review/panel.py:430 `packaged_panel`)
- `tests/review/test_review_rules_text.py` — pins text of the review-loop rules file (pytest discovery; src/superclaude/rules/prompts/document_review_loop_prompts.md exists)
- `tests/review/test_review_safety_cmd.py` — tests `review safety-scan` (pytest discovery; target src/superclaude/cli/review/safety_cmd.py exists)
- `tests/review/test_review_safety_route.py` — tests the safety scan module (pytest discovery; target src/superclaude/cli/review/safety_route.py:19 `VOCABULARY`)
- `tests/review/test_review_stoprule_roundtrip.py` — tests stoprule report to ledger mapping (pytest discovery; fixture tests/review/fixtures/stoprule_roundtrip/scaffold-prior-review2-finals.json exists)
- `tests/review/test_review_telemetry.py` — tests review telemetry records (pytest discovery; target src/superclaude/cli/review/telemetry.py exists)
- `tests/review/test_review_verify_citations.py` — tests `review verify-citations` (pytest discovery; target src/superclaude/cli/review/verify_cmd.py exists)
- `tests/run_ledger/__init__.py` — empty package marker, loaded by convention (needed by: tests/run_ledger/test_cli.py:15 `from tests.run_ledger.test_build import`)
- `tests/run_ledger/conftest.py` — fixture that blocks process starts, loaded by pytest convention (conftest.py)
- `tests/run_ledger/test_build.py` — tests `build_ledger` with a fake Orca runner (pytest discovery; referenced by: tests/run_ledger/test_cli.py:15, tests/run_ledger/test_dating.py:15)
- `tests/run_ledger/test_cli.py` — tests `superclaude sweep ledger` (pytest discovery; target src/superclaude/cli/sweep/commands.py exists)
- `tests/run_ledger/test_dating.py` — tests dating a Run with no time, issue 1699 (pytest discovery; fixture tests/sweep/fixtures/live-worker-list-concise.json exists)
- `tests/run_ledger/test_hook.py` — tests the run-ledger hook script (pytest discovery; target src/superclaude/hooks/scripts/run-ledger-record.sh exists)
- `tests/run_ledger/test_imports.py` — checks which names ledger.py imports from probes (pytest discovery; targets src/superclaude/cli/sweep/ledger.py and probes.py exist)
- `tests/run_ledger/test_recent.py` — tests the 7-day cutoff (pytest discovery; target src/superclaude/cli/sweep/ledger.py:113 `entry_recent`)
- `tests/run_ledger/test_rules.py` — tests the ledger inclusion rules (pytest discovery; target src/superclaude/cli/sweep/ledger.py exists)
- `tests/run_ledger/test_store.py` — tests the ledger file store (pytest discovery; referenced by: tests/run_ledger/test_cli.py:16)
- `tests/skills/__init__.py` — empty package marker, loaded by convention (needed by: tests/skills/test_api_error_recovery_run.py:29 `from tests.skills import`)
- `tests/skills/api_error_fake_worker.py` — stand-in worker and fake gateway for the issue 901 tests (referenced by: tests/skills/test_api_error_recovery_run.py:30)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

Method note: I read the first 30 to 40 lines of all 50 files. For each test file I checked that its import target or script exists, not that the test passes (no test was run). The reference search for the three helper modules covered `src`, `tests`, `docs`, `scripts`, `plugins`, `Makefile`, `pyproject.toml` and `.github`. The search for the batch folders' paths in `Makefile`, `.github`, `.pre-commit-config.yaml`, `pyproject.toml` and `scripts` found 0 matches, so nothing runs these folders other than pytest's `testpaths = ["tests"]` (pyproject.toml:103).

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
