# Task 4: how long the writer's whole run takes while reads.jsonl.lock is held

Test: `test_writer_appends_while_the_lock_is_held` in `tests/hooks/test_freshness_state.py`. The test holds `reads.jsonl.lock` for the writer's whole run and prints `writer_run_seconds=<n>`: the time from starting `freshness-post-read.sh` to its exit, as the test process measures it.

Command, run five times on 2026-12-25 after the Task 4 change:
`uv run pytest tests/hooks/test_freshness_state.py -q -rP -k 'overlap or writer_appends'`

| Run | writer_run_seconds | Result of the selected tests |
|---|---|---|
| 1 | 0.536 | 3 passed |
| 2 | 0.537 | 3 passed |
| 3 | 0.538 | 3 passed |
| 4 | 0.547 | 3 passed |
| 5 | 0.544 | 3 passed |

Highest measured time: 0.547 seconds. The recorder is registered with a limit of one second (`src/superclaude/hooks/hooks.json:173-174`). Every measured time is under one second, so the stop rule of Task 4 ("a measured time of one second or more is a reason to stop and ask") did not fire.

Limits of this measurement: five runs on one machine. Of the 0.54 seconds, 0.5 is the writer's wait for the lock; the rest is the script's own work. The time is this long only while a trim holds the lock; without a holder the writer does not wait.
