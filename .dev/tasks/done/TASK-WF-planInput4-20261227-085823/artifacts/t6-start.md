# Task 6: the start state of the job

Start: an engine tick from cron, a fresh process, no Run bound, `SUPERCLAUDE_UNSTICK_SEND` unset.

- Ids: the session id and terminal handle come from the object `detail.request_loop` of the sweep output of the same tick (`src/superclaude/cli/unstick/module.py`, `_target`).
- Lookups for those ids: 0.
- With the switch unset the job starts no send command: `tests/unstick/test_module.py`, `test_without_this_checkouts_path_nothing_is_sent`. With a candidate it runs check A, which reads (terminal show, one display read, the log), records `would_act` or the failed clause, and sends no key and no message.
- No tick was started on this machine by this task: nothing was installed and the cron line was not read or changed.
