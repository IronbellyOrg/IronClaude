# Documentation Context Card (issue 468)

## Release context
- CHANGELOG.md:177 (6.0.0, 2026-11-18): WC-16 coordinator-loop rule, `/sc:sweep` at most once every 5 minutes. No release entry introduced the `check --wait --types <9 types>` rule, heartbeat coalescing or a decision ledger (branch A).

## Architectural docs consulted
- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md: CAUTION currency unknown (header updated_date 2026-11-12, status Draft; the contract changed again on 2026-11-29, commit 92337992f). Describes the wait at :586, :798 and the open point at :868.
- .dev/brainstorms/20261107-190223-orchestrator-v2-worker-liveness/adversarial/merged-output.md: CAUTION stale (brainstorm output, 2026-11-07). FR-011 and FR-012 match the contract's current line 104 and 107.

## Restrictions / decisions that constrain the fix
- The coordinator wait lists all nine types, heartbeat included (WORKER-CONTRACT.md:104; pinned by tests/skills/test_worker_contract.py:206). FR-011 (merged-output.md:323-328): heartbeat may be batch-processed without a sweep, never filtered out of the wake set.
- Persist-before-ack: one run-notes line per message ID before `--ack` (WORKER-CONTRACT.md:107; test:208).
- Unknown types are never silently acked (WORKER-CONTRACT.md:108).
- Heartbeat updates the record and is never a stall proof (WORKER-CONTRACT.md:111, :81).
- Narrow `--types` may miss a `reply` stored as type `status` (WORKER-CONTRACT.md:215, UNVERIFIED).

## Re-frame signals
- The documents describe the frequent heartbeat wakes as intended. The issue is therefore less a defect in the wait rule than a gap: the contract has no rule for what the coordinator prints or does for a heartbeat-only batch, and says nothing of how Orca's terminal pointer behaves when no typed wait is active.
- No document mentions the terminal pointer text or a decision ledger; the pointer logic is outside this repo (Orca).
