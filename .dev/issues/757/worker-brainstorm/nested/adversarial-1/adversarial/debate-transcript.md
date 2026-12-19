# Adversarial Debate Transcript (issue #757)

The full statements are kept as separate files under `rounds/`; this file indexes them, summarizes each round and holds the scoring matrix.

## Metadata

- Depth: deep
- Rounds completed: Round 1 (parallel), Round 2 (sequential rebuttals), Round 2.5 (invariant probe), Round 3 (sequential final arguments)
- Convergence achieved: 100% of diff points have a 2-of-3 majority (24 of 24); the invariant gate is not clear (see Convergence Assessment)
- Convergence threshold: 0.75
- Focus areas: all
- Advocate count: 3 (V1 opus:architect, V2 opus:analyzer, V3 haiku:backend)
- Taxonomy coverage: L1 (S-001, C-002, C-004), L2 (S-002 to S-004, C-001, C-003, X-001, X-003, X-005), L3 (the rest): all covered, no forced round needed
- Dual-pass base selection: pass 1 by the orchestrator (input order), pass 2 by an independent evaluator in reverse order (`rounds/pass2-reverse-scoring.md`)
- Protocol note: no advocate retried; no advocate failed.

## Round 1: Advocate Statements

Files: `rounds/r1-advocate-1.md`, `rounds/r1-advocate-2.md`, `rounds/r1-advocate-3.md`. Convergence after the round: `rounds/convergence-after-r1.md` (23 of 24).

- V1 advocate: module split with one writer and one process start (S-002), full three-part contract text (S-003), rule placed before the S9 clause (X-004), 2-tick forget rule (C-007). Conceded: dirtiness in the fingerprint, contract fields missing from JSON v1, state-path reason, `/sc:sweep` on heartbeat wakes, report-file confirmation.
- V2 advocate: cost table (S-001), state under `.dev/sweeps/watch/` (C-001), contract fields in the fingerprint (C-006), staleness plus Run-mismatch fallback (C-009), body without path or "complete" (X-004). Conceded: `/sc:sweep` kept on every timeout, flapping keys, rule placed after the S9 clause, no fail-closed state.
- V3 advocate: fail-closed state, outer timeout, durable pending event, explicit at-least-once statement. Conceded: report publication, wake body with `report_path`, no health reader, wording and tests thin.
- Shared assumptions: A-001 QUALIFY x3, A-002 QUALIFY/REJECT/REJECT, A-003 QUALIFY x3, A-004 REJECT x3. No omissions.

## Round 2: Rebuttals

Files: `rounds/r2-advocate-1.md`, `r2-advocate-2.md`, `r2-advocate-3.md`.

- C-008 delivery: V1 and V2 advance the baseline only after the send exits 0, no resend timer, no report; V3 keeps a stable event id and a pending event before the send, no report. All three drop watcher-published reports and report-file confirmation.
- Run id: all three adopt a coordinator-written `current-run` file read by the watcher on every tick; missing or invalid id sends nothing.
- Same-file lock: conceded by V1 and V2 (separate cron lock and state lock).
- Which wakes run `/sc:sweep`: a `[coord-watch]` wake, any message except `heartbeat`, every timeout while the watcher is unhealthy; not a healthy empty timeout or heartbeat-only wake.
- Receiver skip rule: V2's "pass completed after observed_at" was rejected by V3 with a timing counterexample (collection starts before `observed_at`, finishes after); the event id in the existing run-notes line is used instead.
- Longer idle wait (3600000 ms): all three defer it to a follow-up.

## Round 2.5: Invariant Probe

File: `invariant-probe.md`: 32 findings, 11 ADDRESSED, 21 UNADDRESSED; HIGH unaddressed: INV-001, 008, 011, 014, 027, 028, 029, 030.

CONVERGENCE BLOCKED: 8 HIGH-severity UNADDRESSED invariants detected. Blocking items: INV-001, INV-008, INV-011, INV-014, INV-027, INV-028, INV-029, INV-030.

## Round 3: Final Arguments

Files: `rounds/r3-advocate-1.md`, `r3-advocate-2.md`, `r3-advocate-3.md`. Round 3 ran because the invariant gate blocked convergence.

| INV | Agreed resolution | Owner decision |
|---|---|---|
| INV-001 | A new Run in `current-run` re-baselines (new binding generation written by `coord-watch set-run`); old pending event is dropped, never retargeted; a Run mismatch with no new generation is unhealthy | no |
| INV-008 | Contract wait is line 102 with `status` in `--types` and a timeout of at most 300000 ms; the owner's memory command (`--types worker_done,escalation,question --timeout-ms 3600000`) must change | **yes** |
| INV-011 | Closed health predicate: Run and generation match, tick at most 15 minutes old, outcome in {unchanged, woke, rebased}, no pending event older than one tick (about 300 s); `coord-watch status` exits 0 or 1 | no |
| INV-014 | A wake inside the 5-minute cap is deferred, not dropped: notes line `deferred <event_id>` before the ack, `swept <event_id>` after the pass; a timeout with an unmatched `deferred` is not empty | no |
| INV-027 | The in-session recurring prompt (owner memory, outside the repo) must be retired, or narrowed to what a watcher cannot do (ListAgents, PR check, `notify_when_idle`); criterion 1 is met only if retired | **yes** |
| INV-028 | State the cost exactly: the watcher's tick uses no model, the retained timeout loop does (about 12 silent turns an hour at 300000 ms); "tick" in criterion 1 read as the scheduled check | **yes** |
| INV-029 | Heartbeat wakes and "The sweep." stay in the session; disclose about one silent turn per heartbeat batch; moving liveness reads outside is a follow-up | **yes** |
| INV-030 | Replay tests for rebind, unhealthy fallback, duplicate and deferred delivery, restart before ack, plus a live gate: wake inside the cap shows `deferred` then `swept` within 10 minutes | no |

Medium items taken into this change by advocate 1 and not contested: INV-004 (a pending tick still collects), INV-005 (`coord-watch set-run` is the only writer of `current-run`), INV-010 (Orca down: no diff, keep baseline, outcome `orca_down` unhealthy), INV-013 (a state that fails closed is renamed `state.bad-<ts>` and the tick re-baselines, outcome `reset`), INV-023 (wake body names row id, class change and waiting kind only, never contract text). Backend additions from advocate 3: freeze a pending payload once attempted and queue the next difference separately (this differs from advocate 1's INV-004 merge-under-same-id; the merge takes advocate 3's rule because it keeps the event id stable); migrations preserve pending identities; a runbook for upgrade, rollback, corrupt state and rebind.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| S-001 | V2 | 70% | Cost table first ties each choice to a cost (2 of 3 advocates) |
| S-002 | V1 | 85% | One writer and one process start per module, AST-tested (3 of 3) |
| S-003 | V1 | 90% | Replacement text for lines 109, 111, 290 (3 of 3) |
| S-004 | V1 | 85% | Four named test files with boundary tests (3 of 3) |
| C-001 | V2 | 85% | `.dev/sweeps/` is ignored, `.gitignore:256` (3 of 3) |
| C-002 | V1/V2 | 60% | `coord-watch` name (2 of 3) |
| C-003 | tie | 95% | Orca mailbox `status` to `run:<id>` (3 of 3) |
| C-004 | V1 | 65% | Fixed `[coord-watch]` prefix (2 of 3) |
| C-005 | V2/V3 | 85% | Dirty flags out (3 of 3 after concession) |
| C-006 | V2 | 70% | Contract fields in (3 of 3 after concession) |
| C-007 | V1 | 85% | 2-tick forget (3 of 3) |
| C-008 | V1/V2 plus V3 event id | 70% | Advance after send, stable event id, no report |
| C-009 | V2 | 85% | Age plus Run mismatch, then closed outcome predicate (3 of 3) |
| C-010 | V1/V3 | 75% | Keep 300000 ms (3 of 3 after V2's deferral) |
| C-011 | V1 + V2 mismatch | 80% | Run file read each tick (3 of 3) |
| X-001 | V2 | 90% | Path under ignored `.dev/sweeps/` (3 of 3) |
| X-002 | V2/V3 | 90% | Exclude dirtiness (3 of 3) |
| X-003 | V1/V2 | 90% | No watcher report (3 of 3 after V3's concession) |
| X-004 | V1 + V2 body rule | 90% | Rule before S9 clause, no path or "complete" in body (3 of 3) |
| X-005 | V1/V3 | 80% | Wait unchanged (3 of 3 after V2's concession) |
| A-001 | QUALIFY | 90% | Live acceptance test first |
| A-002 | REJECT | 85% | Install through the managed path |
| A-003 | QUALIFY | 90% | Use the shim path the issue watcher uses unless `orca-ide` is shown to work under cron |
| A-004 | REJECT | 95% | Run id not stable |

## Convergence Assessment

- Points resolved: 24 of 24 (100%).
- Threshold: 75%.
- Status: BLOCKED_BY_INVARIANTS. Four HIGH invariants have an agreed design resolution (INV-001, 011, 014, 030). Four need an owner decision that no design text can make: INV-008, 027, 028, 029. They are carried to the return contract as `unaddressed_invariants`; the orchestrator does not accept them as risk on the owner's behalf.
- Unresolved points: none among the 24; open owner decisions: install path (D-1), the owner's wait command (INV-008), the recurring in-session prompt (INV-027), the accepted residual idle cost (INV-028, INV-029); open verification: A-001 live send (D-2).
