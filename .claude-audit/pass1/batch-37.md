# Batch 37 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/estimate/test_raw_manifest.py` — test of the committed raw-data manifest; target `.dev/estimation/dataset/4af79006e845/raw-manifest.json` exists; one test skips when raw data is absent (pytest discovery; referenced by: tests/ci_support/timings.json:1444)
- `tests/estimate/test_rebuild.py` — tests `estimate rebuild`; imports `superclaude.cli.estimate.rebuild`, which exists (pytest discovery, tests/**/test_*.py)
- `tests/estimate/test_record_time.py` — tests the working-time record; imports `superclaude.cli.estimate.record_time`, which exists (pytest discovery)
- `tests/estimate/test_records.py` — tests `superclaude.cli.estimate.records`, which exists; also supplies helpers (referenced by: tests/estimate/test_rebuild.py:16)
- `tests/estimate/test_survey.py` — tests `superclaude.cli.estimate.survey`, which exists (pytest discovery)
- `tests/estimate/test_table.py` — tests `superclaude.cli.estimate.table` and `build_dataset`, both exist (pytest discovery)
- `tests/estimate/test_transcripts.py` — tests `superclaude.cli.estimate.transcripts`, which exists; supplies helpers (referenced by: tests/estimate/test_rebuild.py:17)
- `tests/estimate/test_visibility.py` — tests `superclaude.cli.estimate.visibility`, which exists (pytest discovery)
- `tests/evidence/__init__.py` — empty package marker, loaded by convention; needed for the relative imports (referenced by: tests/evidence/test_check.py:12)
- `tests/evidence/cli_repo.py` — shared temporary-repository helper and `repo` fixture (referenced by: tests/evidence/test_check.py:12, tests/evidence/conftest.py:18)
- `tests/evidence/conftest.py` — pytest conftest with the `capture` fixture, loaded by convention (referenced by: tests/evidence/test_summarize_inputs.py:9)
- `tests/evidence/test_capture.py` — tests `superclaude evidence capture`; `superclaude.cli.evidence.cli` exists (pytest discovery)
- `tests/evidence/test_check.py` — tests `superclaude evidence check`; policy file `vcs_evidence.py` exists (pytest discovery)
- `tests/evidence/test_ci_evidence_guard.py` — tests the `evidence-guard` job of `.github/workflows/test.yml`; `superclaude.cli.branch_roles` exists (pytest discovery)
- `tests/evidence/test_gitignore_evidence.py` — tests the `.gitignore` rules for `.dev/evidence/` and `.dev/tasks/` (pytest discovery)
- `tests/evidence/test_precommit_hook.py` — tests `scripts/precommit_dev_evidence_guard.sh`, which exists (pytest discovery)
- `tests/evidence/test_redaction.py` — tests `superclaude.cli.evidence.secrets`, which exists (pytest discovery)
- `tests/evidence/test_spool.py` — tests `superclaude.cli.evidence.spool`, which exists (pytest discovery)
- `tests/evidence/test_summarize_command.py` — tests the command summary of `superclaude.cli.evidence.summarize`, which exists (pytest discovery)
- `tests/evidence/test_summarize_diff.py` — tests the diff summary through the `capture` fixture (tests/evidence/conftest.py:121; pytest discovery)
- `tests/evidence/test_summarize_inputs.py` — tests every summary kind on awkward input; uses `blocks` (tests/evidence/conftest.py:46; pytest discovery)
- `tests/evidence/test_summarize_lint.py` — tests the lint summary through the `capture` fixture (tests/evidence/conftest.py:121; pytest discovery)
- `tests/evidence/test_summarize_never_pass.py` — tests that failing output is never a pass; `summarize.KINDS` module exists (pytest discovery)
- `tests/evidence/test_summarize_prompt.py` — tests the saved-prompt summary; reads `sc-implement-protocol/refs/qa.md`, which exists (pytest discovery)
- `tests/evidence/test_summarize_pytest.py` — tests the pytest summary; uses `GUARD` (tests/evidence/conftest.py:31; pytest discovery)
- `tests/evidence/test_summarize_review.py` — tests the review summary through the `capture` fixture (tests/evidence/conftest.py:121; pytest discovery)
- `tests/evidence/test_summarize_transcript.py` — tests the transcript summary through the `capture` fixture (tests/evidence/conftest.py:121; pytest discovery)
- `tests/hooks/__init__.py` — empty package marker, loaded by convention; needed for `tests.hooks.*` imports (referenced by: tests/hooks/test_ask_format_check.py:19)
- `tests/hooks/fixtures/launch_level/live_probe.py` — opt-in live observation script, loaded by path (referenced by: tests/hooks/test_launch_job_identity.py:1572)
- `tests/hooks/fixtures/launch_level/ob_ctx_check.py` — coverage checker for recorded probe lines, loaded by path (referenced by: tests/hooks/test_launch_level_observations.py:36, tests/hooks/test_ob_ctx_check.py:9)
- `tests/hooks/git_mode.py` — helper that checks a script is stored executable in git (referenced by: tests/hooks/test_ask_format_check.py:19, tests/hooks/test_git_mode.py:16)
- `tests/hooks/test_ask_format_check.py` — tests `src/superclaude/hooks/scripts/ask-format-check.sh`, which exists (pytest discovery)
- `tests/hooks/test_ask_format_check_registration.py` — tests that hook's entries in `src/superclaude/hooks/hooks.json`; `install_hooks` exists (pytest discovery)
- `tests/hooks/test_auggie_first.py` — tests `auggie-flag-clear.sh`, which exists (pytest discovery)
- `tests/hooks/test_auggie_flag_clear_mcp_prefix.py` — regression tests for the `auggie-flag-clear.sh` matcher, script and `hooks.json` exist (pytest discovery)
- `tests/hooks/test_block_bare_python.py` — tests `block-bare-python.sh`, which exists (pytest discovery)
- `tests/hooks/test_block_detached_background.py` — tests `block-detached-background.sh`, which exists (pytest discovery)
- `tests/hooks/test_estimate_agent_guard.py` — tests `estimate-agent-guard.sh`, which exists (pytest discovery)
- `tests/hooks/test_freshness_pre_edit_create_case.py` — tests `freshness-pre-edit.sh`, which exists (pytest discovery)
- `tests/hooks/test_freshness_subagent_start_policy.py` — tests `freshness-subagent-start.sh` and `core/BASH_INSPECTION_POLICY.md`, both exist (pytest discovery)
- `tests/hooks/test_git_mode.py` — tests the helper `tests/hooks/git_mode.py` (pytest discovery; referenced by: tests/ci_support/timings.json:1572)
- `tests/hooks/test_launch_job_identity.py` — tests `launch-job-identity.sh`, which exists (pytest discovery)
- `tests/hooks/test_launch_level_guard.py` — tests `launch-level-guard.sh`; supplies helpers (referenced by: tests/hooks/test_launch_level_guard_speed.py:14, tests/hooks/test_launch_level_guard_worker.py:17)
- `tests/hooks/test_launch_level_guard_l2_tokens.py` — tests the guard tokens that protect the pre-push hook; both scripts exist (pytest discovery)
- `tests/hooks/test_launch_level_guard_registration.py` — tests the guard entries in the src and plugin `hooks.json` files (pytest discovery)
- `tests/hooks/test_launch_level_guard_speed.py` — large-command speed cases of the guard, split out for the CI planner (pytest discovery)
- `tests/hooks/test_launch_level_guard_with_identity.py` — tests the guard and `launch-job-identity.sh` on one payload, both exist (pytest discovery)
- `tests/hooks/test_launch_level_guard_worker.py` — tests ask and release for a bound worker; `issue_pipeline/{approval_record,brief,release}.py` exist (pytest discovery)
- `tests/hooks/test_launch_level_observations.py` — tests committed observation evidence and `ob_h1/log-only-probe.sh`, which exists; some items are skipped as not yet observed (pytest discovery)
- `tests/hooks/test_launch_level_pre_push.py` — tests `launch-level-pre-push.sh`, which exists (referenced by: tests/hooks/test_launch_level_guard_l2_tokens.py:13, docs/testing/release/G16-guard-hooks.md:103)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 30 lines of all 48 non-empty files were read; the two `__init__.py` files are empty. Wiring check: pattern `Callable.*= None|Optional\[Callable|_(REGISTRY|DISPATCH|HANDLERS|ROUTER|BUILDERS)` in `tests/{estimate,evidence,hooks}/**/*.py` gave 0 matches, and no file sits in a provider directory. No test was run.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
