# Codegraph grounding (sub-issue 1812)

## Run state

- index_state: fresh (6487 files indexed, 0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-25T12:33Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- head: 6d1ac732b
- graph tokens: none

## Resolved symbols

Every row was read in the file at head 6d1ac732b after the graph located it.

| Symbol | File and line | Note |
|---|---|---|
| `run_preflight` | `src/superclaude/cli/swarm/preflight.py:1656` | Pool guard at 1849 to 1873, failure raise at 1875 to 1888, `Manifest(` build at 1891 to 1925 (existing `accepted_*` values at 1921 to 1924). |
| `check_empty_pool` | `src/superclaude/cli/swarm/preflight.py:942` | Returns rule `inv007.env_missing` for an empty list. |
| `resume_mode` | `src/superclaude/cli/swarm/preflight.py:1956` | Builds `JobSpec` twice: the `force_relens` return at 2083 to 2107 and the default return at 2109 to 2136. Neither sets `amalgamation_mode`, `status_policy`, `schema_version`, `salvage` or the transport variable names. |
| `Manifest` | `src/superclaude/cli/swarm/models.py:1335` | `accepted_workers`, `accepted_prompt`, `accepted_recipe_args`, `accepted_delimiters` at 1456 to 1460. |
| `JobSpec.amalgamation_mode`, `JobSpec.status_policy` | `src/superclaude/cli/swarm/models.py:124`, `:125` | Defaults `normalize+merge` and `StatusPolicy()`. |
| `TransportSpec.base_url_env`, `api_key_env` | `src/superclaude/cli/swarm/models.py:332`, `:333` | Defaults `T2ProxyUrl`, `T2ProxyKey`. |
| `OnParseError.salvage` | `src/superclaude/cli/swarm/models.py:421` | Default true. |
| `NormalizationSpec.schema_version` | `src/superclaude/cli/swarm/models.py:458` | Default `1.0`. |
| `StatusPolicy` | `src/superclaude/cli/swarm/models.py:515` | Floor 2, success first, partial threshold 2. |
| `_resolve_run_transport_factory` | `src/superclaude/cli/swarm/commands.py:643` | Accepts `models`, `proxy_url_env`, `proxy_key_env`; the `openai_compat` branch calls `read_env_for_pool` at 742 and ignores `models`. |
| placeholder literal `lens-default-model-` | `src/superclaude/cli/swarm/commands.py:890`, `:1838` | The only two places under `src/`. |
| run path transport build | `src/superclaude/cli/swarm/commands.py:1998` | Passes `models`, `workers_requested`, `temperature`; no variable names. |
| run path `normalize_wave2(` | `src/superclaude/cli/swarm/commands.py:2218` | Passes `recipe_name`, `recipe_args` only. |
| `_run_resume_branch` | `src/superclaude/cli/swarm/commands.py:2610` | `resume_mode(` call at 2729; transport build at 2860; `normalize_wave2(` at 2954. |
| `read_env_for_pool` | `src/superclaude/cli/swarm/transports/openai_compat.py:184` | Slot loop at 217 to 220 with the skip filter at 219. |
| `normalize_wave2` | `src/superclaude/cli/swarm/normalize.py:489` | Already accepts `schema_version` and `salvage_enabled`. |
| T2 constants | `src/superclaude/cli/swarm/config.py:52` to `:64` | `T2_PROXY_URL_ENV`, `T2_PROXY_KEY_ENV`, `T2_MODEL_ENV_PREFIX`, `T2_MODEL_MAX_SLOTS`. |
| pinned field list | `tests/swarm/test_manifest.py:66` | `EXPECTED_TOP_LEVEL_FIELDS`, 17 names today. |
| pinned reduction | `tests/swarm/test_e2e_user_guide.py:569` | `test_reviewers_does_not_inflate_spec_file_pool`, stub transport, 2 real names and `--reviewers 4` gives 2 workers. |
| document lines | `docs/swarm/command-reference.md:264`, `docs/swarm/user-guide.md:323` | Read at head; text as the source says. |

## Dependents

Caller rows from the graph, each call site read.

- `read_env_for_pool` (14 rows): `_resolve_run_transport_factory` (`commands.py:742`), `_lazy_openai_factory` (`src/superclaude/cli/reflect/ensemble.py:259`, call at 267), `read_env` (`openai_compat.py:240`), and tests in `tests/swarm/test_openai_compat.py` and `tests/swarm/test_coder_tier_env_2026_10.py`. All pass keywords and none passes `pool_models`.
- `_resolve_run_transport_factory` (17 rows): `run_cmd` (call at `commands.py:1998`), `_run_resume_branch` (call at 2860), `resolve_t2_transport_factory` (`reflect/ensemble.py:155`, call at 177), and tests in `tests/swarm/test_model_pool_guard.py`, `test_openai_compat.py`, `test_coder_tier_env_2026_10.py`. The reflect command's own call (`reflect/ensemble.py:335`) passes no `models`, so its pool stays the environment pool. The only test that passes `models=` to this function is the stub case at `tests/swarm/test_model_pool_guard.py:78`.
- `resume_mode` (39 rows, 30 shown): one production caller, `_run_resume_branch` (`commands.py:2729`); tests in `tests/swarm/test_resume_uses_manifest_lens.py`, `test_force_relens.py`, `test_manifest_durable.py`, `test_raw_retention.py`, `test_resume_context.py`, `test_inv_suite.py`.
- `run_preflight`: `commands.py:1341` (the background parent's check on a copy, no output folder) and `commands.py:1915` (the run path).
- `tests/swarm/test_resume_context.py:485` (`test_partial_resume_preserves_provider_request_and_policy`) captures the builder's `models` argument on a resume of a record written by today's code and expects the job's own names (line 576).
- `tests/swarm/test_resume_context.py:606` (`test_partial_provider_resume_refuses_unrecoverable_inputs`): a record without `accepted_workers` is already refused on a partial resume, so "old record" in this plan means a record that has `accepted_workers` and lacks the seven new fields.

## Pre-check

Advisory, made before the plan review, with the run state above (no new readiness check).

- Files named by the 8 tasks: all exist (the six source files under `src/superclaude/cli/swarm/`, `src/superclaude/cli/reflect/ensemble.py`, the two files under `docs/swarm`, and every test file a task names under `tests/swarm` and `tests/cli/reflect`).
- Symbols named by the tasks: all resolve at the lines in the table above. Named tests checked by Grep: `test_salvage_disabled_blocks_promotion` (line 268), `test_factory_forwards_temperature_to_transport` (line 82), `test_partial_resume_preserves_provider_request_and_policy` (line 485), `test_partial_provider_resume_refuses_unrecoverable_inputs` (line 606), `test_reviewers_does_not_inflate_spec_file_pool` (line 569).
- The resumed run's result uses `rehydrated_spec.status_policy` (`commands.py:3053`) and the resumed job's merge mode (`commands.py:2766`, used at 3050), as Task 3 says.
- Dependents of the touched symbols that no task names: none found. `tests/swarm/test_e2e_real_proxy.py` calls a real proxy and is skipped without one; it is never run here.
- Count: 8 tasks, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
