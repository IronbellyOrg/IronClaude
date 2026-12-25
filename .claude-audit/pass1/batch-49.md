# Batch 49 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

All 50 files are pytest test modules for the swarm command-line package (`src/superclaude/cli/swarm/`). Each sits in `tests/`, matches `test_*.py` (pytest discovery: `pyproject.toml:103-104`), and imports a module that still exists on disk. "Discovery" below means that pytest convention.

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/swarm/test_custom_prompt_dir_injection_guard.py` — prompt-injection guard on the custom prompt folder path (referenced by: tests/swarm/conftest.py:50; imports `swarm.preflight` at its line 67)
- `tests/swarm/test_dispatch.py` — unit tests for the worker dispatch step (discovery; imports `superclaude.cli.swarm.dispatch` at tests/swarm/test_dispatch.py:32, module exists)
- `tests/swarm/test_done_sentinel.py` — tests the `done.json` finish-marker writer (discovery; imports `superclaude.cli.swarm.reduce` at tests/swarm/test_done_sentinel.py:37)
- `tests/swarm/test_dual_log_emission.py` — checks the paired JSONL and Markdown run logs (discovery; imports `swarm.dispatch` and `swarm.logging_` at tests/swarm/test_dual_log_emission.py:33-34)
- `tests/swarm/test_e2e_real_proxy.py` — opt-in live test against the real model proxy, skipped unless `SWARM_REAL_E2E=1` (referenced by: scripts/run_swarm_real_e2e.sh:73)
- `tests/swarm/test_e2e_user_guide.py` — runs the user-guide examples against the real CLI (referenced by: docs/swarm/observability-procedure.md:28)
- `tests/swarm/test_escape_hatch_guard_parity.py` — both prompt paths must fail the guard the same way (referenced by: tests/swarm/conftest.py:54)
- `tests/swarm/test_force_relens.py` — tests the `--force-relens` resume flag (discovery; imports `swarm.commands` and `swarm.preflight` at tests/swarm/test_force_relens.py:46,60)
- `tests/swarm/test_imm3_parallel.py` — proves workers run truly in parallel (referenced by: tests/swarm/conftest.py:40; src/superclaude/cli/swarm/dispatch.py:19)
- `tests/swarm/test_imm4_empty_target.py` — rejects a near-empty review target before dispatch (referenced by: tests/swarm/conftest.py:41; src/superclaude/cli/swarm/preflight.py:911)
- `tests/swarm/test_imm5_status.py` — success/partial/failed status table (referenced by: tests/swarm/conftest.py:42; src/superclaude/cli/swarm/reduce.py:166)
- `tests/swarm/test_imm6_atomic_write.py` — no half-written files after a kill, all writers (referenced by: tests/swarm/conftest.py:43; src/superclaude/cli/swarm/state.py:22)
- `tests/swarm/test_imm_suite.py` — single entry point for the `imm` marker suite (discovery; marker at pyproject.toml:135; imports `swarm.dispatch` at tests/swarm/test_imm_suite.py:122)
- `tests/swarm/test_injection_guard_all_paths.py` — guard parity across the three prompt input paths (discovery; imports `swarm.preflight` and `swarm.schema` at tests/swarm/test_injection_guard_all_paths.py:55,67)
- `tests/swarm/test_inv005_pool_guard.py` — worker count versus model pool size guard (referenced by: tests/swarm/conftest.py:51; docs/swarm/oq-resolutions.md:24)
- `tests/swarm/test_inv007_empty_pool.py` — failure record when no models are configured (referenced by: tests/swarm/conftest.py:52; docs/swarm/oq-resolutions.md:97)
- `tests/swarm/test_inv012_tui_opt_in.py` — no terminal colour codes unless the dashboard flag is set (referenced by: docs/swarm/runbook.md:83; src/superclaude/cli/swarm/tui.py:20)
- `tests/swarm/test_inv_suite.py` — single entry point for the `inv` marker suite (discovery; marker at pyproject.toml:136; imports `swarm.preflight` at tests/swarm/test_inv_suite.py:136)
- `tests/swarm/test_jobspec.py` — field set and JSON round trip of the job specification record (discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_jobspec.py:25)
- `tests/swarm/test_kill_cmd.py` — tests the `swarm kill` subcommand (discovery; imports `swarm.commands` and `swarm.tmux` at tests/swarm/test_kill_cmd.py:44-45)
- `tests/swarm/test_lens_defaults.py` — default values filled in from a review lens (referenced by: src/superclaude/cli/swarm/lenses/__init__.py:39)
- `tests/swarm/test_lens_validator.py` — tests the lens validator rules (discovery; imports `superclaude.cli.swarm.lenses._validate` at tests/swarm/test_lens_validator.py:29, module exists)
- `tests/swarm/test_lensentry.py` — field set and round trip of the lens record (discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_lensentry.py:31)
- `tests/swarm/test_lenses_registry.py` — shape of the lens registry and its lookup helper (discovery; imports `superclaude.cli.swarm.lenses` at tests/swarm/test_lenses_registry.py:25)
- `tests/swarm/test_logging.py` — unit tests for the run logger (referenced by: src/superclaude/cli/swarm/logging_.py:49)
- `tests/swarm/test_logs_cmd.py` — tests the `swarm logs` subcommand (discovery; imports `swarm.commands` at tests/swarm/test_logs_cmd.py:37)
- `tests/swarm/test_manifest.py` — field set and byte-identical round trip of the job manifest record (discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_manifest.py:43)
- `tests/swarm/test_manifest_durable.py` — manifest file stays unchanged when lenses are edited later (discovery; imports `swarm.preflight` at tests/swarm/test_manifest_durable.py:34)
- `tests/swarm/test_manifest_emission.py` — tests the manifest writer `emit_manifest` (discovery; imports it at tests/swarm/test_manifest_emission.py:42)
- `tests/swarm/test_merge_boundary_guards.py` — checks the four guards on the merge module are all still present (discovery; imports `swarm.merge` at tests/swarm/test_merge_boundary_guards.py:40)
- `tests/swarm/test_merge_loc_ceiling.py` — merge module must stay at 30 lines or fewer (referenced by: .github/workflows/boundary-guard.yml:31; src/superclaude/cli/swarm/merge.py:33)
- `tests/swarm/test_merge_mechanical_only.py` — merge only concatenates worker output (referenced by: .github/workflows/boundary-guard.yml:30; src/superclaude/cli/swarm/merge.py:38)
- `tests/swarm/test_merge_no_transforms.py` — merge never scores, dedupes or reorders (referenced by: .github/workflows/boundary-guard.yml:32; src/superclaude/cli/swarm/merge.py:39)
- `tests/swarm/test_model_pool_guard.py` — fails loudly when the live model pool is smaller than the worker count (discovery; imports `swarm.commands` at tests/swarm/test_model_pool_guard.py:25)
- `tests/swarm/test_models_frozen.py` — contract records are read-only, state records stay editable (discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_models_frozen.py:29)
- `tests/swarm/test_models_round_trip.py` — every data record survives a JSON round trip (referenced by: src/superclaude/cli/swarm/models.py:36)
- `tests/swarm/test_module_shape.py` — pins the file layout of the swarm package (referenced by: src/superclaude/cli/swarm/__init__.py:57)
- `tests/swarm/test_nfr002_atomicity.py` — concurrent writers on state and log files (discovery; imports `swarm.logging_` and `swarm.state` at its lines 54,56). Docstring cites a missing `.dev/releases/Current/MultiModelSwarm/` path
- `tests/swarm/test_no_anthropic_routing.py` — transports must not point at the host vendor's API (referenced by: docs/swarm/env-readiness.md:105)
- `tests/swarm/test_no_claude_isms.py` — swarm contract files must not name Claude Code tools (discovery; scans `src/superclaude/cli/swarm` by path, tests/swarm/test_no_claude_isms.py:32, folder exists)
- `tests/swarm/test_no_external_frameworks.py` — no dependency on outside agent frameworks (discovery; scans `pyproject.toml` and `src/superclaude/cli/swarm/**/*.py`, both exist)
- `tests/swarm/test_no_response_cache.py` — no caching of model replies between runs (referenced by: src/superclaude/cli/swarm/transports/openai_compat.py:84)
- `tests/swarm/test_no_scoring_engine.py` — no scoring or diff engine inside the swarm package (referenced by: .github/workflows/boundary-guard.yml:33)
- `tests/swarm/test_non_claude_caller.py` — the CLI works when called from any program via subprocess (discovery; imports `superclaude.cli.main` at tests/swarm/test_non_claude_caller.py:619, file exists)
- `tests/swarm/test_normalizationspec.py` — field set and round trip of the normalization settings record (discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_normalizationspec.py:25)
- `tests/swarm/test_normalize.py` — unit tests for the output-normalizing step (discovery; imports `swarm.normalize` and `swarm.recipes` at tests/swarm/test_normalize.py:35,42)
- `tests/swarm/test_normalizer_strategy.py` — the lens field that names its normalizer, and its validator (discovery; imports `swarm.lenses._validate` at tests/swarm/test_normalizer_strategy.py:40)
- `tests/swarm/test_openai_compat.py` — tests the OpenAI-compatible transport (referenced by: docs/swarm/runbook.md:150)
- `tests/swarm/test_output_confinement.py` — writes outside the output folder are rejected (discovery; imports `superclaude.cli.swarm.state` at tests/swarm/test_output_confinement.py:30)
- `tests/swarm/test_outputspec.py` — field set and round trip of the output settings record (discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_outputspec.py:27)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: I read the first 35 lines of all 50 files. Filename references were searched (pattern `test_<name>\.py` for all 50 names) in `tests/swarm/conftest.py`, `scripts/`, `docs/swarm/`, `Makefile`, `pyproject.toml`, `.github/`, `src/superclaude/cli/swarm/`. Wiring check (pattern `Optional\[Callable|Callable \| None|_(REGISTRY|DISPATCH|HANDLERS|ROUTER|BUILDERS) =` in `tests/swarm/`): 0 matches, and no file is in a provider folder. Not checked: whether the tests pass, and the wider `docs/` and `src/` trees outside the paths listed. Side note for a later pass: several docstrings (for example `test_inv012_tui_opt_in.py`, `test_nfr002_atomicity.py`, `test_output_confinement.py`, `test_normalizationspec.py`, `test_outputspec.py`, `test_non_claude_caller.py`) cite `.dev/releases/Current/MultiModelSwarm/...`; a Glob for `roadmap.md` and `tasklist/phase-3-tasklist.md` there found no files.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
