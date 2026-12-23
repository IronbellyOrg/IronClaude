# Batch 47 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/swarm/test_imm3_parallel.py` - pyproject.toml:103; checks workers are dispatched in parallel
- `tests/swarm/test_imm4_empty_target.py` - pyproject.toml:103; checks too-small targets stop before dispatch
- `tests/swarm/test_imm5_status.py` - pyproject.toml:103; checks success, partial and failed status rules
- `tests/swarm/test_imm6_atomic_write.py` - pyproject.toml:103; checks interrupted writes leave no partial files
- `tests/swarm/test_imm_suite.py` - pyproject.toml:103; combined acceptance suite for the above safety rules
- `tests/swarm/test_injection_guard_all_paths.py` - pyproject.toml:103; checks prompt-injection guard on all three input paths
- `tests/swarm/test_inv005_pool_guard.py` - pyproject.toml:103; checks worker count against model pool size
- `tests/swarm/test_inv007_empty_pool.py` - pyproject.toml:103; checks failure behaviour with an empty model pool
- `tests/swarm/test_inv012_tui_opt_in.py` - pyproject.toml:103; checks no terminal control codes when piped
- `tests/swarm/test_inv_suite.py` - pyproject.toml:103; combined suite for the swarm's fixed behaviour rules
- `tests/swarm/test_jobspec.py` - pyproject.toml:103; job specification fields and JSON round-trip
- `tests/swarm/test_kill_cmd.py` - pyproject.toml:103; `swarm kill` command
- `tests/swarm/test_lens_defaults.py` - pyproject.toml:103; default values filled from a lens (review preset)
- `tests/swarm/test_lens_validator.py` - pyproject.toml:103; lens (review preset) validation rules
- `tests/swarm/test_lensentry.py` - pyproject.toml:103; lens record fields and round-trip
- `tests/swarm/test_lenses_registry.py` - pyproject.toml:103; list of built-in lenses and lookup
- `tests/swarm/test_logging.py` - pyproject.toml:103; swarm event logger
- `tests/swarm/test_logs_cmd.py` - pyproject.toml:103; `swarm logs` command
- `tests/swarm/test_manifest.py` - pyproject.toml:103; job manifest fields and round-trip
- `tests/swarm/test_manifest_durable.py` - pyproject.toml:103; saved manifest stays unchanged across resumes
- `tests/swarm/test_manifest_emission.py` - pyproject.toml:103; writing the manifest before dispatch
- `tests/swarm/test_merge_boundary_guards.py` - pyproject.toml:103; checks the four merge-module safeguards still exist
- `tests/swarm/test_merge_loc_ceiling.py` - pyproject.toml:103; caps merge module body at 30 lines
- `tests/swarm/test_merge_mechanical_only.py` - pyproject.toml:103; merge only concatenates worker outputs
- `tests/swarm/test_merge_no_transforms.py` - pyproject.toml:103; merge never scores, filters or reorders findings
- `tests/swarm/test_model_pool_guard.py` - pyproject.toml:103; fails when fewer models than workers
- `tests/swarm/test_models_frozen.py` - pyproject.toml:103; checks which records are read-only
- `tests/swarm/test_models_round_trip.py` - pyproject.toml:103; data model serialisation round-trips
- `tests/swarm/test_module_shape.py` - pyproject.toml:103; checks the swarm package file layout
- `tests/swarm/test_nfr002_atomicity.py` - pyproject.toml:103; concurrent state and log writes stay intact
- `tests/swarm/test_no_anthropic_routing.py` - pyproject.toml:103; workers never routed to the host vendor
- `tests/swarm/test_no_claude_isms.py` - pyproject.toml:103; no Claude tool names in the public interface
- `tests/swarm/test_no_external_frameworks.py` - pyproject.toml:103; bans outside agent frameworks
- `tests/swarm/test_no_response_cache.py` - pyproject.toml:103; bans caching model responses between runs
- `tests/swarm/test_no_scoring_engine.py` - pyproject.toml:103; bans scoring or diff engines in swarm
- `tests/swarm/test_non_claude_caller.py` - pyproject.toml:103; command works when called from other programs
- `tests/swarm/test_normalizationspec.py` - pyproject.toml:103; output clean-up settings record
- `tests/swarm/test_normalize.py` - pyproject.toml:103; per-worker output clean-up step
- `tests/swarm/test_normalizer_strategy.py` - pyproject.toml:103; lens clean-up strategy field and validation
- `tests/swarm/test_openai_compat.py` - pyproject.toml:103; OpenAI-compatible model connection
- `tests/swarm/test_output_confinement.py` - pyproject.toml:103; writes cannot escape the output folder
- `tests/swarm/test_outputspec.py` - pyproject.toml:103; output settings record
- `tests/swarm/test_parallel_executor_routing.py` - pyproject.toml:103; parallel work must use the shared executor
- `tests/swarm/test_parse_error_salvage.py` - pyproject.toml:103; recovering unparseable worker output
- `tests/swarm/test_per_lens_templates.py` - pyproject.toml:103; output template for each lens
- `tests/swarm/test_preflight.py` - pyproject.toml:103; pre-dispatch checks entry point
- `tests/swarm/test_prompt_injection_neutralization.py` - pyproject.toml:103; hostile targets cannot escape their data block
- `tests/swarm/test_promptspec.py` - pyproject.toml:103; prompt record keeps whitespace exactly
- `tests/swarm/test_raw_retention.py` - pyproject.toml:103; raw model text survives fresh and resumed runs
- `tests/swarm/test_recipe_bare_review.py` - pyproject.toml:103; bare-review output clean-up recipe

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
