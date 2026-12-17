# Codegraph grounding

This package replaces TASK-WF-buildIncrementC1-20261214-140843 (regenerate route, one regeneration). The grounding of that run is in its archived package: `.dev/tasks/archive/TASK-WF-buildIncrementC1-20261214-140843/artifacts/codegraph-grounding.md`. No new readiness check is run (one per run).

## Run state

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-14T14:09:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- access: Read, Grep, Glob and test -e only (the floor).

## Resolved symbols

Same as the archived package's record, plus these read for the regeneration (Read or Grep, 2026-12-14):

- `tests/skills/iteration_clickup/test_api_facts.py:191-227` `scan_fixtures` (scans `recorded/*.json`, needs `index.json` entries, strict id rule); line 516 `BUILT_VERBS`; line 679 the raw-guard negative.
- `tests/skills/iteration_plan/conftest.py:22-23` (`sys.path.insert` and `from lib import config, gh` at collection) against `tests/skills/iteration_clickup/loader.py` (`_prepare`, `load_api`, `load_iterclick`): reproduced the collision (`No module named 'lib.clickup_api'` collecting both folders).
- `tests/skills/test_iteration_plan_protocol.py:45-53` `DENY_NAMES` (holds `ironflow`, `ironclaude`) against `src/superclaude/skills/sc-iteration-clickup-protocol/data/api-surface.json:36` (the work-report note names a repository).
- `PLANSKILL/scripts/iterplan.py:834-896` `_worker` (takes `--wave`, no step, caller run or cleanup form).

## Dependents

Unchanged from the archived record, plus: the new Task 1 (loader isolation) touches `loader.py`, which every C-0 test module imports (`test_probe_read.py`, `test_api_facts.py`, `test_clickup_api.py`, `test_request_parity.py`, `test_guard.py`, `test_live_smoke.py`).

## Pre-check

Run in the same step as the regeneration gate: every existing file the plan names was checked by the first run's pre-check (30 of 30 present); the files first named here (`tests/skills/iteration_plan/test_replay_fixture.py`, `tests/skills/iteration_plan/replay_data.py`, `tests/skills/iteration_plan/conftest.py`, `tests/skills/iteration_clickup/loader.py`) were listed earlier in this session.
