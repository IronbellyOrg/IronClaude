# Issue #757: owner answers, risk reasoning and test plan (written before any test ran)

Date: 2026-11-24. Nothing in this plan builds the feature. All scripts live in this folder or in `/tmp`; no source file under `src/` or `tests/` is touched.

## 1. Owner answers recorded (chat, 2026-11-24)

| # | Question | Answer | Consequence for the design |
|---|---|---|---|
| 1 | Install path | a: the managed crontab template | The cron line goes in through the Coder template, not by hand. A Coder issue is needed; not part of this repo. |
| 2 | Wait | "3 minutes with watchman every 11 minutes" | Read as: the coordinator's wait timeout is 3 minutes (not 5), and the watchman runs every 11 minutes (not 5). See section 2 for what this changes. |
| 3 | In-session recurring prompt | b: narrow it | Keep ListAgents, PR check and `notify_when_idle` renewal; it prints nothing when nothing is new. Criterion 1 is read as "the scheduled check", not "the whole session". |
| 4 | Idle cost | a: accept; plan and measure savings and reliability | Section 4 is the measurement plan; section 5 runs the parts that can run now. |
| 5 | Live test | Think through 3 other risks, devise tests, run each 3 times, record before building | Section 3 and 5. The live wake test (T0) is run as the original question 5, plus 3 other risks (T1 to T3). |

## 2. What the new numbers change (reasoned before testing)

1. **Idle turns go up, not down.** A 3-minute wait is 20 timeouts an hour. The earlier figure of about 12 an hour assumed 5 minutes. Savings versus today's 6 prompt turns an hour are therefore not "fewer turns": they are silence (no report printed) and no model-run sweep per turn. Measured in M1 and M3 below.
2. **`*/11` in cron is not every 11 minutes.** Cron fires at minutes 0, 11, 22, 33, 44 and 55 of each hour, so the gap from 55 to 0 is 5 minutes, not 11. An even 11-minute cadence needs a once-a-minute entry plus a stamp-file check ("run only if 11 minutes passed since the last run"), as the issue-watch dispatcher already runs every minute. Tested in T3.
3. **The 15-minute health limit no longer fits.** With a tick every 11 minutes, one missed tick means 22 minutes without a fresh state. A 15-minute limit would call a healthy watchman dead. The limit must be at least 2 ticks plus slack, about 25 minutes. Detection of a really dead watchman then takes 25 to 28 minutes (limit plus one 3-minute wait). Tested in T3.
4. **The cap of one pass per 5 minutes now bites.** With a 3-minute wait, every second timeout falls inside the cap. A wake that arrives then is deferred up to 5 minutes (two timeouts), as designed.

## 3. Chain of thought: choosing the three other risks

Starting list, from the invariant probe and from the new numbers: (a) the wake does not reach the coordinator; (b) the watchman cannot reach Orca from cron; (c) the fingerprint changes when nothing changed, so it wakes for nothing; (d) the schedule and the health limit disagree; (e) a state file is corrupted; (f) the coordinator ignores the new contract text; (g) a Run rebind leaves the watchman silent; (h) duplicates.

Filter 1, can it be tested before anything is built? (a), (b), (c), (d) yes. (e), (g), (h) need the new code. (f) needs a live model session and a built contract edit.
Filter 2, would a failure break the design or its savings? (a) breaks the design. (b) breaks the design. (c) breaks the savings: if the fingerprint is noisy, the watchman is as noisy as today. (d) breaks reliability: a healthy watchman reported dead sends the coordinator back to sweeping on every timeout.
Filter 3, is it already covered? (a) is the original question 5, so it is test T0. That leaves three others:

- **T1 (b): headless reach and tick cost.** Can a process with no terminal and a stripped, cron-like environment read Orca and git, and how long does one tick take? Needs both binaries: the shim the issue watcher uses, and `orca-ide`, which the sweep uses by default.
- **T2 (c): fingerprint noise.** Run the real collection and classification three times, apart in time, with nothing changed on purpose. Does the proposed fingerprint stay identical? Which raw fields do change, and are they all in the excluded list?
- **T3 (d): schedule and health arithmetic.** Cron gaps for `*/11`, and the false-"dead" rate for several health limits when ticks are missed at random.

## 4. Measurement plan for question 4 (savings and reliability)

| Id | Measures | Method | Success line (set now) |
|---|---|---|---|
| M1 | What one empty in-session tick costs today | Count "Nothing has changed" ticks and their token usage in the coordinator's own session transcript | A real figure (tokens per tick, ticks per day); if no transcript is found, report that and use none |
| M2 | What one watchman tick costs | Wall time and Orca call count per tick from T1 | Under the 90 s probe budget and under the 120 s outer timeout in 3 of 3 runs |
| M3 | Turns an hour, before and after | Arithmetic from the chosen numbers (3-minute wait, 11-minute watchman, narrowed prompt) | A table, not a claim of zero |
| M4 | Reliability | Pass counts of T0 to T3, three runs each | 3 of 3 on every pass line below |

## 5. Tests and pass lines (fixed before running)

Every test runs 3 times; every run is recorded in `results.md` and the raw outputs are kept in `raw/`.

- **T0 live wake.** A scratch Run is used, not the coordinator's. A background `check --run <scratch> --wait` plays the coordinator. The sender runs in a stripped environment with no `--from`, so it is "a sender in no Run".
  - T0a: wait types include `status`; the wait must return within 10 s of the send, 3 of 3.
  - T0b: wait types are the owner's current ones (`worker_done,escalation,question`); the wait must not return for the status message within 40 s, 3 of 3. This tests whether the owner's wait command would miss a wake.
  - T0c: a plain `check` before `--ack` must replay the same delivery id; after `--ack` it must return no delivery, 3 of 3.
- **T1 headless reach.** In a stripped environment, run the real collection (`probes.collect`, `classify_all`, `to_json`, no report written) against the coordinator's Run, once per binary, three times each. Pass: exit 0, `orca_available` true, under 90 s, 3 of 3, for at least one binary.
- **T2 noise.** Three collections 90 seconds apart. Pass: the proposed fingerprint is identical in all three, and every raw field that differs is in the excluded list. Fail: any included field differs.
- **T3 arithmetic.** Cron gap table for `*/11`, and for the stamp-gated alternative; false-unhealthy rate for health limits of 15, 25 and 33 minutes over a simulated 7 days with 2 percent of ticks missed, seeds 1, 2 and 3. Pass: the chosen limit gives under 1 percent false-unhealthy hours in all 3 seeds.

## 6. Safety rules for the live tests

- Messages go only to the scratch Run. The coordinator's Run (`run_3c5063203944`) is only read.
- No `reset`, no worker start, no terminal typing, no worktree creation, no commit, no GitHub action.
- The scratch Run is left in place and recorded (there is no delete verb); this is stated in the results.
- The sweep reports are not published: the test calls the collectors in memory.
