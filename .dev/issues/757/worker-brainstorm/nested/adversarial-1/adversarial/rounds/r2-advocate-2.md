# Round 2 rebuttal: advocate for Variant 2 (opus:analyzer)

## 1. Replies

- **Rule order (A1).** Best case: a rule placed after the S9 clause leaves body hygiene as the only guard. **Conceded.** V2's rule sits after "one naming a report path ... sets S9" (`WORKER-CONTRACT.md:109`). Take V1's position.
- **Fixed `--run` (A1).** Best case: a crontab edit after every rebind breaks "nothing manual". **Conceded.** Take A1's run file and keep V2's mismatch check.
- **Flapping, thin structure, type coupling.** Conceded in R1. Take V1's 2-tick key, V1's modules with V3's separate locks (`issue_watch/dispatch.py:153-168`), and A1's "schema gate on row facts plus `ContractRecord` fields".
- **The guard conflates start with handling (A3).** Best case: a pass that started may die before it handles anything. **Answered, with one fix.** The guard only skips a redundant read; it does not prove handling. Change "a pass started after `observed_at`" to "a pass **completed** after it", where completed means its run-notes line was written. If the pass dies, nothing is acked and the batch replays (`:104-105`), so the replayed wake finds no completed pass and runs one. No event-id store is needed.
- **One-hour wait delays failure detection (A3).** Best case: a watcher that dies just after a check goes unseen for an hour. **Conceded for this change** (section 2).

## 2. Open items

**C-008.** Best case for V3: a crash after a send loses the event. It does not: the baseline moves only after the send exits 0, so that crash gives a duplicate. V3's pending-first retry also blocks collection while sends fail (A3's R1 concession). Agree with A1 R2 (advance after exit 0, `observed_at` in the payload, no resend), plus the "completed" guard.

**Run file.** Best case for fixed `--run`: it can never name the wrong Run.
- **Writer:** the coordinator writes `.dev/sweeps/watch/current-run` (temp file, then rename) after binding or rebinding a Run, before its first wait. This is a new duty, so the WC-16 text must name it.
- **Missing or bad id** (fails `RUN_ID_RE`, like `_check_run_ids`, `cli/sweep/commands.py:87-90`): the tick exits 2, sends nothing and records `outcome=no_run`.
- **Stale:** each pass checks the state's `run` and `last_tick_at`. A wrong Run or a tick older than 15 minutes means: rewrite the file, tell the person once, and run `/sc:sweep` on every timeout until a tick is healthy.

**Which wakes run `/sc:sweep`.** Agree with A1. "The sweep." still runs on every wake and timeout (`:111`), so heartbeat records stay current. `/sc:sweep` runs on a `[coord-watch]` wake (unless the guard applies), on any message other than `heartbeat`, and on every timeout while the watcher is unhealthy. A wake that brings only heartbeats runs none. The new text must keep the pinned phrases "On every coordinator wake", "it is never posted" and "It never stops watching on its own" (`tests/skills/test_worker_contract.py:171-173`).

**Wording before S9.** Take A1's sentence, inserted after the `heartbeat` clause, and add from A3: "and whose payload `run` is the coordinator's current Run; one naming another Run is logged and shown to the person, never applied". This mirrors the quarantine rule at `:107`. Keep V2's body rule (no path, no "complete") as a second guard.

**3600000 ms: follow-up.** The acceptance criterion's "tick" is the scheduled check (`issue-body.md:26`), not the wait timeout. Under the rule above, an empty timeout with a healthy watcher runs no `/sc:sweep` and posts nothing, so 300000 ms already removes the noise. The follow-up (a brief override, `:98`) must state a detection bound.

## 3. Changed positions

| Point | Was | Now | Conf. | Evidence |
|---|---|---|---|---|
| X-004 | V2 | V1 placement, plus V2 body rule and Run check | 85% | `WORKER-CONTRACT.md:107,109` |
| C-010 | V2 | V1/V3, longer wait as a follow-up | 75% | `issue-body.md:26`; `WORKER-CONTRACT.md:98,102` |
| X-005 | V2 | V1/V3 | 75% | same |
