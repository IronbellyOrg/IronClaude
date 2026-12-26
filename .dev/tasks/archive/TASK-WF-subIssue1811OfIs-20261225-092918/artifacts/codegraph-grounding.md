# Codegraph grounding for TASK-WF-subIssue1811OfIs-20261225-092918

## Run state

- index_state: fresh (codegraph_status: 6431 files, 0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-25T09:29:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- access: mcp
- graph tokens: none
- Code state: HEAD 6dbfdbe98 (integration after pull request 1845). Every line number below was read at that commit.

## Resolved symbols

All in `src/superclaude/cli/swarm/commands.py` unless another file is named.

| Symbol | Where | Read |
|---|---|---|
| `auto_inject_guard_option` | line 186 | yes |
| `_resolve_input_mode` | ends at line 1236 (returns the mode name and the job dict) | yes |
| `DETACHED_SPEC_SNAPSHOT_FILENAME` | line 1271 | yes |
| `_launch_detached_run(*, spec_dict, input_mode)` | lines 1274-1394; child argument list at 1353-1362; output folder `mkdir` at 1326; staged file written at 1334-1351; `launch_detached` call at 1367 | yes |
| `run_cmd` | definition at line 1616; its options are declared at lines 1437-1615 | yes |
| `--tui` with `--detached` refusal | lines 1751-1757 | yes |
| `if detached:` branch | lines 1765-1783 (own copies of the target, output and transport overrides at 1773-1778) | yes |
| Option blocks of the normal path | job-is-an-object check 1790-1795; target, output, transport 1796-1801; reviewers 1821-1834; line cap 1844-1847; timeout 1855-1856; label 1866-1870 | yes |
| Output claim and first checks of the normal path | `_claim_active_output` at 1878; `run_preflight(...)` at 1880-1884; refusal printed by `_emit_preflight_failures` and exit `EXIT_INVALID` at 1885-1890 | yes |
| `run_preflight` | `src/superclaude/cli/swarm/preflight.py` line 1656; it fills the prompt fields of the dict it is given from `custom_prompt_dir` (`_apply_custom_prompt_dir`, called at line 1725, defined at 1593), then runs the schema check (`schema.validate_or_raise`, line 1729) | yes |
| `emit_env_missing_contract` | `src/superclaude/cli/swarm/preflight.py` line 1000; writes `return-contract.yaml` into `job.output.dir` when that value is not empty, whatever `output_dir` argument `run_preflight` got (call at lines 1881-1887) | yes |
| `_default_target_loader` | `src/superclaude/cli/swarm/preflight.py` line 1579; reads the target relative to the process folder | yes |
| `custom_prompt_dir` in the job schema | `src/superclaude/cli/swarm/schema.py` line 458 | yes |

Source line numbers versus the code: the sub-issue names the branch at 1760-1778 and the last option block at 1861-1865; after pull request 1845 they are at 1765-1783 and 1866-1870.

## Dependents

- `_launch_detached_run` has one caller: `run_cmd` (codegraph_callers, 1 found; call site read at line 1782).
- `run_cmd` has 110 callers in the graph; all but the package export are tests that start it through Click. The ones that pass `--detached` (Grep for the flag in `tests/`):
  - `tests/swarm/test_tmux_detached.py`: `test_detached_parent_defers_completion_to_actual_child` (line 453; pins `argv[5:7]` as the output argument and `argv[-1]` as the staged file, lines 487-490) and `test_detached_live_cli_child_publishes_completion` (line 522, needs tmux).
  - `tests/swarm/test_tmux_fallback.py`: `test_run_cmd_detached_exits_usage_when_tmux_missing` (line 166; expects exit 2 before anything else when tmux is missing).
  - `tests/swarm/test_non_claude_caller.py`: the detached test near line 540 (real child process, needs tmux; expects the staged file and exit 0).
  - `tests/swarm/test_run_tui_integration.py`: `test_fr3_tui_detached_rejected` (line 88; expects exit 2).
- The staged file name is read by `tests/swarm/test_tmux_detached.py` (lines 317, 490) and `tests/swarm/test_non_claude_caller.py` (line 589).
- Test helpers this plan reuses: `_completion_spec` (line 263), `_child_env` (line 279) and `_assert_completion_bundle` (line 298) in `tests/swarm/test_tmux_detached.py`; `_write_three_files` (line 63) in `tests/swarm/test_auto_inject_guard.py`; `_run_path_spec` (line 615) in `tests/swarm/test_injection_guard_all_paths.py`.

## Pre-check

Checked at 2026-12-25T09:45Z, read-only, same index state (no new readiness check).

- Files the tasks name: `src/superclaude/cli/swarm/commands.py`, `src/superclaude/cli/swarm/preflight.py`, `src/superclaude/cli/swarm/schema.py`, `tests/swarm/test_tmux_detached.py`, `tests/swarm/test_tmux_fallback.py`, `tests/swarm/test_run_tui_integration.py`, `tests/swarm/test_swarm_run_inputs.py`, `tests/swarm/test_commands_run.py`, `tests/swarm/test_auto_inject_guard.py`, `tests/swarm/test_injection_guard_all_paths.py`, `tests/swarm/test_non_claude_caller.py`: all 11 exist.
- Symbols the tasks name: `run_cmd`, `_launch_detached_run`, `_claim_active_output`, `_emit_preflight_failures`, `run_preflight`, `emit_env_missing_contract`, `_completion_spec`, `_child_env`, `_write_three_files`, `_recorded_run_prompt` and the four dependent tests: all resolve at the cited lines.
- `run_cmd.params` holds 15 names (read by importing the command): the three sets of Task 5 name exactly those 15, each once.
- Dependents of the touched symbols that no task names: none found. `_launch_detached_run` has the one caller; the staged file name is read only by the two test files listed above, and Task 4 names both.
- Count: 5 tasks, 11 files, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
