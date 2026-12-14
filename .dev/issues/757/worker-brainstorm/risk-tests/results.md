# Issue #757: risk test results (run 2026-11-24, before any build)

Plan and pass lines were fixed first in `PLAN.md` (same folder). Raw outputs for every run are in `raw/`; scripts in `scripts/`. Nothing under `src/` or `tests/` was touched; no commit, no GitHub action. Live actions: one scratch Run was created, 9 test messages were delivered to it (6 more cron sends were refused), and one temporary crontab line was installed twice and removed twice (the crontab was verified byte-identical to its backup each time, `raw/crontab.before`).

## Summary

| Test | Risk | Runs | Result |
|---|---|---|---|
| T0a | A send wakes a waiting coordinator (wait types include `status`) | 3 | **PASS 3/3**, woke in 0.4 s |
| T0b | The owner's current wait command (no `status`) still sees the wake | 3 | **Wake missed 3/3** (the risk is real); the message stayed unread |
| T0c | An unacked delivery replays | 3 | **PASS 3/3**, same delivery id |
| T0-cron | A real cron job can send the wake | 3 + 3 | **FAIL without `--from` (6 of 6 sends refused); PASS 3/3 with `--from`** |
| T1 | A headless process can run the collection | 6 | **PASS 6/6** with both binaries, 14 to 20 s |
| T2 | The fingerprint stays quiet when nothing changed | 6 quiet + 3 spaced | **PASS when quiet (6/6 identical)**; **pass line missed in the spaced runs**, see below |
| T3 | Schedule and health-limit arithmetic | 3 seeds | **15-minute limit FAILS in 1 of 3 seeds; 25 minutes PASS 3/3** |
| M1 | Cost of one empty tick today | 2 transcripts | Measured; see below |

## T0: live wake (scratch Run `run_1a2a6c5f7847`)

Raw: `raw/t0-all.jsonl`, `t0-trial-{1,2,3}.json`, `t0-cron-v1-*`, `t0-cron-v2-with-from.json`.

- **T0a (3/3).** A send from a detached process with an empty, cron-like environment woke a waiting `check --wait` (types include `status`) in 0.4 s, the same time the send itself took. Subject, body and payload arrived intact.
- **T0b (3/3 miss).** With the owner's current types (`worker_done,escalation,question`) the wait ran to its 30 s timeout with count 0, although a `status` message had been sent at +3 s. The message stayed in the inbox. So the owner's wait command would not hear the watchman. This confirms the earlier finding with a measurement.
- **T0c (3/3).** A plain `check` twice returned the same delivery id both times. A wait started while a delivery was waiting returned at once (0.2 s, count 1). This settles the earlier UNVERIFIED item "`check --wait` returns at once when an unacked delivery is waiting".
- **T0-cron, first try (0 of 3 woke, 6 of 6 sends refused).** The real cron daemon ran the send every minute. Every send failed with `no_active_sender_terminal`: "Could not determine the sender terminal ... Pass --from with your own terminal's handle ... or run the command inside a live Orca terminal with ORCA_TERMINAL_HANDLE set." (`raw/t0-cron-v1-cron-log.txt`). The earlier stripped-environment test had worked only because that process was still traceable to this terminal.
- **T0-cron, with `--from <handle>` (3/3).** The cron-sent messages arrived at :01 of each minute (13:16:01, 13:17:01, 13:18:01) and each woke the waiting check. The sender shown on each message is the handle given in `--from`.
- **What this means.** The watchman must send with `--from <the coordinator's own terminal handle>`. Coordinator terminals have `ORCA_TERMINAL_HANDLE` set (checked in this terminal), so `coord-watch set-run` can record it next to the Run id. Because the message then looks like it came from the coordinator itself, the receiving rule cannot trust the sender. It has to check the payload `source`, `version`, the Run and the event id (already in the design).
- **Not covered.** The coordinator's real wait (Claude session handling the message) was not exercised, only Orca's delivery. Messages from a handle that is not the Run's coordinator were not tested.

## T1: headless collection (the exact code path a tick would use)

Raw: `raw/t1-summary.jsonl`. Environment: empty except cron's PATH, HOME, SHELL, LOGNAME; no terminal; stdin closed; new session. Target: the coordinator's real Run (read-only).

| Binary | Run 1 | Run 2 | Run 3 | Orca calls |
|---|---|---|---|---|
| shim (`.../linux-orca-cli-shim/orca`) | 14.2 s | 14.6 s | 14.3 s | 54 each |
| `orca-ide` | 20.5 s | 14.6 s | 14.6 s | 54 each |

All 6 runs: exit 0, `orca_available` true, 25 worktrees, 70 Orca rows, no errors. **Both binaries work headless**, so the earlier worry about `orca-ide` under cron is closed for reads. A tick costs 14 to 20 s, well inside the 90 s probe budget and the 120 s outer timeout.

New finding: this Run already has 70+ dispatches and the sweep's read budget allows 50 `worker-show` calls. 20 to 23 sources came back `unscanned` and the summary field `bound_reached` is 20, 21 and 23 in the three spaced runs (it is a count, not a yes/no). The watchman would be blind to about a third of the workers in this Run unless the budget is raised for its tick.

## T2: does the fingerprint stay quiet?

Raw: `raw/t2-*`, `t2-diff*.jsonl`, `t2-v2.json`.

- **Quiet periods.** In the 6 T1 runs (about 3 minutes apart, nothing dispatched), the proposed wake fingerprint was identical 6 of 6 (`36214aba1ebdcf7b`), while the full facts (transcript rows, 222 to 226 rows) did move (`all_digest` took 3 values). So the design's split between wake facts and quiet facts works.
- **Three runs 90 s apart: pass line missed, for two reasons.**
  1. **Real changes.** The live coordinator dispatched new workers in those minutes (Orca rows 70, 71, 73). A new row is exactly what should wake.
  2. **Noise from the probe budget.** The field `safe_to_close.worktree` flipped between "no" and "could not determine" 4 times (3 of them on a row whose `worker-show` source was cut by the probe budget), and the per-dispatch source names plus `bound_reached` change whenever a dispatch is added.
- **Fix, checked offline** (`raw/t2-v2.json`): drop `safe_to_close.*`, `bound_reached` and the per-dispatch source names from the wake fingerprint. The corrected fingerprint is identical in all 6 quiet runs and in t2-1, and differs in t2-2 and t2-3 only because rows were added. This was recomputed from the saved facts, not re-collected, and the flips only occurred in runs that also had a real new row, so their false-wake effect on its own is not proven. Re-test after the build, with `Budget(shows=...)` raised.

## T3: schedule and health arithmetic (seeds 1, 2, 3; 7 simulated days; 2 percent of ticks missed; coordinator checks every 3 minutes)

Raw: `raw/t3-runs.jsonl`.

- `*/11 * * * *` in cron fires at minutes 0, 11, 22, 33, 44, 55, so the gaps are 11, 11, 11, 11, 11 and 5 (6 ticks an hour, not 5.45). A minute-by-minute entry with a "run only if 11 minutes passed" stamp gives exactly 11 every time.
- False "watchman is dead" rate for a stamp-gated 11-minute watchman:

| Health limit | Seed 1 | Seed 2 | Seed 3 | Pass line (under 1 percent in all 3) |
|---|---|---|---|---|
| 15 minutes | 1.10 % | 0.83 % | 0.89 % | **Fail** (seed 1) |
| 25 minutes | 0.06 % | 0 % | 0 % | **Pass** |
| 33 minutes | 0 % | 0 % | 0 % | Pass |

- Time to notice a really dead watchman (mean, worst case): 15 min: 11.5 and 18; **25 min: 21.5 and 28**; 33 min: 29.5 and 36 minutes.
- Conclusion: use 25 minutes. A dead watchman is noticed in about 22 minutes on average, 28 at worst.

## M1 to M4: cost and reliability

Raw: `raw/m1-ticks.jsonl`.

**M1, what one empty in-session tick costs today** (measured from two coordinator transcripts; only counts and token numbers were read):

| Session | Empty ticks | Span | Per tick: output | Per tick: fresh input | Per tick: re-read from cache |
|---|---|---|---|---|---|
| Coder coordinator | 404 | 74.5 h (up to 236 in one day) | 126 | 892 | about 470,000 |
| IronClaude coordinator | 23 | 14 h | 203 | 395 | about 327,000 |

**Reading:** the printed text is tiny (126 to 203 tokens). What dominates is that every model turn re-reads the whole conversation, 330,000 to 470,000 tokens from the cache. Any model turn costs about that much, whether it prints anything or not.

**M3, turns an hour** (empty ticks measured at 1.6 to 5.4 an hour; the rest is arithmetic from the owner's answers, assuming a silent timeout turn re-reads a context of the same size, which is UNVERIFIED):

| Setup | Model turns an hour while idle | Cache re-read an hour (about 330,000 to 470,000 per turn) |
|---|---|---|
| Today, measured empty ticks | 1.6 to 5.4 | 0.5 to 2.5 million |
| Owner's answers: 3-minute wait + narrowed prompt every 10 minutes | 20 + 6 = 26 | 8.6 to 12.2 million |
| 5-minute wait + narrowed prompt | 12 + 6 = 18 | 5.9 to 8.5 million |
| 3-minute wait, prompt retired | 20 | 6.6 to 9.4 million |
| 60-minute wait while idle + narrowed prompt | 1 + 6 = 7 | 2.3 to 3.3 million |
| 60-minute wait while idle, prompt retired | 1 | 0.3 to 0.5 million |

**The answer to "savings":** with a 3-minute wait the design removes the printed noise but makes the model read its context about 5 to 16 times as often as today's measured ticks (26 turns an hour against 1.6 to 5.4). It does not save tokens. Tokens fall only if the coordinator waits long while idle and the narrowed prompt is retired or made rarer.

**M2:** a watchman tick is 14 to 20 s and 54 read-only Orca calls, no model.
**M4:** reliability counts are in the summary table above.

## Design changes forced by these results

1. The wake is sent with `--from <coordinator handle>`; `set-run` records `{run, generation, coordinator handle}` (T0-cron).
2. The wake rule checks payload `source`, `version`, Run and event id, never the sender (T0-cron).
3. The owner's wait command must be replaced by one that includes `status` (T0b). Until then a wake sits unread.
4. Health limit 25 minutes, not 15 (T3). Stamp-gated 11-minute cadence, not `*/11` (T3).
5. Wake fingerprint drops `safe_to_close.*`, `bound_reached` and per-dispatch source names (T2); the watchman raises its `worker-show` budget above the Run's size (T1/T2).
6. Use the shim or `orca-ide` for the tick; both work headless (T1).
7. Reconsider the 3-minute wait while idle (M3).

## Left over and still UNVERIFIED

- A Claude coordinator session reading the new rule (deferred, swept, health check). Orca delivery is proven; model behaviour is not.
- Messages sent from a handle that is not the Run's coordinator.
- Whether a quiet coordinator turn costs as much as an empty tick (assumed equal in M3).
- The corrected fingerprint was recomputed offline, not re-collected.
- Left behind: the scratch Run `run_1a2a6c5f7847` (9 acked-or-readable test messages; there is no delete command), and this terminal is now bound to it (`run-current` shows it). The managed crontab is unchanged.
