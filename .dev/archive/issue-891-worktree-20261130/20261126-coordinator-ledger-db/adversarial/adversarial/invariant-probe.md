# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis (sonnet, read-only; findings as returned, orchestrator disposition added)

The fault-finder said it checked nine of fourteen findings against `record.py`, WC-16 and the transcript, and left five untraced to repo code (INV-007, INV-008, INV-011, INV-014, INV-006 partly). The orchestrator re-read `record.py` lines 170 and 225 (`_ENTRY_KEYS` and `_STORE_KEYS` exact key sets) and 671-679 (`mark_claimed` overwrites the approval fields): INV-002 and INV-003 hold.

| ID | Category | Assumption | Status | Severity | Evidence | Disposition in the merge |
|---|---|---|---|---|---|---|
| INV-001 | sufficiency_challenge | `implement.sent` keyed by run id alone is a sufficient resend guard | UNADDRESSED | HIGH | A corrected plan under the same run is blocked; WORKER-CONTRACT 300-302 bind approval to the plan hash | Addressed in merged design: marker name encodes `(run_id, stage, kind, plan_hash, auth_rev)` |
| INV-002 | sufficiency_challenge | "Revert the release" is a safe rollback after adding a run id | UNADDRESSED | HIGH | `_entry` rejects any key set other than `_ENTRY_KEYS`; `validate` the same for the store; `MIGRATIONS` is empty | Addressed: run identity lives in a sidecar file per issue, `Entry` and `dispatch.json` stay at schema 1 until a real migration step exists |
| INV-003 | state_variables | The run id is stable and unique across runs | UNADDRESSED | HIGH | `mark_claimed` overwrites `approval_event_id`; `reset_entry` deletes the entry so ids can repeat | Addressed: run id is a new random id minted by the watcher at `pending`, never the approval event id; `complete --run` keeps its approval-event check and adds the run id check |
| INV-004 | sufficiency_challenge | SQLite flip conditions are not met today | UNADDRESSED | HIGH | Watcher, coordinator and `/sc:sweep` already exist; issue 718 (TUI dashboard) will read the same state; nobody counted processes | Accepted as a timing risk: the merged design adds a dated decision gate (when the dashboard needs a cursor feed, or on the first torn read) and keeps the `Store` seam so SQLite can follow |
| INV-005 | interaction_effects | The O_EXCL marker survives worktree removal | UNADDRESSED | MEDIUM | Marker path unspecified; `orca worktree rm` deletes a worktree | Addressed: markers live in the state dir, never in a worktree |
| INV-006 | guard_conditions | Watcher `pending` write precedes any agent file, so `run.json` can go in first | UNADDRESSED | MEDIUM | `mark_pending` is T-4 before launch; a claim folder is copied into a later worktree (WORKER-CONTRACT 296-299) | Addressed: the id check rejects a copied file with an old run id |
| INV-007 | interaction_effects | Write order plus `recovery_hold` covers the GitHub-write-then-confirm crash | UNADDRESSED | MEDIUM | V3's intent-then-verify step was dropped by the consensus | Addressed: intent record kept (run note `intent` before the write, `confirmed` after) |
| INV-008 | state_variables | An O_EXCL reservation before send is safe | UNADDRESSED | MEDIUM | A crash between reserve and send leaves an uncertain attempt with no owner or timeout | Addressed: `uncertain` goes to the coordinator's escalation list with a named owner (the coordinator) and a report at each wake |
| INV-009 | count_divergence | The coordinator wakes about every 5 minutes | UNADDRESSED | MEDIUM | WC-16 says "at most once every 5 minutes", a cap, not a guarantee | Addressed: latency stated as "no faster than a wake, no promise of 5 minutes" |
| INV-010 | interaction_effects | flock plus an epoch fences stale writers | UNADDRESSED | MEDIUM | The watcher flock is non-blocking per cycle (`LockHeld`); the epoch's home file is unnamed | Addressed: epoch lives in the coordinator's own lock file in the state dir, separate from the watcher's `lock` |
| INV-011 | collection_boundaries | Rename sees complete files | UNADDRESSED | LOW | A plain write can be mid-write | Addressed: agents write to a temp name then rename into place |
| INV-012 | sufficiency_challenge | Three agreeing advocates is independent evidence | UNADDRESSED | MEDIUM | Same diff analysis pre-labelled A-002 UNSTATED; V2's thesis was already identity-first; V3 conceded with the sixth pain point still open | Recorded: confidence of the verdict is lowered; the md-vs-db run gets a fresh debate with a different pairing |
| INV-013 | collection_boundaries | One entry per issue can carry run history | UNADDRESSED | LOW | `launches` is 0 or 1; `reset_entry` removes the entry | Addressed: sidecar keeps `runs/<N>/` history |
| INV-014 | guard_conditions | The network-filesystem refusal protects the markers | UNADDRESSED | LOW | Refusal covers `state_dir`, not worktrees | Addressed by INV-005 (markers in the state dir) |

## Summary

- **Total findings**: 14
- **ADDRESSED at probe time**: 0
- **UNADDRESSED**: 14
  - HIGH: 4 (INV-001, INV-002, INV-003, INV-004)
  - MEDIUM: 7
  - LOW: 3
- **Convergence gate**: the four HIGH items blocked convergence at the end of Round 2. At `--depth standard` there is no Round 3, so the orchestrator resolved them by decision: INV-001 to INV-003 are fixed in the design (see the Disposition column and `refactor-plan.md`); INV-004 is an accepted, dated risk. Because INV-004 is accepted rather than closed, `unaddressed_invariants` in the return contract lists it and `status` is `partial`.
