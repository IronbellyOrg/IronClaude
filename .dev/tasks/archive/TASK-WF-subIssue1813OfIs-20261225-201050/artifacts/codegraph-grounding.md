# Codegraph grounding for TASK-WF-subIssue1813OfIs-20261225-201050

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-25T19:12:01Z)
- checked_at: 2026-12-25T19:13Z. This package is the regeneration of TASK-WF-subIssue1813OfIs-20261225-191300 inside the same workflow run, so the one readiness check of that run is reused and no second check was made. No tracked file changed since (HEAD is still 34bcf5b39 and the work tree holds no product change).
- worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- access: mcp (one `codegraph_status` call). The lookups below were made with Grep and Read at commit 34bcf5b39, which is the floor and normal evidence.

## Resolved symbols

| Symbol | File and line (read) |
|---|---|
| top imports (no `_from_dict`) | src/superclaude/cli/swarm/commands.py:54-61 |
| `_claim_active_output` (released at exit) | src/superclaude/cli/swarm/commands.py:104-120 |
| exit code values (`EXIT_OK` 0, `EXIT_INVALID` 1, `EXIT_USAGE` 2) | src/superclaude/cli/swarm/commands.py:222-224 |
| a `--lens` job: empty `output.dir`, `lens_name` set | src/superclaude/cli/swarm/commands.py:975-981 |
| `_stamp_inline_worker_paths` render and folder guard | src/superclaude/cli/swarm/commands.py:1145-1149 |
| `_launch_detached_run`, its folder message and its first-checks call | src/superclaude/cli/swarm/commands.py:1304, 1346-1357, 1367-1376 |
| `--output` option (a folder, not a file) | src/superclaude/cli/swarm/commands.py:1546-1549 |
| `run_cmd` | src/superclaude/cli/swarm/commands.py:1675 |
| `_resolve_input_mode` call; `--output` copied into the job | src/superclaude/cli/swarm/commands.py:1802, 1831-1833 |
| last option block (`--label`) | src/superclaude/cli/swarm/commands.py:1900-1904 |
| background branch | src/superclaude/cli/swarm/commands.py:1913-1934 |
| folder worked out (`claim_output`) and `run_preflight` call | src/superclaude/cli/swarm/commands.py:1938-1948 |
| `except PreflightError` | src/superclaude/cli/swarm/commands.py:1949-1954 |
| first state write | src/superclaude/cli/swarm/commands.py:1992 |
| transport build and its `except` | src/superclaude/cli/swarm/commands.py:2023-2048 |
| `dispatching` state write | src/superclaude/cli/swarm/commands.py:2053-2058 |
| local import of `_from_dict` and the job object | src/superclaude/cli/swarm/commands.py:2066, 2068 |
| lens value used for worker file names | src/superclaude/cli/swarm/commands.py:2244 |
| normal `reduce_wave3` call, final state, completion file (new run) | src/superclaude/cli/swarm/commands.py:2326-2365 |
| `discover_succeeded_slots`, its template half, ambiguity error | src/superclaude/cli/swarm/commands.py:2419, 2469-2522, 2547-2548 |
| `_run_resume_branch` | src/superclaude/cli/swarm/commands.py:2650 |
| resume: delimiters refusal, rebuilt recipe, slot discovery, remaining workers | src/superclaude/cli/swarm/commands.py:2778-2781, 2807, 2810-2819, 2823-2825 |
| resume: transport `except`, old `done.json` removed, recipe use | src/superclaude/cli/swarm/commands.py:2917-2929, 2984-2995, 3029 |
| resume ending | src/superclaude/cli/swarm/commands.py:3140-3168 |
| `_emit_killed_done_sentinel` | src/superclaude/cli/swarm/commands.py:4095 |
| rule names | src/superclaude/cli/swarm/preflight.py:122-149 |
| `PreflightError` | src/superclaude/cli/swarm/preflight.py:228 |
| `emit_env_missing_contract`, its strip, its hand-written values | src/superclaude/cli/swarm/preflight.py:1006, 1075, 1100-1125 |
| folder creation in the job record writer | src/superclaude/cli/swarm/preflight.py:1529 |
| `run_preflight`, close-marker rule, worker count lowered, failure raise, job record written | src/superclaude/cli/swarm/preflight.py:1662, 1842-1859, 1923-1932, 1945-1958, 2012-2014 |
| resume: rebuilt recipe | src/superclaude/cli/swarm/preflight.py:2191-2192 |
| `_resolve_recipe`, `normalize_wave2` and its lookup call | src/superclaude/cli/swarm/normalize.py:236, 489, 537 |
| registered recipe names | src/superclaude/cli/swarm/recipes/__init__.py:183-190 |
| the custom recipe that always raises | src/superclaude/cli/swarm/recipes/custom.py:301 |
| `emit_done_sentinel`, `_render_recommended_next_command`, `reduce_wave3`, default file list | src/superclaude/cli/swarm/reduce.py:383, 448, 536, 646-660 |
| `WorkerResult.index`, `WorkerResult.attempts`, status value `proxy_error` | src/superclaude/cli/swarm/models.py:1117, 1127, 69 |
| output section of the job schema (requires `lens_name`) | src/superclaude/cli/swarm/schema.py:351-360 |

## Dependents

- `discover_succeeded_slots`: production caller `_run_resume_branch` (commands.py:2811); test callers in tests/swarm/test_crash_recovery_e2e.py, tests/swarm/test_resume_crash_recovery.py, tests/swarm/test_raw_retention.py.
- `run_preflight` (swarm): `run_cmd` (commands.py:1944) and `_launch_detached_run` (commands.py:1370). The other `run_preflight` hits under src are different functions (review decide pipeline, git skill script).
- The empty-pool result file keys `reason` and `preflight_failures`: tests/swarm/test_commands_run.py, test_e2e_user_guide.py, test_imm6_atomic_write.py, test_inv007_empty_pool.py, test_inv_suite.py, test_output_confinement.py, test_preflight.py; src/superclaude/skills/sc-bare-review/SKILL.md; docs/swarm.
- Old-behaviour pins: tests/swarm/test_commands_run.py:1039 (cases no-output, no-recipe, transport); tests/swarm/test_custom_prompt_dir.py:76 and 371 (recipe custom-v1); tests/swarm/test_force_relens.py:88 (unregistered recipe name, used by the tests at 383 and 513); tests/swarm/test_tmux_detached.py:789-808 (no `done.json` after a background child without proxy settings); tests/swarm/test_resume_crash_recovery.py:1290-1320 (mode `fresh` expects the older `done.json` during dispatch).
- `expand_lens_defaults` (preflight.py:443) has no caller under src; `materialize_lens_defaults` (preflight.py:343, called at commands.py:1816) returns a copy and does not fill `lens_name` on the job.

## Pre-check

Done after the plan gate (Wave 3 passed: 10 tasks, 5 phases, no checkbox or numbered line, every task has acceptance criteria and a start-state line).

- Files named by the tasks: all 27 exist (19 test files under tests/swarm, 7 documents under docs/swarm, src/superclaude/skills/sc-bare-review/SKILL.md), checked with one `ls`.
- Symbols named by the tasks: all resolve at the lines in the table above. Also read: `launch_detached` (src/superclaude/cli/swarm/tmux.py:138), `Artifacts` (src/superclaude/cli/swarm/models.py:1543), `test_public_surface` (tests/swarm/test_preflight.py:205), `_patch_launch` (tests/swarm/test_tmux_detached.py:517). `_finish_run`, `RULE_FILENAME_TEMPLATE`, `RULE_RECIPE`, `RULE_NEXT_COMMAND_TEMPLATE`, the failed-ending helper and the file-name helper are new.
- Document passages named by Task 9: found by their text at docs/swarm/README.md:147-148, command-reference.md:23 and 45, operator-runbook.md:72, user-guide.md:188, 537 and 540.
- Not confirmed by reading: the exact line of the refusal test in tests/swarm/test_e2e_user_guide.py (the source says 694; Task 6 tells the executor to check it); whether an assertion on `workers_failed == 0` exists (Task 7 says "if one exists").
- Dependents no task names: none found.
