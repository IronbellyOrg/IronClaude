review: 2 of 3
verdict: FAIL

Re-review of TASK-WF-sweepEngineStage-20261214-030656 against its baseline TASK-WF-sweepEngineStage-20261214-025726 (reviewer: reflect-reviewer, sonnet, read-only). The orchestrator saved this restatement of the reviewer's report; the full card was not stored verbatim.

## Prior blocking findings

- B1: resolved. The quiet fingerprint now excludes `observed_at`; Task 5 tests an advancing clock.
- B2: resolved. An invalid `watch.json` is kept unchanged, the module ends `degraded` with `state_invalid`, nothing is sent.
- B3: resolved. Task 10 edits `status_command` and tests the plain-text line.

## New findings

### Blocking

- N1. Blocking (Decision), origin=changed. DA-2 and Task 4 define `payload["sweep"]` as "the parsed JSON it just published". After the B1 fix a quiet tick publishes nothing, so on a quiet tick the watcher gets either no `sweep` key (Task 6 ingest would end `input_unusable` on most ticks) or the previous pair's JSON with a stale `observed_at`. Task 7 uses `observed_at` as the observation identity and confirms a class change or `row_gone` only on a second distinct `observed_at` at least 240 seconds later; with a stale `observed_at` the confirmation waits for the 30 minute republish instead of about 5 minutes (and the six-unread-tick `stuck_partial` rule is hit the same way). Task 11 has no scenario that confirms a class change across quiet ticks. Correction: `payload["sweep"]` is the parsed JSON of this tick's scan whether or not a report pair was published; Task 5 gets a test that on a quiet tick `payload["sweep"]["observed_at"]` is the new tick's time; Task 11 gets a scenario where a class change is confirmed over quiet ticks.

### Medium (follow-up candidates)

- M1. The "state recovery" runbook entry (Task 2) says only that it keeps a quarantine copy and needs the owner's go; it does not say what follows. Moving the file aside lets the next tick re-seed silently, the re-baseline merged-requirements.md lines 244 to 245 reject; the requirement calls for a new epoch and one capped bootstrap event.
- N4. Not confirmed that `rows[].notes` and `sources[].unscanned` text stay the same between ticks; if they vary, quiet ticks are rare. (Carried from review 1.)

### Notes

- N2. Task 10 does not say how the plain-text line behaves when the record is `None` (before the first run).
- N3. The plain-text line can read healthy next to `degraded send_refused`, because health follows `last_complete_scan_at`.

## Counts

finding_counts: blocking 1, label_high 0, medium 2, note 2.
