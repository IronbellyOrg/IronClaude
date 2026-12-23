# Batch 39 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/observe/test_styled_capture.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1912
- `tests/observe/test_sweep_dir_worktree.py` — pytest discovery (pyproject.toml:103); tests observer's sweep-folder lookup from linked worktrees
- `tests/observe/test_sweep_group_render.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1916
- `tests/observe/test_sweep_items.py` — tests/observe/test_sweep_group_render.py:22
- `tests/observe/test_sweep_join.py` — tests/observe/test_sweep_group_render.py:23
- `tests/observe/test_sweep_labels.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1928
- `tests/observe/test_sweepfile.py` — tests/observe/test_progress_read.py:21
- `tests/observe/test_terminal.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1936
- `tests/observe/test_theme.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1940
- `tests/observe/test_view.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1944
- `tests/org_rulesets/__init__.py` — empty package marker for discovered test folder (pyproject.toml:103); affects pytest module names
- `tests/org_rulesets/conftest.py` — loaded automatically by pytest (pyproject.toml:103); supplies `orr` fixture used at tests/org_rulesets/test_render.py:19
- `tests/org_rulesets/test_apply.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1948
- `tests/org_rulesets/test_checks.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1952
- `tests/org_rulesets/test_cli.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1956
- `tests/org_rulesets/test_page.py` — tests/ci_support/timings.json:1960; private-name check skips here because its untracked input file is absent
- `tests/org_rulesets/test_render.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1964
- `tests/org_rulesets/test_runner.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1968
- `tests/paid/__init__.py` — package imported at tests/paid/test_harness.py:16
- `tests/paid/budget.py` — imported at tests/paid/harness.py:44 and tests/conftest.py:15
- `tests/paid/harness.py` — imported at tests/paid/test_harness.py:17
- `tests/paid/overlay.py` — imported at tests/paid/harness.py:43
- `tests/paid/test_budget.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1972
- `tests/paid/test_gate_canary.py` — pytest discovery (pyproject.toml:103); docs/developer-guide/paid-tests.md:17
- `tests/paid/test_harness.py` — pytest discovery (pyproject.toml:103); tests/paid/harness.py:6
- `tests/paid/test_terminal_asks_real.py` — pytest discovery (pyproject.toml:103); tests/paid/harness.py:3; opt-in paid suite
- `tests/paid/timing.py` — imported at tests/paid/harness.py:43
- `tests/pipeline/__init__.py` — empty package marker for discovered test folder (pyproject.toml:103); affects pytest module names
- `tests/pipeline/conftest.py` — loaded automatically by pytest; `make_file` used at tests/pipeline/test_gates.py:30 (`tmp_dir` appears unused)
- `tests/pipeline/test_behavioral.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1988
- `tests/pipeline/test_combined_m2_pass.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1992
- `tests/pipeline/test_conflict_detector.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:1996
- `tests/pipeline/test_conflict_review.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2000
- `tests/pipeline/test_contract_extractor.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2004
- `tests/pipeline/test_dataflow_graph.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2008
- `tests/pipeline/test_dataflow_pass.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2012
- `tests/pipeline/test_decompose.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2016
- `tests/pipeline/test_deliverable.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2020
- `tests/pipeline/test_diagnostic_chain.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2024
- `tests/pipeline/test_executor.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2028
- `tests/pipeline/test_fmea_classifier.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2032
- `tests/pipeline/test_fmea_domains.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2036
- `tests/pipeline/test_fmea_promotion.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2040
- `tests/pipeline/test_full_flow.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2044
- `tests/pipeline/test_gate_performance.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2048
- `tests/pipeline/test_gates.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2052
- `tests/pipeline/test_guard_analyzer.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2056
- `tests/pipeline/test_guard_pass.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2060
- `tests/pipeline/test_guard_resolution.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2064
- `tests/pipeline/test_integration_decompose.py` — pytest discovery (pyproject.toml:103); tests/ci_support/timings.json:2068

## Add to .gitignore
- none

## Remaining / Not Audited
- none (only the opening lines of each file were read and no tests were run; the two empty package markers were not opened)

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
