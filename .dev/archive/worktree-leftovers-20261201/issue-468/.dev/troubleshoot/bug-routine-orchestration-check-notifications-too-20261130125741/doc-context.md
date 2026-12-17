# Documentation Context Card (issue 468, run 2)

## Release context
- CHANGELOG.md:177 (6.0.0): WC-16 coordinator-loop rule, `/sc:sweep` at most once every 5 minutes. No release entry introduced the `check --wait --types <9 types>` rule, heartbeat coalescing, pointer noise handling or a decision ledger (branch A).

## Architectural docs consulted
- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md: CAUTION currency unknown (header updated_date 2026-11-12, status Draft; the contract changed again on 2026-11-29, commit 92337992f). Wait text at :586, :640, :823 matches the contract.
- .dev/brainstorms/20261107-190223-orchestrator-v2-worker-liveness/adversarial/merged-output.md: CAUTION stale (brainstorm output, 2026-11-07). FR-011 and FR-012 are adopted by the contract.
- docs/designs/issue-pipeline-fu1.md: CAUTION currency unknown; records that a reply to `ask` is stored as type `status` (Orca 1.4.245, 2026-11-17).
- docs/user-guide/run-ledger.md: current, unrelated (sweep Run ledger).

## Restrictions / decisions that constrain the fix
- The coordinator wait lists all nine types, heartbeat included (WORKER-CONTRACT.md:104; pinned at tests/skills/test_worker_contract.py:206). Heartbeat may be batch-processed without a sweep, never filtered out of the wake set (merged-output.md:328).
- Persist-before-ack: one run-notes line per message ID before `--ack` (:107; test:208). Unknown types are never silently acked (:108).
- Heartbeat updates the record and is never a stall proof (:111, :81, :161). Deadline W uses heartbeat intervals (:115, L5 mark :117).
- Narrow `--types` may miss a `reply` stored as type `status` (:215, UNVERIFIED).
- pragmatic.md:22-25: one exemption to the DONE / NEXT table (a successful `/sc:sweep` final reply); "There is no general exemption for coordinators". A routine-batch exemption therefore needs the person's decision.

## Re-frame signals
- The documents call frequent heartbeat wakes intended. The gap is that the contract has no rule for a heartbeat-only batch or for keeping the wait armed, and says nothing of how Orca's terminal pointer behaves when no typed wait is active.
- No document mentions the pointer text or a decision ledger; the pointer logic is in Orca (outside this repo).
- New in run 2: measured transcripts (tier1-observation.md) show 0 prompts in 360 armed all-nine waits and 139 prompts in a session with no armed wait.
