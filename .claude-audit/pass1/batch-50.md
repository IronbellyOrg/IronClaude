# Batch 50 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

Method note: "pytest discovery" below means the convention in `pyproject.toml:103-104` (`testpaths = ["tests"]`, `python_files = ["test_*.py"]`). The whole folder is also run by `.github/workflows/test.yml:201` (`pytest tests/swarm/ -m <marker>`). Every import target named below was confirmed to exist under `src/superclaude/`.

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/swarm/test_t2_env_contract.py` — test of the proxy environment reader `read_env` (target exists, `src/superclaude/cli/swarm/transports/openai_compat.py`); its own docstring (lines 8-14) says it re-asserts guarantees already covered by `test_openai_compat.py`: possible duplicate, overlap not measured.

## Keep (verified legitimate)

- `tests/swarm/test_parallel_executor_routing.py` — guard that swarm fan-out goes through ParallelExecutor (pytest discovery; imports `superclaude.cli.swarm.dispatch` at tests/swarm/test_parallel_executor_routing.py:75, `superclaude.execution.parallel` at :83)
- `tests/swarm/test_parse_error_salvage.py` — parse-error salvage promotion tests (pytest discovery; imports `superclaude.cli.swarm.normalize` at tests/swarm/test_parse_error_salvage.py:48)
- `tests/swarm/test_per_lens_templates.py` — per-lens output template tests; the 8 `lenses/templates/*-output.md` files exist (pytest discovery; imports `superclaude.cli.swarm.lenses` at tests/swarm/test_per_lens_templates.py:33)
- `tests/swarm/test_preflight.py` — preflight entry point tests (pytest discovery; imports `superclaude.cli.swarm.preflight` at tests/swarm/test_preflight.py:40)
- `tests/swarm/test_prompt_injection_neutralization.py` — end-to-end prompt-injection neutralization test (pytest discovery; imports `superclaude.cli.swarm.preflight` at tests/swarm/test_prompt_injection_neutralization.py:62)
- `tests/swarm/test_promptspec.py` — PromptSpec fields and round-trip (pytest discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_promptspec.py:31)
- `tests/swarm/test_raw_retention.py` — raw output retention on fresh and resumed runs (pytest discovery; imports `superclaude.cli.swarm.commands` at tests/swarm/test_raw_retention.py:13)
- `tests/swarm/test_recipe_bare_review.py` — bare-review-v1 recipe tests (pytest discovery; imports `superclaude.cli.swarm.recipes.bare_review_v1` at tests/swarm/test_recipe_bare_review.py:37)
- `tests/swarm/test_recipe_custom_py.py` — custom-py recipe loader tests (pytest discovery; imports `superclaude.cli.swarm.recipes` at tests/swarm/test_recipe_custom_py.py:52; target `recipes/custom.py` exists)
- `tests/swarm/test_recipe_findings_table.py` — findings_table_v1 recipe tests (pytest discovery; imports `superclaude.cli.swarm.recipes.findings_table_v1` at tests/swarm/test_recipe_findings_table.py:35)
- `tests/swarm/test_recipe_hypothesis_table.py` — hypothesis_table_v1 recipe tests (pytest discovery; imports `superclaude.cli.swarm.recipes.hypothesis_table_v1` at tests/swarm/test_recipe_hypothesis_table.py:41)
- `tests/swarm/test_recipe_no_judging.py` — no scoring, dedup or reorder boundary across all recipes (pytest discovery; imports `superclaude.cli.swarm.recipes` at tests/swarm/test_recipe_no_judging.py:67)
- `tests/swarm/test_recipe_passthrough.py` — passthrough recipe byte-identity tests (pytest discovery; imports `superclaude.cli.swarm.recipes.passthrough` at tests/swarm/test_recipe_passthrough.py:30)
- `tests/swarm/test_recipe_protocol.py` — Recipe protocol and registry conformance (pytest discovery; imports `superclaude.cli.swarm.recipes` at tests/swarm/test_recipe_protocol.py:44)
- `tests/swarm/test_recipe_registry.py` — recipe registry enumeration, exactly six slots (pytest discovery; imports `superclaude.cli.swarm.recipes` at tests/swarm/test_recipe_registry.py:38)
- `tests/swarm/test_recipe_verdict_only.py` — verdict_only_v1 recipe tests (pytest discovery; imports `superclaude.cli.swarm.recipes.verdict_only_v1` at tests/swarm/test_recipe_verdict_only.py:38)
- `tests/swarm/test_reduce.py` — reduce step integration tests (pytest discovery; imports `superclaude.cli.swarm.reduce` at tests/swarm/test_reduce.py:53)
- `tests/swarm/test_resolvedlens.py` — ResolvedLensEntry snapshot fields and round-trip (pytest discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_resolvedlens.py:44)
- `tests/swarm/test_result_contract.py` — ResultContract fields and round-trip (pytest discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_result_contract.py:60)
- `tests/swarm/test_resume_context.py` — stored reduction context survives resume (pytest discovery; imports `superclaude.cli.swarm.commands` at tests/swarm/test_resume_context.py:14)
- `tests/swarm/test_resume_crash_recovery.py` — `swarm run --resume` end-to-end (pytest discovery; imports `superclaude.cli.swarm.commands` at tests/swarm/test_resume_crash_recovery.py:42)
- `tests/swarm/test_resume_regenerates_merge.py` — resume rewrites merged.md (pytest discovery; imports `superclaude.cli.swarm.reduce` at tests/swarm/test_resume_regenerates_merge.py:54)
- `tests/swarm/test_resume_uses_manifest_lens.py` — resume reads the lens from the manifest (pytest discovery; imports `superclaude.cli.swarm.preflight` at tests/swarm/test_resume_uses_manifest_lens.py:52)
- `tests/swarm/test_retry_policy.py` — retry and timeout matrix tests (pytest discovery; imports `superclaude.cli.swarm.dispatch` at tests/swarm/test_retry_policy.py:41)
- `tests/swarm/test_run_tui_integration.py` — `swarm run --tui` wiring integration tests (pytest discovery; imports `superclaude.cli.swarm.tui` at tests/swarm/test_run_tui_integration.py:43)
- `tests/swarm/test_runtimespec.py` — RuntimeSpec fields, defaults and mode validation (pytest discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_runtimespec.py:32)
- `tests/swarm/test_scaffold_cmd.py` — `superclaude swarm scaffold` command tests (pytest discovery; imports `superclaude.cli.swarm.commands` at tests/swarm/test_scaffold_cmd.py:30)
- `tests/swarm/test_schema.py` — job spec schema and cross-field validators (pytest discovery; imports `superclaude.cli.swarm.schema` at tests/swarm/test_schema.py:36)
- `tests/swarm/test_schema_forward_compat.py` — spec version 1.1 loads a 1.0 spec (pytest discovery; imports `superclaude.cli.swarm.schema` at tests/swarm/test_schema_forward_compat.py:37)
- `tests/swarm/test_schema_injection_substring.py` — injection-guard schema rules (pytest discovery; imports `superclaude.cli.swarm.schema` at tests/swarm/test_schema_injection_substring.py:31)
- `tests/swarm/test_sentinel_artifacts_caller.py` — DoneSentinel, Artifacts and CallerInfo record tests (pytest discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_sentinel_artifacts_caller.py:75)
- `tests/swarm/test_state.py` — atomic state-file write tests (pytest discovery; imports `superclaude.cli.swarm.state` at tests/swarm/test_state.py:26)
- `tests/swarm/test_status_cmd.py` — `superclaude swarm status` command tests (pytest discovery; imports `superclaude.cli.swarm.commands` at tests/swarm/test_status_cmd.py:38)
- `tests/swarm/test_statuspolicy.py` — StatusPolicy fields and defaults (pytest discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_statuspolicy.py:27)
- `tests/swarm/test_stub_transport.py` — deterministic stub transport tests (pytest discovery; imports `superclaude.cli.swarm.transports.stub` at tests/swarm/test_stub_transport.py:38)
- `tests/swarm/test_swarm_run_inputs.py` — three input modes of `swarm run` (pytest discovery; imports `superclaude.cli.swarm.commands` at tests/swarm/test_swarm_run_inputs.py:43)
- `tests/swarm/test_tail_events.py` — event log tailer unit tests (pytest discovery; imports `superclaude.cli.swarm.commands` at tests/swarm/test_tail_events.py:22)
- `tests/swarm/test_targetspec.py` — TargetSpec fields, defaults and round-trip (pytest discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_targetspec.py:30)
- `tests/swarm/test_three_layer_artifacts.py` — four monitoring artifacts left by every finished job (pytest discovery; imports `superclaude.cli.swarm.logging_` at tests/swarm/test_three_layer_artifacts.py:62)
- `tests/swarm/test_tmux_detached.py` — tmux detached-run wrapper tests (pytest discovery; imports `superclaude.cli.swarm.tmux` at tests/swarm/test_tmux_detached.py:41)
- `tests/swarm/test_tmux_fallback.py` — behavior when tmux is absent (pytest discovery; imports `superclaude.cli.swarm.tmux` at tests/swarm/test_tmux_fallback.py:33)
- `tests/swarm/test_transport_protocol.py` — Transport protocol conformance (pytest discovery; imports `superclaude.cli.swarm.transports` at tests/swarm/test_transport_protocol.py:29)
- `tests/swarm/test_transportspec.py` — TransportSpec fields and validation (pytest discovery; imports `superclaude.cli.swarm.models` at tests/swarm/test_transportspec.py:29)
- `tests/swarm/test_tui.py` — dashboard on/off unit tests (pytest discovery; imports `superclaude.cli.swarm.tui` at tests/swarm/test_tui.py:25)
- `tests/swarm/test_uv_enforcement.py` — guard that swarm sources never call bare `python -m` or `pip install` (pytest discovery; scans the existing folder `src/superclaude/cli/swarm` named at tests/swarm/test_uv_enforcement.py:19)
- `tests/swarm/test_validate_all_lenses.py` — registry-level lens validator tests (pytest discovery; imports `superclaude.cli.swarm.lenses._validate` at tests/swarm/test_validate_all_lenses.py:32)
- `tests/swarm/test_validate_cmd.py` — `superclaude swarm validate` command tests (pytest discovery; imports `superclaude.cli.swarm.commands` at tests/swarm/test_validate_cmd.py:33)
- `tests/swarm/test_validate_lenses_ci.py` — subprocess gate on the bundled lens registry (pytest discovery; imports `superclaude.cli.swarm.lenses._validate` at tests/swarm/test_validate_lenses_ci.py:60)
- `tests/swarm/test_validate_lenses_cmd.py` — `superclaude swarm validate-lenses` command tests (pytest discovery; imports `superclaude.cli.swarm.lenses._validate` at tests/swarm/test_validate_lenses_cmd.py:38)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 20-22 lines of all 50 files were read, plus the import lines by grep (pattern `^\s*(from|import) \S*(superclaude|scripts|tests)\S*` in `tests/swarm`). Not checked: whether tests pass, and whether paths cited only in docstrings (`.dev/releases/...`, `docs/swarm/runbook.md`) still exist. Wiring check: pattern `Optional\[Callable|Callable\s*\|\s*None|^\w+_(REGISTRY|DISPATCH|HANDLERS|ROUTER|BUILDERS)\s*[:=]` over these files gave 0 matches.

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
