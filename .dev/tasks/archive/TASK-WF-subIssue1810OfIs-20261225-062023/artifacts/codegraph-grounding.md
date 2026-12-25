# Codegraph grounding

## Run state

- index_state: fresh (0 files added, modified or removed at the check)
- checked_at: 2026-12-25T06:20:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- access mode: MCP (`codegraph_status`, `codegraph_callers`); Read and Grep for every cited line
- graph tokens: none

## Resolved symbols

Every row was Read at the cited lines on 2026-12-25.

| Symbol | Where | Note |
|---|---|---|
| `_BYPASS_NEUTRALIZER`, `DEFAULT_OPEN_DELIM`, `DEFAULT_CLOSE_DELIM` | `src/superclaude/cli/swarm/preflight.py:1288-1308` | the zero-width space and the default marker pair |
| `_neutralize_bypass(target, close_delim)` | `src/superclaude/cli/swarm/preflight.py:1311` | today: one `str.replace`; a marker of 3 characters or fewer only gets the character in front |
| `wrap_target_with_delimiters` | `src/superclaude/cli/swarm/preflight.py:1339` | calls `_neutralize_bypass` at line 1370; exported at line 2120 |
| `RULE_*` constants | `src/superclaude/cli/swarm/preflight.py:117-138` | pattern for the new rule name; `RULE_INJECTION_GUARD` at line 129 |
| `enforce_injection_guard` | `src/superclaude/cli/swarm/preflight.py:1244` | the existing guard check the new early check sits beside |
| `run_preflight` | `src/superclaude/cli/swarm/preflight.py:1706-1906` | schema check, then collected `PreflightFailure` list, then `Manifest(...)` with `accepted_*` at lines 1884-1886 |
| `resume_mode(manifest_path, *, force_relens=False)` | `src/superclaude/cli/swarm/preflight.py:1914` | rebuilds `TargetSpec` with path and line cap only at lines 1995-2002; both return branches use it |
| `_assemble_inline_prompt(job, target_text)` | `src/superclaude/cli/swarm/commands.py:1058` | the `replace` at line 1073 |
| `_build_spec_from_lens(lens_name)` | `src/superclaude/cli/swarm/commands.py:829` | builds the job the guard tests use |
| resume call of `resume_mode` | `src/superclaude/cli/swarm/commands.py:2687-2696` | catches `KeyError` only |
| resume call of `_assemble_inline_prompt` | `src/superclaude/cli/swarm/commands.py:2781` | inside `_run_resume_branch` |
| removal of the earlier `done.json` | `src/superclaude/cli/swarm/commands.py:2851-2859` | after every input check |
| `Delimiters` | `src/superclaude/cli/swarm/models.py:215-230` | `open`, `close` with the default pair |
| `TargetSpec.delimiters` | `src/superclaude/cli/swarm/models.py:287` | |
| `Manifest` accepted fields | `src/superclaude/cli/swarm/models.py:1454-1458` | `accepted_workers`, `accepted_prompt`, `accepted_recipe_args` |
| `_DELIMITERS_SCHEMA` | `src/superclaude/cli/swarm/schema.py:244-252` | `close` is `{"type": "string", "minLength": 1}` at line 250 |
| `EXPECTED_TOP_LEVEL_FIELDS` | `tests/swarm/test_manifest.py:66-83` | pinned field list of the job record |
| replacement of `_neutralize_bypass` by name | `tests/swarm/test_prompt_injection_neutralization.py:494` | `monkeypatch.setattr(preflight_module, "_neutralize_bypass", _identity)` |
| schema test files | `tests/swarm/test_schema.py`, `tests/swarm/test_schema_forward_compat.py`, `tests/swarm/test_schema_injection_substring.py` | Glob |

## Dependents

| Symbol | Dependents (codegraph `callers`, then Read or Grep) |
|---|---|
| `_neutralize_bypass` | 1 of 1: `wrap_target_with_delimiters` (`preflight.py:1370`, call site Read). Tests that go through it: `tests/swarm/test_injection_guard_all_paths.py:481-557` (`test_wrap_target_*`), `tests/swarm/test_prompt_injection_neutralization.py:344-600`. |
| `_assemble_inline_prompt` | 2 of 2: `run_cmd` (call at `commands.py:1991`, Grep in the earlier design step) and `_run_resume_branch` (call at `commands.py:2781`, Read). |
| `resume_mode` | 20 of 39 shown. Production: `commands.py:2688` (Read). The others shown are tests in `tests/swarm/test_resume_uses_manifest_lens.py`, `test_force_relens.py`, `test_raw_retention.py`, `test_manifest_durable.py`, `test_resume_context.py`. The 19 not shown were not listed: graph:truncated. Grep over `src/superclaude` finds no other production call. |
| `Manifest` field list | `tests/swarm/test_manifest.py:66` (pinned list). Grep for `accepted_prompt` over `src/superclaude` finds only `models.py`, `preflight.py` and `commands.py`: no separate schema of the job record. |
| `_DELIMITERS_SCHEMA` | `_TARGET_SPEC_SCHEMA` (`schema.py:283`), validated by `Draft7Validator` (`schema.py:68`, `schema.py:475`), which supports `minLength` and `pattern`. |

## Pre-check

Advisory, read-only, run after the Wave 3 gate passed (7 tasks, 4 phases, no checkbox or numbered line).

- Files named by tasks: all exist (`src/superclaude/cli/swarm/preflight.py`, `commands.py`, `models.py`, `schema.py`; `tests/swarm/test_prompt_injection_neutralization.py`, `test_injection_guard_all_paths.py`, `test_schema.py`, `test_schema_forward_compat.py`, `test_schema_injection_substring.py`, `test_preflight.py`, `test_manifest.py`, `test_manifest_durable.py`, `test_resume_context.py`, `test_resume_uses_manifest_lens.py`, `test_force_relens.py`, `test_raw_retention.py`, `test_resume_crash_recovery.py`, `test_battle_resume_20261120.py`).
- Symbols named by tasks: all resolve at the lines in "Resolved symbols". New names (`neutralize_target_markers`, `accepted_delimiters`, the new rule constant) do not exist yet, as expected.
- Dependents no task names: the 19 `resume_mode` callers codegraph did not list (graph:truncated); Task 6 covers them by running the full list of resume test files, and the executor's gate runs all of `tests/swarm`.
- Count: 7 tasks checked, 0 missing files, 0 unresolved existing symbols, 1 truncated caller list.
