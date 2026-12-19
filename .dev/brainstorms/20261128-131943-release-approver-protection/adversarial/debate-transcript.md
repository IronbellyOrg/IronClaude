# Adversarial Debate Transcript (index)

## Metadata
- Depth: standard (Round 1, Round 2, Round 2.5; no Round 3)
- Rounds completed: 2 plus the invariant probe
- Convergence achieved: 76% (16 of 21 diff points; see below)
- Convergence threshold: 75%
- Focus areas: all
- Advocate count: 3 (V1 architect on the session model, V2 refactorer on sonnet, V3 qa on haiku)
- Taxonomy coverage: L1 (C-008, C-011), L2 (C-002, C-003, C-005, C-012), L3 (C-004, C-006, X-003, A-002, A-004, A-005): all covered
- Full statements are in the round files, not copied here (single source): `debate-r1-v1.md`, `debate-r1-v2.md`, `debate-r1-v3.md` (partly lost, see below), `debate-r2-v1.md`, `debate-r2-v2.md`, `debate-r2-v3.md`, `invariant-probe.md`

## Round 1: Advocate Statements
See `debate-r1-v1.md`, `debate-r1-v2.md`, `debate-r1-v3.md`.
- [OMISSION] Advocate V3 did not deliver its Round 1 verdicts on C-004 (rest), C-005, C-006, C-010, C-012, X-001, X-002, X-003: the reply was cut off by the transport twice (agents `adv-r1-v3`, `adv-r1-v3b`) and a message to ask for the rest was blocked by the launch-level guard. V3's positions on those points are first on record in Round 2 (`debate-r2-v3.md` section 4).
- Shared-assumption responses A-002 to A-005 were delivered by all three advocates.

## Round 2: Rebuttals
See `debate-r2-v1.md`, `debate-r2-v2.md`, `debate-r2-v3.md`. V1 and V2 conceded the check placement (inside `release()`), the C-006 row check with an existing `.ok`, and V1 conceded the lock point; V2 conceded the approver rule and its guard-comment edit; V3 withdrew the lock with the sampling contract stated.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| C-001 release option | b + d (all) | 95% | Unanimous from the first round |
| C-002 check placement | V2 + V3 (inside `release()`) | 95% | V1 conceded; callers are only the CLI and tests (INV-009) |
| C-003 approver rule | V1 + V3 (approvers file only) | 90% | V2 conceded; `EVENTS_JQ` drops the assignee (`github.py:57-60`) |
| C-004 lock | No lock, limit recorded (V1, V2; V3 withdrew) | 80% | Sampling contract stated by V3; lock needs a new error path |
| C-005 guard edit | V1 + V3 (no edit) | 90% | V2 conceded |
| C-006 `.ok` already present | V3 | 90% | V1 and V2 conceded |
| C-008 refusal words | V2's named words, plus INV-003 mapping | 75% | V3 adopted them; INV-003 adds the closed mapping |
| C-010 test plan | V1's four groups (V3 chain test, V1 docs marker) | 85% | V2 and V3 agreed |
| C-012 migration | V1 FR-9 + V3 revoke-old-rows step | 85% | All agreed |
| X-001 approvers file usable | V1 (file required; contents unverified) | 70% | `cli.py:274`; live contents UNVERIFIED |
| X-002 assignment history readable | V1 | 95% | Verified: projection drops the assignee |
| X-003 legacy fallback | V1 + V3 | 90% | V2 conceded |
| A-002 row means a person approved | QUALIFY (2 of 3; V3 REJECT) | 70% | A row is the coordinator's record |
| A-003 coordinator-only | ACCEPT (V1, V2), QUALIFY (V3) | 75% | Store owner equals caller (`release.py:34`) |
| A-004 current issue/hash | QUALIFY (all) | 85% | Limit stays documented (INV-005) |
| A-005 owner in approvers file | QUALIFY (V1, V2), REJECT as fact (V3) | 70% | Live contents UNVERIFIED; pre-deploy check |

Not contested in debate (resolved by the merge decision, counted as unresolved for convergence): S-001, C-007, C-009, C-011, C-013.

## Convergence Assessment
- Points resolved: 16 of 21
- Alignment: 76% (16 / 21 = 0.762)
- Threshold: 75%
- Status: CONVERGED on diff points; the invariant gate BLOCKED (2 HIGH invariants, `invariant-probe.md`), resolved by the plan without a further round
- Unresolved points: S-001, C-007, C-009, C-011, C-013 (all Low; decided in `refactor-plan.md`)
