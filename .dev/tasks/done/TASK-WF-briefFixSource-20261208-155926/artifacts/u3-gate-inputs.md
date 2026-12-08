# Inputs for the U3 gate decision (observation only)

Package: .dev/tasks/to-do/TASK-WF-briefFixSource-20261208-155926. The gate decision itself belongs to the coordinator.

The paid run of 2026-12-08 (./artifacts/t5-paid-run.log, start 16:59:26Z, end 17:15:44Z) stopped after two failed cases, so C4 did not run. The captures the gate needs come from C4 only, so there are none:

| Input | Observation | Path |
|---|---|---|
| title capture at the ask (`capture_titles("at-ask")`) | not taken (C4 skipped) | none |
| title capture at the end (`capture_titles("at-end")`) | not taken (C4 skipped) | none |
| whether the `paid-test:` prefix survived in `terminal.title` at ask and at end | not observed | none |
| sweep captures, default and run (`capture_sweep`) | not taken (C4 skipped) | none |
| C4 push message type and ledger `receipt` against the transport `msg_` id | not recorded | none |

What the run did record, for context: the relay of C1 and C2 reached the coordinator (155.0 s and 111.7 s), C1 and C3 failed for reasons other than the coordinator, and no case ended on a question menu. See ./artifacts/rerun-report.md, sections 3 and 6, and the evidence folder ./artifacts/evidence.

Observation only: the U3 gate inputs are missing, not negative. They need a run in which C4 executes.
