# Batch 41 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/pr_submit/test_pr_open_check.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_pre_pr_checks.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_rate_limit.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_reply_resolve.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_review_retrigger.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_run_log.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_set_draft_state.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_setup_questions_resolution.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_severity_router.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_silence.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_skill_parse.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_static_grep.py` - imported by tests/pr_submit/test_pr_open_check.py:18; pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_timeout.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_troubleshoot_seed.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_validated_not_verified.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_validation_gate.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_worktree_binding.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_worktree_protocol.py` - pytest-discovered: pyproject.toml:103
- `tests/pr_submit/test_worktree_scripts.py` - pytest-discovered: pyproject.toml:103
- `tests/recommend/__init__.py` - empty package marker (not opened), named at tests/recommend/conftest.py:3
- `tests/recommend/conftest.py` - auto-loaded by pytest (pyproject.toml:103); its fixture is used at tests/recommend/test_telemetry.py:18
- `tests/recommend/test_best_model.py` - pytest-discovered: pyproject.toml:103
- `tests/recommend/test_cache.py` - pytest-discovered: pyproject.toml:103
- `tests/recommend/test_cli_registration.py` - pytest-discovered: pyproject.toml:103
- `tests/recommend/test_dispatch.py` - pytest-discovered: pyproject.toml:103
- `tests/recommend/test_eval_pipeline.py` - pytest-discovered: pyproject.toml:103
- `tests/recommend/test_plugin_eval.py` - pytest-discovered: pyproject.toml:103
- `tests/recommend/test_routing_refresh.py` - pytest-discovered: pyproject.toml:103
- `tests/recommend/test_start_rule_scenarios.py` - pytest-discovered: pyproject.toml:103
- `tests/recommend/test_telemetry.py` - pytest-discovered: pyproject.toml:103
- `tests/release_prep/__init__.py` - empty package marker (not opened); makes the import at tests/release_prep/test_check.py:5 a package import
- `tests/release_prep/conftest.py` - imported at tests/release_prep/test_check.py:5
- `tests/release_prep/test_check.py` - imported at tests/release_prep/test_docs_sync.py:19
- `tests/release_prep/test_docs_sync.py` - imported at tests/skills/test_release_prep_runs_post_release.py:13
- `tests/release_prep/test_no_rerun.py` - pytest-discovered: pyproject.toml:103
- `tests/release_prep/test_nul_decode.py` - pytest-discovered: pyproject.toml:103
- `tests/release_prep/test_parity.py` - pytest-discovered: pyproject.toml:103
- `tests/release_prep/test_proof_selectors.py` - pytest-discovered: pyproject.toml:103
- `tests/release_prep/test_propose.py` - imported at tests/release_prep/test_docs_sync.py:20
- `tests/release_prep/test_script_rules.py` - imported at tests/release_prep/test_docs_sync.py:21
- `tests/review/decide/eval/fixtures/runner_fakes.py` - imported at tests/review/decide/eval/test_case_view.py:26 (the index wrongly shows zero referrers)
- `tests/review/decide/eval/fixtures/synthetic_study.py` - imported at tests/review/decide/eval/fixtures/runner_fakes.py:22
- `tests/review/decide/eval/test_calls.py` - pytest-discovered: pyproject.toml:103
- `tests/review/decide/eval/test_case_audit.py` - pytest-discovered: pyproject.toml:103
- `tests/review/decide/eval/test_case_view.py` - pytest-discovered: pyproject.toml:103 (nothing else mentions it)
- `tests/review/decide/eval/test_cases.py` - imported at tests/review/decide/eval/test_case_audit.py:30
- `tests/review/decide/eval/test_cli_modes.py` - pytest-discovered: pyproject.toml:103
- `tests/review/decide/eval/test_evidence.py` - pytest-discovered: pyproject.toml:103
- `tests/review/decide/eval/test_freeze.py` - pytest-discovered: pyproject.toml:103
- `tests/review/decide/eval/test_harvest.py` - pytest-discovered: pyproject.toml:103

## Add to .gitignore
- none

## Remaining / Not Audited
- none (only the first 22-30 lines of each non-empty file were read; no tests were run)

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
