# Codegraph grounding for TASK-WF-designSpecR1-20261222-230129

This package regenerates `TASK-WF-designSpec-20261222-214430` (route `regenerate`, first review: 7 blocking, 5 medium, 2 note). The resolved symbols and dependents below were carried over from that package and re-read where a changed task names them.

## Run state

- index_state: fresh
- checked_at: 2026-12-22T23:01:20Z (one `codegraph_status` call for this run, 0 added / 0 modified / 0 removed)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1099
- access: mcp (search, node, callers, callees, impact and files are listed)
- degraded tokens: none
- note: the same index was also read earlier in this session by the design step (`design-spec.md`, "Grounding" line); that was a separate command run.

## Resolved symbols

All were located by `codegraph_search` or `codegraph_node` in the design step of this chain and the cited range was read before it was quoted (see `./source.md`, section 12.1, which lists each name with its file and line). Names this plan relies on:

- `src/superclaude/cli/observe/sweepfile.py`: `SweepRead` (line 73), `find_sweep_dir` (120), `parse_sweep` (268), `read_sweep` (317).
- `src/superclaude/cli/observe/collector.py`: `_read_sweep` (244).
- `src/superclaude/cli/observe/view.py`: `View` (373), `build_view` (1324).
- `src/superclaude/cli/observe/render.py`: `_frame` (263), `_plain_ledger` (1131), `MIN_LEDGER_ROWS` (1169), `_framed_ledger` (1172), `_compose` (calls `_framed_ledger`, line 1260).
- `src/superclaude/cli/observe/terminal.py`: `GLYPHS` (30), `MIN_WIDTH`, `LINE_WIDTH`, `FULL_WIDTH` (21 to 24).
- `src/superclaude/cli/sweep/models.py`: `PackageRecord` (329), `WorktreeState` (339).
- `src/superclaude/cli/sweep/probes.py`: `_stable` (793), `_package_active` (1315), `_worktree_state` (1270), `_read_worktree` (1402), `read_worktree` (1433), `collect` (2050).
- `src/superclaude/cli/sweep/report.py`: `to_json` (1063).
- `src/superclaude/cli/sweep/module.py`: `output_step` (99), `quiet_step` (217), the module `output` method (304), `SPEC` (406).
- `src/superclaude/cli/sweep/contract.py`: `WATCH_CONSUMED_FIELDS` (50), `QUIET_FINGERPRINT_FIELDS` (73).
- `src/superclaude/cli/sweep/scope.py`: `project_scope` (73).
- `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`: `_TASK_HEADING` (68).
- `src/superclaude/contracts/__init__.py`: the only file in `src/superclaude/contracts/`.

## Dependents

Callers and dependents of the symbols the tasks change. A caller row is a lead, so the tasks name these as dependents that must keep working, not as confirmed call sites.

- `to_json` (`sweep/report.py:1063`): the files that call the sweep `to_json` are `tests/sweep/test_report.py`, `tests/sweep/test_terminal_ask.py`, `tests/sweep/test_classify.py`, `tests/asks/test_asks.py` and the sweep module's output path through `commands.to_json` (`sweep/module.py:120,320`); `tests/sweep/test_cli_contract.py` has no `to_json(` call but pins the JSON key set through the real collect (`test_cli_contract.py:1110-1132`, `GOLDEN_V1` at 1014) and is edited by Task 9. The earlier "48 callers" was a count of the 48 files that contain any `to_json(` (195 lines, most of them other classes), not of sweep callers. The new `progress` key must leave every earlier key unchanged when facts are absent.
- `_failed_worktree` (`sweep/probes.py:1439`): reached from the four early exits of `_read_worktree` at `probes.py:1411, 1416, 1421, 1427` (Task 6 attaches unknown facts there); `Budget` (`probes.py:190`) carries the per-collect memo (Task 7).
- `find_sweep_dir` (`observe/sweepfile.py:120`): `read_sweep` (`sweepfile.py:317`), the collector's `_read_sweep` (`collector.py:244`), tests `tests/observe/test_sweepfile.py:685` and `tests/observe/test_collector.py:874`.
- `_read_worktree` (`sweep/probes.py:1402`): `collect` (`probes.py:2050`) and `read_worktree` (`probes.py:1433`).
- `build_view` (`observe/view.py:1324`): 109 callers, mostly tests (`tests/observe/test_view.py`, `test_session.py`, `test_export.py`, `test_snapshot_schema.py`, `test_golden_contract.py`, `test_deep_nesting.py`, `test_sweep_join.py`) and two scripts under `.dev/issues/409/visual-parity/`.
- `_framed_ledger` (`observe/render.py:1172`): `_compose` (`render.py:1260`) and `tests/observe/test_render.py:2421`.
- `SweepRead` (`observe/sweepfile.py:73`): impact reaches `sweepfile.py`, `collector.py`, `observe/commands.py` and about 30 observer test files (for example `test_sweepfile.py`, `test_collector.py`, `test_export.py`, `test_sweep_join.py`, `test_sweep_labels.py`, `test_render.py`, `test_view.py`).
- `WorktreeState` (`sweep/models.py:339`): built in `_worktree_state` (`probes.py:1270`), read by `classify.py`, `report.py`, and constructed by test helpers (`tests/sweep/test_report.py:219`, `tests/sweep/test_classify.py:2276`, `tests/asks/test_asks.py:1941`).
- Existing quiet-tick tests: `tests/sweep/test_quiet_publication.py`; the watch contract pin: `tests/sweep/test_watch_contract.py`.

## Pre-check

Advisory, read-only; the plan file was not edited by this step. Checked 2026-12-22 after the plan passed the gate.

- Files named by the 16 tasks that already exist: every existing path in the check was found, 0 missing (sweep, observer, test, doc and skill files, plus the plugin mirror of the ledger reference); files the plan creates (`src/superclaude/contracts/progress.py`, `src/superclaude/contracts/progress.schema.json`, `tests/test_progress.py`) do not exist yet, as intended.
- Symbol lines quoted in the tasks: `collect` (`probes.py:2050`), `_stable` (`probes.py:793`), `output_step` (`module.py:99`), `quiet_step` (`module.py:217`), `SPEC` (`module.py:406`), `WorktreeState` (`models.py:339`), `to_json` (`report.py:1063`) resolve at those lines; the two `ledger-grammar-block` markers exist at `refs/ledger.md:92` and `:100`.
- Dependents named in the tasks are real (callers listed above). Dependents of a touched symbol that no task names: `tests/engine/test_worker.py:302` calls `parse_sweep` (Task 11 runs `tests/observe`, not `tests/engine`); two scripts under `.dev/issues/409/visual-parity/inputs/tools/` call `build_view` (outside the shipped package); `read_worktrees` in `src/superclaude/cli/coord_standing/owned.py:140` shares a name with `read_worktree` but is a different function. The executor should also run `uv run pytest tests/engine/test_worker.py -q` after Task 11.
- Not checked: `src/superclaude/cli/observe/commands.py` lines 102 to 104 and 529 to 530 (Task 12 opens them), `probes.py:1992`, and live rendering.
- Revision 1 additions checked: `src/superclaude/cli/observe/collector.py` (`_read_sweep` at line 244, now edited by Task 11), `tests/sweep/test_cli_contract.py:1014,1110-1132` and `tests/observe/test_render.py:2421-2447` exist and were read; the nine `^` pattern lines of `ledger.md` are at lines 24, 38, 57, 71, 102, 103, 242, 243 and 244.
- Counts: 16 tasks, 7 phases, 6 of 6 acceptance IDs on `Covers:` lines, 5 `Start state` opt-out bullets, 0 unnamed required files.
