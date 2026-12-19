# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

<!-- Fault-finder agent (read-only), persisted by the orchestrator 2026-12-10T21:02Z -->

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Once coverage is complete, nothing stays pending | UNADDRESSED | MEDIUM | single_run None in production (tier1-observation.md N6) -> new own-project asks stored run_id None (store.py:121, relay.py:195); pending_relays(None) lists them (store.py:158); send cannot deliver without a Run (relay.py:238-242); check returns 0 (relay.py:213-214) while the ask is visible; plan defers Run discovery to issue 1263 (plan:23) but its Goal (plan:15) does not name this precondition |
| INV-002 | sufficiency_challenge | After the exclusions no unknown rows remain | UNADDRESSED | MEDIUM | fresh sessions with no person's reply in the last 256 KiB stay unknown (probes.py:936, :947); N10 live worker 4f418ea7; N13 coordinator 9615084a human_text_records_in_tail=0; Tasks 6-7 use fake sweeps only (plan:90, :101); no acceptance item checks exit 1 against real data |
| INV-003 | sufficiency_challenge | The stale rows that held the gate are unjoined | UNADDRESSED | MEDIUM | with no bound Run the sweep takes every in-scope ledger Run (commands.py:548-566); joined rows never excluded as stale (plan:22; classify.py:1057-1059); N10/N14 never split joined vs unjoined; staleness measured by mtime (REPORT.md:114) |
| INV-004 | sufficiency_challenge | unscanned_sources is empty | UNADDRESSED | LOW | ReadFailed on a changing transcript (probes.py:703-710) -> unscanned transcript source (probes.py:983-986, :2287-2290) -> complete False (report.py:910-916); symlinked project folder permanently unscanned (probes.py:2262-2267) |
| INV-005 | guard_conditions | The exact relay command in a tail means the relay job | UNADDRESSED | LOW | is_relay_job matches any assistant Bash record (plan:41); a coordinator/worker running the exact command with no person's reply in its tail would be excluded against WORKER-CONTRACT.md:145; Task 2 tests (plan:44) do not cover it |
| INV-006 | guard_conditions | Every cut tail is readable or reported | UNADDRESSED | LOW | no newline in the last 256 KiB or no record with timestamp+sessionId -> readable False (probes.py:979, :927-931) -> unknown False, no source row (probes.py:993); pre-existing hole Task 3 keeps; N1 shows 130-140 KB records |
| INV-007 | guard_conditions | Reading excluded_rows defensively is safe | UNADDRESSED | LOW | complete True with malformed excluded_rows -> empty set (plan:98) -> excluded sessions' asks close as reply_observed (store.py:143), the fake reply merged-output.md:17 forbids; safer: malformed -> unknown coverage |
| INV-008 | state_variables | Task 6's session match covers rows whose stored row_id differs | UNADDRESSED | LOW | row_id fixed at first sighting (store.py:115, :127-134); match only looks up transcript:<sid> (plan:87); an ask stored as transcript:S later excluded as orca:D closes reply_observed |
| INV-009 | state_variables | A coverage_excluded row is revisited if its session revives | ADDRESSED | LOW | reopen only when seen again (store.py:132-134); accepted narrow risk (plan:65; merged-output.md:63); reopen tested (plan:90) |
| INV-010 | count_divergence | Staleness in code matches the measurement | UNADDRESSED | LOW | code uses last record with timestamp+sessionId (classify.py:936-939, :1075; probes.py:927-930); N14 used mtime; code excludes at least as many; boundaries checked fine (classify.py:1075 `<` vs :449 `>=`; probes.py:975 `>`) |
| INV-011 | collection_boundaries | unknown_rows and excluded_rows never share an id | UNADDRESSED | LOW | two files with the same last sessionId give two transcript:<sid> rows (classify.py:1032, :1076, :1086); id can appear in both lists; then complete False and nothing closes (harmless) |
| INV-012 | interaction_effects | Task 7's fixture needs S9 stored with run_id None | ADDRESSED | LOW | payload_of sets scope.runs=[RUN] (tests/asks/test_asks.py:51-56), so None or RUN both in scope; only a payload with no scope (plan:101) requires None |
| INV-013 | interaction_effects | Exclusions are visible to whoever runs the sweep | UNADDRESSED | LOW | report text lists only unknown rows (report.py:406-414); excluded rows and coverage_excluded closings only in JSON and the ledger |
| INV-014 | interaction_effects | Consensus blockers B1 and B2 are real | ADDRESSED | HIGH | B1: tests/sweep/test_asks.py:70-85; B2: tests/sweep/test_report.py:773, :786, :800; relay-job/Orca-joined consistency, one-row unknown+excluded impossibility, store.py-only resolution reader, test_sweepfile.py:151-159 ignoring the key all checked |

## Summary

- **Total findings**: 14
- **ADDRESSED**: 3 (INV-009, INV-012, INV-014)
- **UNADDRESSED**: 11
  - HIGH: 0
  - MEDIUM: 3 (INV-001, INV-002, INV-003)
  - LOW: 8

Invariant gate: no HIGH UNADDRESSED item, so convergence is not blocked. WARNING: 3 MEDIUM UNADDRESSED invariants (INV-001, INV-002, INV-003): the plan's Goal claims exit 1 but at least three conditions outside the plan can keep the precheck at exit 0; the fault-finder recommends rewording the Goal to name the preconditions (issue 1263 delivered, no live reply-less session, no unscanned source) or adding a final real-data check that records which branch held the gate.

Fault-finder's note: worked from code and existing observation files only; ran nothing; the joined/unjoined split (INV-003) and INV-006 frequency are unmeasured.
