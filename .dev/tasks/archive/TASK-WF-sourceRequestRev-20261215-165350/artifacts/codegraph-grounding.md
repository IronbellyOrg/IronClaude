# Codegraph grounding

## Run state

- index_state: fresh (`codegraph_status`: 4696 files indexed, 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-15T16:38:45Z)
- checked_at: 2026-12-15T16:40Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
- access: MCP tools `codegraph_status`, `codegraph_search`, `codegraph_callers`
- tokens: none

## Resolved symbols

- `Run` class: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:78` (`__init__` at 79 sets `self.path`)
- `build_tasks`: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:293`
- `E-ITER-USAGE` is raised by `scripts/iterplan.py` at lines 310, 370, 379 and 405 and named in `scripts/lib/closeout.py:31` (`NO_BLOCK`); it is in no table of the skill yet

## Dependents

- `Run` (instantiated): `create_run` (`state.py:118`) and `open_run` (`state.py:108`); both go through `Run.__init__`, so one change there reaches every verb.
- `build_tasks`: one caller, `build` in `scripts/lib/workmap.py` (the call is at line 524 on this checkout; the graph row gives the caller's definition at 443, the call site was confirmed by Grep).
- `tests/commands/test_iteration_plan_command.py:13` imports `DENY_BRANCHES, DENY_NAMES` from `tests/skills/test_iteration_plan_protocol.py`; the ClickUp skill's tests import eight names from the same file (`DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`).

## Pre-check

Read-only check of the plan against the tree (Glob, Grep and the three codegraph lookups above):

- Files named by tasks all exist: the three state, driver and preflight tests, `test_map.py`, the return contract test, the command test, the design page, the guard script (at `src/superclaude/hooks/scripts/iterplan-worker-guard.sh`, corrected in the plan from a path relative to the skill folder), and all `scripts/lib` modules named.
- Symbols resolve: `Run.__init__` (`state.py:79`), `build_tasks` (`workmap.py:293`, one caller `build`), `DEFAULT_RUN_ROOT` (`config.py:21`), `CHECKS` over `MAP-1` to `MAP-26` (`mapcheck.py:623`), the selection rule markers (trailing `# n` comments such as `selection.py:143`), `assign_rules` and `split_rules` (keys of `data/vocabulary.json`, lines 344 and 353, corrected in the plan from `assignment.py`).
- Dependents no task names: `closeout.py:31` lists `E-ITER-USAGE` in `NO_BLOCK` (Task 3 names it); the guard tests `tests/hooks/test_iterplan_guard_lists.py` and `tests/hooks/test_iterplan_worker_guard.py` read the guard script and are run in Task 16.
- Count: 16 tasks, 7 phases; 2 path corrections made before the review.

## Regeneration note

This package is the regenerated plan (route `regenerate`, Wave 4R) of the archived package `TASK-WF-sourceRequest-20261215-163956`. The readiness check above was made once for the run and is not repeated. Facts re-checked by Grep and Read while regenerating: `origin/integration` holds no file of the skill folder; `docs/user-guide/commands.md` lines 545 and 636 say the command has no `--unattended` mode; `E-ITER-CYCLE` is raised in code only at `scripts/lib/themes.py:303`; `assign_rules` and `split_rules` are keys of `data/vocabulary.json` and the slugs are literals in `assignment.py`; `lanes_for` is at `workmap.py:133` and `sort_tuple` at `workmap.py:103`; `GUARD_SHA256` is at `workers.py:41` and compared at `workers.py:170`.
