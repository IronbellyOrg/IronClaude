# Round 2 rebuttal: advocate for Variant 1 (opus:architect)

## 1. Replies to criticisms of Variant 1

- **Same-file locking (A3).** Best case: `flock -n` and an in-process lock on one file contend. **Conceded, and worse than stated:** the tick's own `flock` meets the cron line's lock, so every tick exits `locked`. The issue watcher uses two files, `~/.aidev/issue-watch.lock` on the cron line and `run-all.lock` in-process (`issue_watch/dispatch.py:154-166`). Take V3's separate locks.
- **Report-file confirmation and resend (A2, A3).** Best case: a hand-run `/sc:sweep` confirms falsely. **Conceded; drop both.** A Delivery is "replayed until `--ack`" (`WORKER-CONTRACT.md:104`), so a sent wake is not lost.
- **Dirty flags, contract fields, state path (C-005, C-006, C-001).** Conceded in R1. For contracts, keep the schema gate on row facts and add `ContractRecord` fields from `SweepResult` in one function.
- **Run-file writer unspecified (A3).** Best case: explicit `--run` is less ambiguous. **Answered below:** a fixed `--run` needs a crontab edit after every rebind, against "nothing manual".

## 2. Open items

**C-008.** Best case for V3: a crash after a successful send loses the event. Under advance-after-send, that crash keeps the old baseline, so the next tick resends: a duplicate, not a loss. Only a change reversed before the next tick slips through, which A-005 accepts. Position:
- Advance the baseline only when the send exits 0.
- Put `observed_at` in the payload.
- On the receiving side, skip `/sc:sweep` when a pass started after `observed_at` (V2).
- The existing one log line per message ID (`:105`) covers replay. No event-id store.

**Run file.** Best case for fixed `--run`: no wrong Run.
- **Writer:** the coordinator writes `.dev/sweeps/watch/current-run` right after it binds or rebinds a Run, before its first wait. The watcher only reads it.
- **Missing or invalid file** (checked with `RUN_ID_RE`, `commands.py:90`): the tick exits 2, sends nothing and records `outcome=no_run`.
- **Stale file:** a tick is healthy only when its recorded `run` is the coordinator's Run and its outcome is `unchanged` or `woke`. Otherwise the coordinator rewrites the file, tells the person once, and runs `/sc:sweep` on each timeout until a healthy tick.

**Which wakes run `/sc:sweep`.** Best case for every wake: fresher views. But the watcher reports every change.
- "The sweep." runs on every wake and timeout, unchanged (`:111`).
- `/sc:sweep` runs on a `[coord-watch]` wake (unless the guard applies), on any message other than `heartbeat`, and on every timeout while the watcher is unhealthy.
- A wake that brought only heartbeats, and an empty timeout with a healthy watcher, run none.

**Rule at `:109`.** Best case for V2: a clean body is enough. But nothing on the receiving side checks the body. Insert right after the `heartbeat` clause, before "a `status` carrying an ack line":

> a `status` whose subject starts `[coord-watch]` and whose payload `source` is `coord-watch` is a scheduler wake, checked before every other `status` rule: it is logged and starts the WC-16 pass, never goes to the ack rules, never sets S9 whatever its body says, and is never an ack, a completion, a stall proof or proof of any worker's state;

Keep V2's body rule (no path, no "complete") as a second guard. A forged prefix gains a worker one read pass, nothing more.

## 3. Changed positions

| Point | Was | Now | Conf. | Evidence |
|---|---|---|---|---|
| C-008 | V1 | V2, without V1's resend | 75% | `WORKER-CONTRACT.md:104` |
| C-011 | V1 | V1 run file plus V2 mismatch check | 70% | `probes.py:397-407` |
| S-002 | V1 | V1 with V3's separate locks | 80% | `dispatch.py:154-166` |
