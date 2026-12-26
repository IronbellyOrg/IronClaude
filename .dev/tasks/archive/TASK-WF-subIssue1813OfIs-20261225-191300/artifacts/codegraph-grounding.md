# Codegraph grounding for TASK-WF-subIssue1813OfIs-20261225-191300

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-25T19:12:01Z)
- checked_at: 2026-12-25T19:13Z
- worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- access: mcp (one `codegraph_status` call). The lookups below were then made with Grep and Read at commit 34bcf5b39, which is the floor and normal evidence.

## Resolved symbols

| Symbol | File and line (read) |
|---|---|
| `run_cmd` | src/superclaude/cli/swarm/commands.py:1675 |
| last option block (`--label`) | src/superclaude/cli/swarm/commands.py:1900-1904 |
| background branch | src/superclaude/cli/swarm/commands.py:1913-1934 |
| folder worked out (`claim_output`) and `run_preflight` call | src/superclaude/cli/swarm/commands.py:1938-1948 |
| `except PreflightError` | src/superclaude/cli/swarm/commands.py:1949-1954 |
| transport build and its `except` | src/superclaude/cli/swarm/commands.py:2023-2048 |
| `dispatching` state write | src/superclaude/cli/swarm/commands.py:2053-2058 |
| normal `reduce_wave3` call, final state, completion file (new run) | src/superclaude/cli/swarm/commands.py:2326-2365 |
| `discover_succeeded_slots` and its template half | src/superclaude/cli/swarm/commands.py:2419, 2469-2522 |
| `_run_resume_branch` | src/superclaude/cli/swarm/commands.py:2650 |
| resume: delimiters refusal, slot discovery, transport `except`, old `done.json` removed | src/superclaude/cli/swarm/commands.py:2778-2781, 2811, 2917-2929, 2986-2995 |
| resume ending | src/superclaude/cli/swarm/commands.py:3140-3168 |
| `_launch_detached_run`, its folder message and its first-checks call | src/superclaude/cli/swarm/commands.py:1304, 1346-1357, 1367-1376 |
| `_emit_killed_done_sentinel` | src/superclaude/cli/swarm/commands.py:4095 |
| exit code values (`EXIT_OK` 0, `EXIT_INVALID` 1, `EXIT_USAGE` 2) | src/superclaude/cli/swarm/commands.py:222-224 |
| `emit_env_missing_contract` and its strip | src/superclaude/cli/swarm/preflight.py:1006, 1075 |
| `run_preflight`, Phase 3 guards, failure raise, job record build | src/superclaude/cli/swarm/preflight.py:1662, 1827-1958, 1961-2002 |
| rule names | src/superclaude/cli/swarm/preflight.py:122-149 |
| `_resolve_recipe` | src/superclaude/cli/swarm/normalize.py:236 |
| `normalize_wave2` | src/superclaude/cli/swarm/normalize.py:489 |
| `emit_done_sentinel`, `_render_recommended_next_command`, `reduce_wave3` | src/superclaude/cli/swarm/reduce.py:383, 448, 536 |
| `WorkerResult.attempts`, status value `proxy_error` | src/superclaude/cli/swarm/models.py:1127, 69 |
| the custom recipe that always raises | src/superclaude/cli/swarm/recipes/custom.py:301 |

## Dependents

- `discover_succeeded_slots`: production caller `_run_resume_branch` (commands.py:2811); test callers in tests/swarm/test_crash_recovery_e2e.py, tests/swarm/test_resume_crash_recovery.py, tests/swarm/test_raw_retention.py.
- `run_preflight` (swarm): `run_cmd` (commands.py:1944) and `_launch_detached_run` (commands.py:1370). The other `run_preflight` hits under src are different functions (review decide pipeline, git skill script).
- The empty-pool result file keys `reason` and `preflight_failures`: tests/swarm/test_commands_run.py, test_e2e_user_guide.py, test_imm6_atomic_write.py, test_inv007_empty_pool.py, test_inv_suite.py, test_output_confinement.py, test_preflight.py; src/superclaude/skills/sc-bare-review/SKILL.md; docs/swarm.
- Old-behaviour pins: tests/swarm/test_commands_run.py:1039 (cases no-output, no-recipe, transport); tests/swarm/test_custom_prompt_dir.py:76 and 371 (recipe custom-v1).

## Pre-check

Done after the plan gate (Wave 3 passed: 10 tasks, 5 phases, no checkbox or numbered line, every task has acceptance criteria and a start-state line).

- Files named by the tasks: all exist (checked with `ls tests/swarm` and the reads above). One name was corrected before the review: `tests/swarm/test_lenses.py` does not exist; the plan now names `tests/swarm/test_bundled_lenses.py`, `tests/swarm/test_validate_all_lenses.py` and `tests/swarm/test_per_lens_templates.py`.
- Symbols named by the tasks: all resolve at the lines in the table above. `_finish_run`, `RULE_FILENAME_TEMPLATE`, `RULE_RECIPE`, `RULE_NEXT_COMMAND_TEMPLATE` and the two helpers are new.
- Flags named by the tasks: `--output`, `--stdin` and `--detached` exist in `commands.py`.
- Not confirmed by reading: the exact line of the refusal test in `tests/swarm/test_e2e_user_guide.py` (the source says 694; Task 6 tells the executor to check it); whether the result file holds per-worker records with an attempts field (the source's design says so; Task 6's test will show it); how `normalize_wave2` resolves a `custom-py` recipe (Task 4 tells the executor to read it first).
- Dependents no task names: none found.
