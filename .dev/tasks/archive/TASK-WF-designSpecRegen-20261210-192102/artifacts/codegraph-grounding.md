# Codegraph grounding: TASK-WF-designSpecRegen-20261210-192102

## Run state

- index_state: fresh (`codegraph_status`: 5305 files, 0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-10T19:22:15Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1172
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1172
- access mode: MCP
- graph tokens: none
- Context: regenerate route of Wave 4R for TASK-WF-designSpec-20261210-133600 (review report `.dev/reflect/pre-designSpec-20261210133925/REPORT.md`).

## Resolved symbols

The new source names the same files and symbols as the superseded package's source (sections 1 to 15 are unchanged; section 16 adds review findings and no new code symbol). Resolutions carried from `.dev/tasks/to-do/TASK-WF-designSpec-20261210-133600/artifacts/codegraph-grounding.md`, with the index unchanged since:

| Source name | Resolved | How |
|---|---|---|
| `NO_SOURCE_TOKEN` | `src/superclaude/cli/observe/view.py:127` | codegraph_search, then the line was read |
| `build_question_argv` | `src/superclaude/cli/observe/adapter.py:186` | codegraph_search |
| `bind_run` | `src/superclaude/cli/sweep/probes.py:472` | codegraph_search |
| `_questions_dict`, `snapshot_dict` | `src/superclaude/cli/observe/export.py:167`, `:192` | codegraph_node symbolsOnly, then Read 96-235 |
| Files named by the source | `src/superclaude/cli/observe/{view,render,export,parse,sweepfile}.py`, `src/superclaude/cli/sweep/{report,classify}.py`, `docs/user-guide/observer.md`, `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md` | `ls`, all exist |

## Dependents

No source symbol is changed: the plan changes no product code (source section 1; spec NFR-007). The only possible repository edit beyond the two new evidence files (now under this package's `artifacts/evidence/`, source section 16) is a document line in `docs/user-guide/observer.md`, which has no code dependents. Tests pinning on-screen wording (`tests/observe/golden_release1_surface.json`, `tests/observe/test_view.py`, `tests/observe/test_render.py`) read code strings, not the guide.

## Pre-check

- Files named by tasks: all exist (`src/superclaude/cli/observe/{view,render,export,parse,sweepfile,adapter}.py`, `src/superclaude/cli/sweep/{report,classify}.py`, `docs/user-guide/observer.md`, `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md`, `/opt/uv/tools/superclaude/uv-receipt.toml`). The two evidence files and `artifacts/evidence/` are new outputs.
- Symbols named by tasks resolve (lines re-read on 2026-12-10): `NO_SOURCE_TOKEN` at `view.py:127`; the read-path templates at `adapter.py:29-36`; `_questions_dict` at `export.py:167`.
- Dependents of touched symbols: none; no task changes a symbol.
- Count: 11 tasks, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
