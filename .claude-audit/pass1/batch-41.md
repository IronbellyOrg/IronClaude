# Batch 41 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/paid/test_budget.py` — free tests of the paid suite's budget counter and two switches (pytest discovery `tests/**/test_*.py`; target exists: `tests/paid/budget.py`, imported at tests/paid/test_budget.py:12)
- `tests/paid/test_gate_canary.py` — zero-cost check that the `paid_real` gate opens only with both switches (pytest discovery; marker at pyproject.toml:143, gate at tests/conftest.py:117)
- `tests/paid/test_harness.py` — free tests of the paid suite's harness, overlay and timing helpers (pytest discovery; targets exist: `tests/paid/harness.py`, `overlay.py`, `timing.py`)
- `tests/paid/test_terminal_asks_real.py` — seven paid cases for terminal ask relay (pytest discovery; targets `src/superclaude/cli/asks/relay.py`, `store.py` exist). Docstring cites a `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/...` file that Glob under `.dev/tasks` did not find
- `tests/paid/timing.py` — helper that reads delivery times from transcripts, not a test (referenced by: tests/paid/test_harness.py:16)
- `tests/pipeline/__init__.py` — empty package marker (loaded by convention; package `tests.pipeline`)
- `tests/pipeline/conftest.py` — shared fixtures `tmp_dir`, `make_file` (loaded by pytest convention; `make_file` used in tests/pipeline/test_gates.py:30)
- `tests/pipeline/test_behavioral.py` — tests `is_behavioral` (pytest discovery; target: src/superclaude/cli/pipeline/deliverables.py:100)
- `tests/pipeline/test_combined_m2_pass.py` — tests the combined invariant and failure-mode pass (pytest discovery; target: src/superclaude/cli/pipeline/combined_m2_pass.py:64)
- `tests/pipeline/test_conflict_detector.py` — tests the conflict detector (pytest discovery; target module `src/superclaude/cli/pipeline/conflict_detector.py` exists)
- `tests/pipeline/test_conflict_review.py` — tests file-overlap detection (pytest discovery; target module `src/superclaude/cli/pipeline/conflict_review.py` exists)
- `tests/pipeline/test_contract_extractor.py` — tests the implicit contract extractor (pytest discovery; target module `src/superclaude/cli/pipeline/contract_extractor.py` exists)
- `tests/pipeline/test_dataflow_graph.py` — tests the data flow graph builder (pytest discovery; target module `src/superclaude/cli/pipeline/dataflow_graph.py` exists)
- `tests/pipeline/test_dataflow_pass.py` — tests the data flow tracing pass (pytest discovery; target: src/superclaude/cli/pipeline/dataflow_pass.py:150)
- `tests/pipeline/test_decompose.py` — tests `decompose_deliverables` (pytest discovery; target: src/superclaude/cli/pipeline/deliverables.py:146)
- `tests/pipeline/test_deliverable.py` — tests `Deliverable` and `DeliverableKind` (pytest discovery; target module `src/superclaude/cli/pipeline/models.py` exists)
- `tests/pipeline/test_diagnostic_chain.py` — tests the failure analysis chain (pytest discovery; target: src/superclaude/cli/pipeline/diagnostic_chain.py:161)
- `tests/pipeline/test_executor.py` — tests sequential pipeline execution, retry and halt (pytest discovery; target: src/superclaude/cli/pipeline/executor.py:63)
- `tests/pipeline/test_fmea_classifier.py` — tests the failure mode classifier (pytest discovery; target module `src/superclaude/cli/pipeline/fmea_classifier.py` exists)
- `tests/pipeline/test_fmea_domains.py` — tests the input domain enumerator (pytest discovery; target module `src/superclaude/cli/pipeline/fmea_domains.py` exists)
- `tests/pipeline/test_fmea_promotion.py` — tests failure mode promotion (pytest discovery; target module `src/superclaude/cli/pipeline/fmea_promotion.py` exists)
- `tests/pipeline/test_full_flow.py` — four-scenario integration test of the pipeline (pytest discovery; targets: conflict_review.py, src/superclaude/cli/pipeline/diagnostic_chain.py:161)
- `tests/pipeline/test_gate_performance.py` — speed benchmark of `gate_passed` on 100KB output (pytest discovery; target: src/superclaude/cli/pipeline/gates.py:23)
- `tests/pipeline/test_gates.py` — tests the four gate tiers (pytest discovery; target: src/superclaude/cli/pipeline/gates.py:23)
- `tests/pipeline/test_guard_analyzer.py` — tests the guard and sentinel analyzer (pytest discovery; target module `src/superclaude/cli/pipeline/guard_analyzer.py` exists)
- `tests/pipeline/test_guard_pass.py` — integration tests of the guard analysis pass (pytest discovery; target: src/superclaude/cli/pipeline/guard_pass.py:51)
- `tests/pipeline/test_guard_resolution.py` — tests guard resolution and its release gate rule (pytest discovery; target module `src/superclaude/cli/pipeline/guard_resolution.py` exists)
- `tests/pipeline/test_integration_decompose.py` — integration tests of decomposition (pytest discovery; target: src/superclaude/cli/pipeline/deliverables.py:146). Same target as `test_decompose.py`, different scenarios
- `tests/pipeline/test_invariant_pass.py` — tests the invariant registry pass (pytest discovery; target module `src/superclaude/cli/pipeline/invariant_pass.py` exists)
- `tests/pipeline/test_invariants.py` — tests `InvariantEntry` and predicate grammar (pytest discovery; target module `src/superclaude/cli/pipeline/invariants.py` exists)
- `tests/pipeline/test_models.py` — tests pipeline dataclasses (pytest discovery; target module `src/superclaude/cli/pipeline/models.py` exists)
- `tests/pipeline/test_mutation_inventory.py` — tests the mutation inventory generator (pytest discovery; target module `src/superclaude/cli/pipeline/mutation_inventory.py` exists)
- `tests/pipeline/test_parallel.py` — tests parallel steps, cancellation and timeout (pytest discovery; target: src/superclaude/cli/pipeline/executor.py:63)
- `tests/pipeline/test_process.py` — tests `ClaudeProcess` command building (pytest discovery; target: src/superclaude/cli/pipeline/process.py:72)
- `tests/pipeline/test_process_hooks.py` — tests `ClaudeProcess` lifecycle hooks (pytest discovery; target: src/superclaude/cli/pipeline/process.py:72)
- `tests/pipeline/test_process_stdin.py` — tests `ClaudeProcess` stdin transport (pytest discovery; targets: src/superclaude/cli/pipeline/process.py:24 and :61). Docstring cites `.dev/architectural/...RECONCILED_DESIGN.md`; that folder does not exist
- `tests/pipeline/test_release_gate_validation.py` — tests the silent-corruption release gate rule (pytest discovery; target: src/superclaude/cli/pipeline/combined_m2_pass.py:64)
- `tests/pipeline/test_state_detector.py` — tests the state variable detector (pytest discovery; target module `src/superclaude/cli/pipeline/state_detector.py` exists)
- `tests/pipeline/test_thread_safety.py` — thread safety tests of the trailing gate (pytest discovery; target: src/superclaude/cli/pipeline/trailing_gate.py:93)
- `tests/pipeline/test_trailing_gate.py` — tests the trailing gate runner, queue and log (pytest discovery; target: src/superclaude/cli/pipeline/trailing_gate.py:93)
- `tests/pipeline/test_verification_emitter.py` — tests the verification deliverable emitter (pytest discovery; target module `src/superclaude/cli/pipeline/verification_emitter.py` exists)
- `tests/pr_submit/__init__.py` — empty package marker (referenced by: tests/pr_submit/test_conflict_e2e.py:61, which imports `tests.pr_submit.test_conflict_scripts`)
- `tests/pr_submit/conftest.py` — shared fixtures `load_fixture`, `mock_gh` and others (loaded by pytest convention; `load_fixture` used in tests/pr_submit/test_ci_classify.py:23)
- `tests/pr_submit/test_auggie_fallback.py` — tests the oversized pull request review fallback (pytest discovery; target: src/superclaude/pr_submit/fsm.py:1073)
- `tests/pr_submit/test_augment_review_remediation.py` — regression tests for Augment findings on pull request 174 (pytest discovery; targets: src/superclaude/pr_submit/__init__.py:27, fsm.py:1206, `recovery.py`)
- `tests/pr_submit/test_autonomy_gates.py` — tests the three autonomy levels of `--monitor` (pytest discovery; targets: src/superclaude/pr_submit/fsm.py:55 and :875)
- `tests/pr_submit/test_ci_classify.py` — tests CI check classification (pytest discovery; target module `src/superclaude/pr_submit/ci.py` exists; fixture `tests/pr_submit/fixtures/checks-pending.json` exists)
- `tests/pr_submit/test_codex_reviews.py` — tests Codex review thread handling (pytest discovery; target: src/superclaude/pr_submit/__init__.py:116; fixture `fixtures/codex-clean-pr334.json` exists)
- `tests/pr_submit/test_codex_security_review.py` — tests the Codex security review marker reader (pytest discovery; target: src/superclaude/pr_submit/__init__.py:119)
- `tests/pr_submit/test_conflict_e2e.py` — end-to-end merge conflict scenarios with real git in a temp folder (pytest discovery; targets `src/superclaude/pr_submit/conflicts.py`, `tests/pr_submit/test_conflict_scripts.py` exist)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

Method note: the first 30 lines of all 50 files were read (two are empty `__init__.py` files). Import targets were checked by file existence and, for the main function or class, by a definition grep; not every imported name was checked. Wiring check: grep `Callable|_(REGISTRY|DISPATCH|HANDLERS|ROUTER|BUILDERS)\s*[:=]` over `tests/paid`, `tests/pipeline` and the batch's `tests/pr_submit` files gave 0 hits in batch files (the 5 hits are in `tests/paid/harness.py`, which is not in this batch). No test was run.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
