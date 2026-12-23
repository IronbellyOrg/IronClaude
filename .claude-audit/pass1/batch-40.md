# Batch 40 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/pipeline/test_invariant_pass.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2072
- `tests/pipeline/test_invariants.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2076
- `tests/pipeline/test_models.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2080
- `tests/pipeline/test_mutation_inventory.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2084
- `tests/pipeline/test_parallel.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2088
- `tests/pipeline/test_process.py` — pytest-discovered: pyproject.toml:103; tests/pipeline/test_process_stdin.py:3
- `tests/pipeline/test_process_hooks.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2096
- `tests/pipeline/test_process_stdin.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2100
- `tests/pipeline/test_release_gate_validation.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2104
- `tests/pipeline/test_state_detector.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2108
- `tests/pipeline/test_thread_safety.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2112
- `tests/pipeline/test_trailing_gate.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2116
- `tests/pipeline/test_verification_emitter.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2120
- `tests/pr_submit/__init__.py` — empty package marker; needed by `tests.pr_submit` imports: tests/pr_submit/test_cosmos_protocol.py:16
- `tests/pr_submit/conftest.py` — pytest auto-loads it under pyproject.toml:103; described at tests/pr_submit/test_gate_helper_coverage.py:3
- `tests/pr_submit/test_auggie_fallback.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2124
- `tests/pr_submit/test_augment_review_remediation.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2128
- `tests/pr_submit/test_autonomy_gates.py` — pytest-discovered: pyproject.toml:103; tests/pr_submit/test_planted_instruction.py:4
- `tests/pr_submit/test_ci_classify.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2136
- `tests/pr_submit/test_codex_reviews.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2140
- `tests/pr_submit/test_codex_security_review.py` — pytest-discovered: pyproject.toml:103; tests/pr_submit/test_merge_guard_scenarios.py:41
- `tests/pr_submit/test_conflict_e2e.py` — pytest-discovered: pyproject.toml:103; docs/designs/issue-watcher.md:830
- `tests/pr_submit/test_conflict_scripts.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2152
- `tests/pr_submit/test_conflict_sync_protocol.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2156
- `tests/pr_submit/test_conflicts_core.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2160
- `tests/pr_submit/test_contract_setup_diagnosis.py` — pytest-discovered: pyproject.toml:103; tests/cli/reflect/test_contract_status_cli.py:180
- `tests/pr_submit/test_contract_setup_evidence.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2168
- `tests/pr_submit/test_contract_setup_pr_submit_integration.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2172
- `tests/pr_submit/test_contract_setup_questions.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2176
- `tests/pr_submit/test_contract_setup_validation.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2180
- `tests/pr_submit/test_contract_setup_writer.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2184
- `tests/pr_submit/test_cosmos_poll.py` — imported by tests/pr_submit/test_cosmos_protocol.py:16; pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_cosmos_protocol.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2192
- `tests/pr_submit/test_cosmos_review.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2196
- `tests/pr_submit/test_crash_recovery.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2200
- `tests/pr_submit/test_detection_contract.py` — pytest-discovered: pyproject.toml:103; tests/pr_submit/test_contract_setup_diagnosis.py:19
- `tests/pr_submit/test_edge_cases.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2208
- `tests/pr_submit/test_finding_verify.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2212
- `tests/pr_submit/test_gate_helper_coverage.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2216
- `tests/pr_submit/test_gate_helper_differentials.py` — pytest-discovered: pyproject.toml:103; tests/pr_submit/conftest.py:98
- `tests/pr_submit/test_idempotency.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2224
- `tests/pr_submit/test_late_inline_comment.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2228
- `tests/pr_submit/test_loop_guard.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2232
- `tests/pr_submit/test_marker_malformed.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2236
- `tests/pr_submit/test_merge_guard.py` — pytest-discovered: pyproject.toml:103; tests/pr_submit/test_autonomy_gates.py:229
- `tests/pr_submit/test_merge_guard_protocol.py` — pytest-discovered: pyproject.toml:103; docs/developer-guide/pr-submit-merge-guard.md:3
- `tests/pr_submit/test_merge_guard_scenarios.py` — pytest-discovered: pyproject.toml:103; docs/testing/release/G06-pr-git-closeout.md:387
- `tests/pr_submit/test_monitor_arm.py` — pytest-discovered: pyproject.toml:103; tests/pr_submit/test_contract_setup_pr_submit_integration.py:10
- `tests/pr_submit/test_open_bot_threads.py` — pytest-discovered: pyproject.toml:103; tests/ci_support/timings.json:2256
- `tests/pr_submit/test_planted_instruction.py` — pytest-discovered: pyproject.toml:103; tests/skills/test_release_testing_step_files.py:98

## Add to .gitignore
- none

## Remaining / Not Audited
- none. Limits: read only file openings, ran no tests; most cited line numbers come from the batch index, not rechecked.

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
