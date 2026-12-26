# Task 3: how long the sweep job takes, and what the helper log read adds

## Sweep job durations in the engine state on this host, before the change

Read on 2026-12-25 from the two `sweep/state.json` files under
`/home/coder/.local/state/superclaude/engine/<root-key>/`. The engine that wrote them is the
installed one, which does not hold this branch's change. `duration_s` is `finished_at` minus
`started_at`, the same way `src/superclaude/cli/engine/worker.py` (`_summary`) computes it.

| Root key (first 8) | status | reason_code | started_at | finished_at | duration_s |
|---|---|---|---|---|---|
| 3c97a012 | degraded | coverage_incomplete | 2026-12-25T09:04:02Z | 2026-12-25T09:05:33Z | 91.0 |
| e2430b75 | success | none | 2026-12-25T09:02:02Z | 2026-12-25T09:02:07Z | 5.0 |

Each state file holds only the last run, so these are two values, not a series.

The first row matters: on that checkout the sweep already ran into its own time limit of 90
seconds (`Budget.total_s` in `src/superclaude/cli/sweep/probes.py`) before this change, and ended
with incomplete coverage. The helper log read uses the same limit and adds no time to it. When
the limit is reached, helper logs are counted as not read and the `helper logs` source row says
so; a session whose helper logs were not read cannot get the value `helper_hung`.

## Fixture scan: 30 sessions with 20 helper logs each

Test: `tests/sweep/test_api_retry.py::test_thirty_sessions_with_twenty_helper_logs_each_are_read_inside_the_time_limit`.
It reads 30 session logs and their 600 helper logs with the sweep's own `Budget()` (90 seconds)
and asserts the limit was not reached, all 30 logs came back, each with 20 helper runs, and no
`helper logs` source row was written.

Result on this host, 2026-12-25: passed; the test call took 0.11 seconds (`pytest --durations`).
Each session log holds one record and each helper log two, so this measures the listing and opening of 630 files, not
the reading of large logs; each helper log read is capped by the limits of Task 2.
