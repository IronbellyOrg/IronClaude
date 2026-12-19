# Base Selection

Scoring was done by the orchestrator by hand. Degradations: the dual-pass position-bias check was not run as two independent evaluator agents (one orchestrator pass in input order, then a reverse-order reading of the same scores that changed no criterion; this is not independent); quantitative metrics are counted by hand, not by script.

## Quantitative Scoring (50% weight)

Requirement set (13): engine and placement, schema, writers and readers, notification, fit with watcher and coordinator, migration, the /sc:implement gate, plus the six pain points (stale files, cross-checkout, resend, last Status written, file times, person vs coordinator Status move). Partial coverage counts 0.5.

| Metric | Weight | V1 | V2 | V3 |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 0.96 (12.5/13; person-vs-coordinator still leans on the marker comment) | 1.00 | 1.00 |
| Internal consistency (IC) | 0.25 | 0.97 (1 slip in ~30 claims) | 0.93 (5 s poll has no basis in WC-16; "proposed" interfaces) | 0.90 (minimum step "phase 3" contradicts its own 6 phases; claims atomic write no longer needed while keeping exports; person attribution assumed) |
| Specificity ratio (SR) | 0.15 | 0.95 | 0.85 | 0.95 |
| Dependency completeness (DC) | 0.15 | 0.95 | 0.95 | 0.95 |
| Section coverage (SC) | 0.15 | 1.00 | 1.00 | 1.00 |
| **quant_score** | | **0.966** | **0.953** | **0.960** |

## Qualitative Scoring (50% weight): additive binary rubric (6 dimensions x 5)

| Dimension | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | 4 (no explicit success criteria) | 4 | 4 |
| Correctness | 5 | 4 (5 s loop claim wrong) | 4 (min-step inconsistency) |
| Structure | 5 | 4 | 5 |
| Clarity | 4 (finding ids M-06 etc. undefined in the text) | 3 (dense prose) | 4 |
| Risk coverage | 4 (risks without probabilities) | 4 | 4 |
| Invariant and edge case | 4 (count divergence missing) | 4 | 4 |
| **Total / 30** | **26** | **23** | **25** |
| **qual_score** | **0.867** | **0.767** | **0.833** |

Edge-case floor (needs >= 1/5): all three pass, so all are eligible.

## Position-Bias Mitigation
Not independently executed (see the note at the top). Recorded as a degradation, not a pass.

## Combined Scoring

| Variant | 0.5 x quant | 0.5 x qual | Score |
|---|---|---|---|
| V1 (sonnet:architect) | 0.483 | 0.434 | **0.917** |
| V3 (sonnet:backend) | 0.480 | 0.417 | 0.897 |
| V2 (haiku:analyzer) | 0.477 | 0.384 | 0.860 |

Margin V1 over V3 is 2.0 points, inside the 5% tiebreak band. Tiebreaker level 1 (debate performance, points the advocates and the orchestrator awarded each variant after Rounds 1-2): V1 wins S-002, C-001 (with V2), C-005, C-007, X-002, X-003 and keeps the `Store` seam; V3 wins C-002, C-006 (epoch), C-008 (backups) and the intent-then-verify step; counts V1 6, V3 4. V1 stays the base.

## Selected Base: Variant 1 (sonnet:architect)

Rationale: it is the only variant that keeps the existing `Store` Protocol, pure transitions T-1..T-13, `CrashingStore` and the single-GitHub-writer rule intact, and it sizes notification latency to WC-16.

Strengths to preserve: the `Store` seam and contract test across `FileStore` and `SqliteStore` (U-001); per-repo placement; `ledger_instance_id` in worktree files (U-002); phased rollout with rollbacks; honest latency.

Strengths to incorporate:
- From V2: identity-first phase 1 (U-003); `recovery_hold` and `generation`, "never infer not-sent from missing rows" (U-004); instruction identity includes plan hash and authorization revision; no actor assumption for Status moves.
- From V3: intent-then-verify around GitHub writes, epoch fencing, per-run token (convenience only), append-only history, `repos` allow-list refusing upstream, scheduled backups (U-005, U-006).

Known weaknesses of the base the plan must repair: its flag-off rollback reinstates mtime; advisory lease; no durable run id before phase 2; person-vs-coordinator move rests on an unverified timeline actor; and the whole debate's closing consensus (files plus ids first) which the base does not express.
