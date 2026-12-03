# Codegraph grounding: TASK-WF-planTheImplement-20261202-214025

## Run state

- index_state: fresh (MCP `codegraph_status`: 4848 files, "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-02T21:40:35Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1103
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1103
- access: mcp (lookup tools listed)
- switch: SUPERCLAUDE_CODEGRAPH_PRIMITIVES unset; no init or index running (`pgrep` empty)
- degraded tokens: none for the run; `graph:unresolved` for the caller row `tests/sweep/test_probes_allowlist.py:1363` (a test function that calls `collect`; call site not read)

## Resolved symbols

Each location was read with Read or Grep in this session before it was named in a task.

| Symbol | Location |
|---|---|
| `run` (CLI command) | `src/superclaude/cli/sweep/commands.py:245`; `_check_root` 73; ledger fallback 274-279; `SweepContext(...)` 281; `probes.collect(...)` 283 |
| `collect` | `src/superclaude/cli/sweep/probes.py:1565` |
| `_worktree_paths` | `src/superclaude/cli/sweep/probes.py:1551` |
| `_orca_reads` | `src/superclaude/cli/sweep/probes.py:1314` |
| `_run_rows` | `src/superclaude/cli/sweep/probes.py:1398` (`known` at 1442, ready Tasks 1443-1453) |
| `_tab_map`, `read_tab_map` | `src/superclaude/cli/sweep/probes.py:957`, `985` |
| `_worker_worktree_path`, `parse_worker_show` | `src/superclaude/cli/sweep/probes.py:539`, `556` |
| `Budget.share_shows` | `src/superclaude/cli/sweep/probes.py:190-217` |
| `SweepContext` | `src/superclaude/cli/sweep/models.py:110-118` |
| `TabMapEntry`, `WorktreeState`, `TranscriptTail`, `OrcaObservation`, `SourceCoverage`, `SweepInput` | `src/superclaude/cli/sweep/models.py:182`, `234`, `167`, `122`, `267`, `275` |
| `_header` | `src/superclaude/cli/sweep/report.py:189` (the `run_source` line is 204) |
| `SweepRoot.worktree` | `tests/sweep/conftest.py:224-229` |
| contract pins | `tests/skills/test_worker_contract.py:782-793`, `824-829`; guide pins `tests/core/test_how_we_work_routing_table.py:1097-1098` |
| `scope.py` | does not exist yet (new file) |

## Dependents

| Changed symbol | Dependents (graph rows, then confirmed) |
|---|---|
| `collect` | `run` (`commands.py:283`); test helpers `_collect` at `tests/sweep/test_probes_allowlist.py:295-297` and `tests/sweep/test_readonly.py:120-123`; one test at `tests/sweep/test_probes_allowlist.py:1363` (graph:unresolved). Signature stays unchanged |
| `_worktree_paths` | `collect` only |
| `_orca_reads` | `collect` only |
| `_run_rows` | `_orca_reads` only |
| `_tab_map` | `collect`, `read_tab_map` |
| `read_tab_map` | `tests/sweep/test_probes_allowlist.py:2754-2761` (public behavior unchanged) |
| `_worker_worktree_path` | `parse_worker_show` (`probes.py:556`); 15 callers of `parse_worker_show`, most in `tests/sweep/test_probes_allowlist.py` (for example 2624 and 2653 test the path from `worker.worktreeId`); behavior must stay identical |
| `SweepContext` constructors | `commands.py:281`, `tests/sweep/test_classify.py:134`, `tests/sweep/test_probes_allowlist.py:290`, `tests/sweep/test_readonly.py:122`, `tests/sweep/test_report.py:134`; new fields have defaults |
| `_header` | `render` in `report.py` (no direct caller row; `render` is at 630) |
| `SweepRoot.worktree` | 46 text matches of `worktree(` or the `worktree ps` fixtures across 7 files under `tests/sweep` (Grep count) |

## Pre-check

Run after the gate passed, read-only, with no new readiness check (index_state fresh, checked_at 2026-12-02T21:40:35Z).

- Files named by the 14 tasks: all existing files exist (the five `src/superclaude/cli/sweep/*.py` modules, `tests/sweep/conftest.py`, `test_probes_allowlist.py`, `test_readonly.py`, `test_report.py`, `test_classify.py`, `test_cli_contract.py`, `test_ledger_input.py`, `tests/skills/test_worker_contract.py`, `tests/core/test_how_we_work_routing_table.py`, `src/superclaude/core/WORKER-CONTRACT.md`, both copies of `HOW-WE-WORK.md`, the three docs, `src/superclaude/commands/sweep.md`, `src/superclaude/skills/sc-sweep-protocol/SKILL.md`). Three files are new by design: `src/superclaude/cli/sweep/scope.py`, `tests/sweep/test_scope.py`, `tests/sweep/test_project_scope.py`.
- Symbols named: `collect`, `_worktree_paths`, `_orca_reads`, `_run_rows`, `_tab_map`, `read_tab_map`, `_worker_worktree_path`, `_show_jobs`, `_read_shows`, `_project_key`, `_inside`, `Budget.share_shows`, `SweepContext`, `_header`, `to_json`, `SweepRoot.worktree`, `RULE_PHRASES`, `_SCOPE_CLAUSES`: all resolve at the lines in `## Resolved symbols` (read, not only graph rows).
- Dependents named in task criteria: `collect` callers (`run`, two `_collect` helpers, one test), `SweepContext` constructors (5 sites), `read_tab_map` test, `parse_worker_show` tests for `_worker_worktree_path`: all real.
- Dependents of touched symbols that no task names: none found. `docs/designs/orchestrator-mode.md:561` is named in Task 14 as deliberately unchanged. `tests/sweep/test_git_config_hole.py` and the other sweep tests that list worktrees are covered by Task 10's run of the whole `tests/sweep/` folder.
- Result: 0 failed checks, 0 unnamed dependents. `graph:unresolved` stays for the one caller row of `collect` at `tests/sweep/test_probes_allowlist.py:1363`.
