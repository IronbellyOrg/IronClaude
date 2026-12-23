# Batch 35 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/engine/test_discover.py` — pytest-discovered (`pyproject.toml:103`); tests workspace discovery.
- `tests/engine/test_import_boundaries.py` — pytest-discovered (`pyproject.toml:103`); guards engine and ask package imports.
- `tests/engine/test_orca_identity.py` — pytest-discovered (`pyproject.toml:103`); checks old import paths give the same objects.
- `tests/engine/test_quiet_tick.py` — pytest-discovered (`pyproject.toml:103`); offline end-to-end engine tick.
- `tests/engine/test_registry.py` — pytest-discovered (`pyproject.toml:103`); tests module time-budget validation.
- `tests/engine/test_registry_modules.py` — pytest-discovered (`pyproject.toml:103`); tests module loading.
- `tests/engine/test_runbook.py` — pytest-discovered (`pyproject.toml:103`); ties runbook cron lines to real command options.
- `tests/engine/test_schedule.py` — pytest-discovered (`pyproject.toml:103`); tests due rule and tick lock.
- `tests/engine/test_state_identity.py` — pytest-discovered (`pyproject.toml:103`); checks shared lock and write helpers.
- `tests/engine/test_state_record.py` — pytest-discovered (`pyproject.toml:103`); tests per-module state record.
- `tests/engine/test_worker.py` — pytest-discovered (`pyproject.toml:103`); tests tick controller and worker process.
- `tests/engine/test_workspace.py` — pytest-discovered (`pyproject.toml:103`); tests one tick per workspace project.
- `tests/engine/test_zero_invocation.py` — pytest-discovered (`pyproject.toml:103`); checks rejected commands start no process.
- `tests/estimate/__init__.py` — empty package marker; needed by the import at `tests/estimate/test_acquire.py:11`.
- `tests/estimate/conftest.py` — shared fake GitHub runner, imported at `tests/estimate/test_acquire.py:11`.
- `tests/estimate/test_acquire.py` — pytest-discovered (`pyproject.toml:103`); reads `.dev/estimation/policy.json`.
- `tests/estimate/test_active_time.py` — pytest-discovered (`pyproject.toml:103`); reads `.dev/estimation/policy.json`.
- `tests/estimate/test_build_dataset.py` — pytest-discovered (`pyproject.toml:103`); imported at `tests/estimate/test_rebuild.py:14`.
- `tests/estimate/test_classify_paths.py` — pytest-discovered (`pyproject.toml:103`); reads `.dev/estimation/subsystems.json`; imported at `tests/estimate/test_rebuild.py:15`.
- `tests/estimate/test_collect.py` — pytest-discovered (`pyproject.toml:103`); tests `estimate collect` command.
- `tests/estimate/test_committed_privacy.py` — pytest-discovered (`pyproject.toml:103`); guards `.dev/estimation/dataset` against naming private repositories.
- `tests/estimate/test_estimate_table.py` — pytest-discovered (`pyproject.toml:103`); reads a `.dev/estimation/dataset` snapshot.
- `tests/estimate/test_estimator_status.py` — pytest-discovered (`pyproject.toml:103`); silently skips if `.dev/estimation/evidence/` is removed.
- `tests/estimate/test_gh_calls.py` — pytest-discovered (`pyproject.toml:103`); checks every GitHub call is read-only.
- `tests/estimate/test_raw_manifest.py` — pytest-discovered (`pyproject.toml:103`); checks `.dev/estimation` raw-page manifest.
- `tests/estimate/test_rebuild.py` — pytest-discovered (`pyproject.toml:103`); tests dataset rebuild.
- `tests/estimate/test_records.py` — pytest-discovered (`pyproject.toml:103`); shared helpers imported at `tests/estimate/test_build_dataset.py:10`.
- `tests/estimate/test_survey.py` — pytest-discovered (`pyproject.toml:103`); tests repository survey.
- `tests/estimate/test_table.py` — pytest-discovered (`pyproject.toml:103`); reads `.dev/estimation/policy.json`.
- `tests/estimate/test_transcripts.py` — pytest-discovered (`pyproject.toml:103`); imported at `tests/estimate/test_rebuild.py:17`.
- `tests/estimate/test_visibility.py` — pytest-discovered (`pyproject.toml:103`); tests repository visibility check.
- `tests/evidence/__init__.py` — empty package marker; needed for relative import at `tests/evidence/test_capture.py:17`.
- `tests/evidence/cli_repo.py` — temporary-repository helper imported at `tests/evidence/conftest.py:18`.
- `tests/evidence/conftest.py` — shared fixtures, imported at `tests/evidence/test_summarize_inputs.py:9`.
- `tests/evidence/test_capture.py` — pytest-discovered (`pyproject.toml:103`); tests `evidence capture`.
- `tests/evidence/test_check.py` — pytest-discovered (`pyproject.toml:103`); tests `evidence check`.
- `tests/evidence/test_ci_evidence_guard.py` — pytest-discovered (`pyproject.toml:103`); tests the evidence job in `test.yml`.
- `tests/evidence/test_gitignore_evidence.py` — pytest-discovered (`pyproject.toml:103`); guards `.gitignore` evidence rules.
- `tests/evidence/test_precommit_hook.py` — pytest-discovered (`pyproject.toml:103`); tests `scripts/precommit_dev_evidence_guard.sh`.
- `tests/evidence/test_redaction.py` — pytest-discovered (`pyproject.toml:103`); tests secret redaction.
- `tests/evidence/test_spool.py` — pytest-discovered (`pyproject.toml:103`); tests evidence file writer.
- `tests/evidence/test_summarize_command.py` — pytest-discovered (`pyproject.toml:103`); tests command output summary.
- `tests/evidence/test_summarize_diff.py` — pytest-discovered (`pyproject.toml:103`); tests diff summary.
- `tests/evidence/test_summarize_inputs.py` — pytest-discovered (`pyproject.toml:103`); tests summaries against awkward input.
- `tests/evidence/test_summarize_lint.py` — pytest-discovered (`pyproject.toml:103`); tests lint summary.
- `tests/evidence/test_summarize_never_pass.py` — pytest-discovered (`pyproject.toml:103`); checks failing output is never marked passing.
- `tests/evidence/test_summarize_prompt.py` — pytest-discovered (`pyproject.toml:103`); tests saved-prompt summary.
- `tests/evidence/test_summarize_pytest.py` — pytest-discovered (`pyproject.toml:103`); tests pytest log summary.
- `tests/evidence/test_summarize_review.py` — pytest-discovered (`pyproject.toml:103`); tests review summary.
- `tests/evidence/test_summarize_transcript.py` — pytest-discovered (`pyproject.toml:103`); tests transcript summary.

## Add to .gitignore
- none

## Remaining / Not Audited
- none (first 25 lines read per file; tests not run; several `tests/estimate` files depend on `.dev/estimation/`, so keep that folder)

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
