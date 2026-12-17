# Tier 1 card (UC-1, pre): revision-5 plan against its source

Spec: `.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/source.md` (the delta source). Tasklist: `.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/TASK-WF-revision5EngineM-20261216-010713.md` (12 tasks, 4 phases).

## Coverage (Step 1B.0)

- Pass 1: 0 parsed requirement ids (the source carries no `REQ-` block, no `T-NNN`; the numbered Design items are prose lines, not ids).
- Pass 2: 32 inferred rows (INF-001 to INF-032, each with a quote and a citation into the source lines 20 to 55), every one matched to at least one task or to the plan's Constraints (INF-013 the paid engine-tick case is a stated non-goal; INF-030 to INF-032 are constraints). `coverage_pct` is null (no parsed denominator); `coverage_pct_union` is 1.0.
- `coverage_degraded: parsed-sparse` (32 inferred > 0 parsed): table-wide pre-filter, no Tier 1 stop may fire.

## Findings (each cites a range that was Read)

- F1. Task 5 (plan lines 81 to 92) and Task 6 (lines 94 to 105) both pass only if Task 7's `LEGACY_NET_CREATE` constant in `tests/paid/harness.py` exists: `create_argv_shape()` in `tests/asks/test_sentinel_pins.py` imports it, and `tests/engine/test_callsite_inventory.py` imports `harness_orca_argvs` from that file. Neither task lists Task 7 as a dependency (Task 5 `Depends on: Task 1, Task 2`; Task 6 `Depends on: Task 3`), so a run in task order has Task 5 and Task 6 acceptance checks that cannot pass before Task 7.
- F2. Task 3 acceptance (plan lines 54 to 66) runs `engine tick --module asks` through a test: the tick controller starts a real worker process, so the test must stub `worker.run_tick` or it would run a real sweep; the criterion does not say so.
- F3. Task 8 (plan lines 122 to 133) also rewrites a test that pins `net.PRECHECK` and `net.PROMPT` by name (`test_contract_names_the_safety_net_job_as_the_installer_defines_it`), which Task 1 removes; Task 8 depends only on Task 3, and the test would fail between Task 1 and Task 8, which is expected, but the plan does not say the contract test file is allowed to fail until Task 8.
- F4. The package names 12 tasks for about 40 files; Task 10 (two guides, about ten places) and Task 12 (three documents plus two copies) are the widest.

## Recommendations

- F1: add `Depends on: Task 7` to Task 5 and Task 6, or move the harness constant into Task 5 (plan lines 81 and 94).
- F2: state in Task 3 that the `engine tick` check stubs `run_tick`.
- F3: say in Task 1 that `tests/skills/test_worker_contract.py` is repaired by Task 8.

## Verdict

Plan covers the source; ordering defects F1 and F3 are non-blocking in the sense that the draft is already in the tree, but they are real. Confidence in the plan as a whole before blind calibration: 0.78.
