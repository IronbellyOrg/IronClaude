# Evidence Validation Report

(Persisted by the parent from the evidence-validator's returned result.)

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/REPORT.md.draft
**Timestamp**: 2026-11-30T03:21:16Z
**Total citations**: 16 evidence items (about 30 individual file:line anchors)
**Verified**: 16
**Dropped**: 0
**Passed through (command, no reexec)**: 0 (item 14's `jq` counts are checked against the observation file only)
**Suggested report status**: partial (A5 fired; no citation drops, no FAIL, no blocked)

## Verified citations

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line | `src/superclaude/core/WORKER-CONTRACT.md:104` | verified; the nine-type wait command matches exactly |
| 2 | file:line | `WORKER-CONTRACT.md:106`, `:107` | verified; FIFO sentence, run-notes sentence and "If the notes write fails, the batch is not acked." match |
| 3 | file:line | `WORKER-CONTRACT.md:108`, `:111` | verified; unknown-type sentence at 108, heartbeat clause inside the "Per type:" bullet at 111 |
| 4 | file:line (absence) | `WORKER-CONTRACT.md:102-111` | verified; no "keep the wait armed" rule and no heartbeat-only batch rule |
| 5 | file:line | `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:64`, `:69`, `:72-74` | verified |
| 6 | file:line | `.../mailbox-pointer-eligibility.ts:46`, `:47-51`, `:43-45` | verified |
| 7 | file:line | `.../mailbox-pointer-delivery.ts:92-94` | verified |
| 8 | file:line | `.../orchestration/formatter.ts:124`, `:122` | verified; 124 plain form, 122 held form |
| 9 | file:line | `.../rpc/methods/orchestration/messaging/send-point-to-point.ts:132-133` | verified |
| 10 | file:line | `.../orchestration/lifecycle-reconciliation.ts:145`, `:147`, `:161` | verified |
| 11 | file:line | `.dev/codegraph-migration/orchestration/wait-actionable.sh:8`, `:14`, `:17-18` | verified |
| 12 | file:line | `src/superclaude/output-styles/pragmatic.md:22`, `:25` | verified; both quotes exact |
| 13 | file:line | `tests/skills/test_worker_contract.py:206`, `:207-209` | verified |
| 14 | artifact counts | `tier1-observation.md`, section "Captured coordinator-session counts" | verified against the observation file only (139 prompts, 77 held form, peak 44 in 2026-11-23T23, window 2026-11-23T22:45Z to 2026-11-25T01:01Z, no `--wait` or `--types`); the transcripts were not re-read |
| 15 | file:line | `.../src/shared/orchestration-heartbeat.ts:10`, `:11-12`; `.../src/shared/default-global-settings.ts:155`, `:156` | verified; 156 is the 5-minute interval, 155 the enabled flag |
| 16 | file:line | `WORKER-CONTRACT.md:115`, `:117` | verified |

## Dropped citations

None.

## Passed-through citations

None.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | none | none | Diagnosis is UNDETERMINED and names no definite enum token; maximum calibrated confidence 0.50 |
| A2 | skipped | none | none | input absent: diff_path; tasklist rows M1 and M2 carry preregistered outcomes and pending reasons, Task 1 has verification and rollback (diagnosability-tasklist.md) |
| A3 | no | none | none | draft Date 2026-11-30T03:20:09Z is not later than mtime + 5 min and not T00:00:00Z |
| A4 | no | none | none | draft states "Pipeline hardening not applicable" (reads as not_applicable) |
| A5 | yes | consensus_on_unobserved | partial | candidate-fixes.md says F1 is consensus and Wave 4 was skipped; all four calibrations declare source_static evidence with a runtime_behavior component; the Proposed Fix is hedged as conditional on M2 |
| A6 | skipped | none | none | tasklist rows M1 and M2 have no Reference-context value; first_instrumented_run unknown; the root-cause card's "n/a (first instrumented run)" exemption is unproven while the flag is unknown (the card was not read by the validator) |
| A7 | no | none | none | producers.md has zero producer rows; rule needs at least one |
| A8 | no | none | none | OBSERVE-VIA is artifact-file; the failing arm is not a CI job |
| A9 | skipped | none | none | no literal Reference-context value or reference-arm observation in M1 or M2 |
| A10 | no | none | none | capability-verdict n/a; usable-capture-routes 1 |

## Notes

- All 16 items match their cited ranges; no snippet mismatches, no line shifts.
- Item 10 is partly inference: the cited lines show `recordHeartbeat` for a live heartbeat and nothing at 161 marks it read (an absence). The Tier 1 calibration notes lines 110-116 of send-point-to-point.ts where `suppressed` can skip the nudge.
- Item 14 was not re-derived from the transcripts; the Summary's "many such prompts in a session with no armed wait" rests on it. The 139-prompt count is session-level.
- A5 is the only partial contribution; the draft already reports partial and the Proposed Fix is conditional, so keep the conditional framing and the "not offered" Apply line.
- Skipped inputs: A2 (diff_path), A6 and A9 (no reference-context in the tasklist rows).
