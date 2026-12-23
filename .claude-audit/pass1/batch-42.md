# Batch 42 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/review/decide/eval/test_judge.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2436
- `tests/review/decide/eval/test_leak.py` — pytest-discovered (pyproject.toml:103); imported by tests/review/decide/eval/test_case_audit.py:39
- `tests/review/decide/eval/test_probes.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2444
- `tests/review/decide/eval/test_proxy.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2448
- `tests/review/decide/eval/test_report.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2452
- `tests/review/decide/eval/test_runner.py` — pytest-discovered (pyproject.toml:103); imported by tests/review/decide/eval/test_case_view.py:27
- `tests/review/decide/eval/test_runner_judge.py` — pytest-discovered (pyproject.toml:103); imported by tests/review/decide/eval/test_case_view.py:28
- `tests/review/decide/eval/test_score.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2464
- `tests/review/decide/eval/test_score_guards.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2468
- `tests/review/decide/eval/test_stats.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2472
- `tests/review/decide/test_contract.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2476
- `tests/review/decide/test_eval_templates.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2480
- `tests/review/decide/test_finalize.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2484
- `tests/review/decide/test_intake.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2488
- `tests/review/decide/test_layers.py` — pytest-discovered (pyproject.toml:103); imported by tests/review/decide/eval/test_case_audit.py:31
- `tests/review/review_panel_golden.py` — shared helper imported by tests/review/test_review_panel_exclusion.py:14
- `tests/review/test_reflect_cluster_pairs.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2496
- `tests/review/test_reflect_consumer_inventory.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2500
- `tests/review/test_reflect_stage0a_replay.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2504
- `tests/review/test_review_card_convert.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2508
- `tests/review/test_review_cli.py` — pytest-discovered (pyproject.toml:103); imported by tests/review/test_review_cluster.py:15
- `tests/review/test_review_cluster.py` — pytest-discovered (pyproject.toml:103); cited by src/superclaude/cli/review/findings_v2.py:54
- `tests/review/test_review_cluster_cmd.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2520
- `tests/review/test_review_cross_caller.py` — pytest-discovered (pyproject.toml:103); docs/reference/review-panel-callers.md:5
- `tests/review/test_review_default_template.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2528
- `tests/review/test_review_findings.py` — pytest-discovered (pyproject.toml:103); imported by tests/review/test_review_findings_v2.py:9
- `tests/review/test_review_findings_v2.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2536
- `tests/review/test_review_fixcheck.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2540
- `tests/review/test_review_ledger.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2544
- `tests/review/test_review_loop_end_to_end.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2548
- `tests/review/test_review_manifest.py` — pytest-discovered (pyproject.toml:103); docs/testing/v6.4.0/user/D14-review-cli.md:581
- `tests/review/test_review_panel.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2556
- `tests/review/test_review_panel_exclusion.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2560
- `tests/review/test_review_panel_live7.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2564
- `tests/review/test_review_panel_reflect_profile.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2568
- `tests/review/test_review_reflect_templates.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2572
- `tests/review/test_review_rules_text.py` — pytest-discovered (pyproject.toml:103); cited by tests/review/test_review_findings_v2.py:16
- `tests/review/test_review_safety_cmd.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2580
- `tests/review/test_review_safety_route.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2584
- `tests/review/test_review_stoprule_roundtrip.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2588
- `tests/review/test_review_telemetry.py` — pytest-discovered (pyproject.toml:103); docs/testing/v6.4.0/user/D14-review-cli.md:580
- `tests/review/test_review_verify_citations.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2596
- `tests/run_ledger/__init__.py` — empty package marker behind `tests.run_ledger.*` imports at tests/run_ledger/test_cli.py:15
- `tests/run_ledger/conftest.py` — auto-loaded by pytest; its process-blocking guard is cited at tests/run_ledger/test_hook.py:3
- `tests/run_ledger/test_build.py` — pytest-discovered (pyproject.toml:103); imported by tests/run_ledger/test_cli.py:15
- `tests/run_ledger/test_cli.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2604
- `tests/run_ledger/test_hook.py` — pytest-discovered (pyproject.toml:103); docs/testing/release/G16-guard-hooks.md:146
- `tests/run_ledger/test_imports.py` — pytest-discovered (pyproject.toml:103); cited by src/superclaude/cli/sweep/ledger.py:279
- `tests/run_ledger/test_recent.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2616
- `tests/run_ledger/test_rules.py` — pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:2620

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
