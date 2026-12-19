# Base Selection

By hand, by the orchestrator. Degradations: position-bias dual pass not run by two independent evaluators (one pass in input order, then a reverse-order reading of the same scores that changed no criterion; not independent); quantitative metrics counted by hand.

## Quantitative Scoring (50% weight)

Requirement set (16): engine and placement, schema, writers and readers, notification, fit with watcher and coordinator, migration, the `/sc:implement` gate, concurrency across worktrees and coordinators, crash recovery, security of the store, testing, operational burden, offline use, a lost or corrupt store, the owner's goal of a ledger of every issue, Status, run, stage and coordinator action, and the six pain points counted as one.

| Metric | Weight | A (V1, files) | B (V2, SQLite) |
|---|---|---|---|
| Requirement coverage | 0.30 | 0.875 (14/16: engine .5, schema .5, owner's ledger goal 0) | 0.9375 (15/16: offline .5, owner's goal .5 because only issues in the watcher's reach) |
| Internal consistency | 0.25 | 0.943 (X-001 "zero new moving parts", X-002) | 0.943 (X-003 "exactly-once effect", X-004) |
| Specificity ratio | 0.15 | 0.93 | 0.95 |
| Dependency completeness | 0.15 | 0.95 | 0.95 |
| Section coverage | 0.15 | 1.00 | 1.00 |
| **quant_score** | | **0.930** | **0.952** |

## Qualitative Scoring (50% weight)

| Dimension (5 each) | A | B |
|---|---|---|
| Completeness | 4 (no ledger of every action) | 4 (no success criteria) |
| Correctness | 4 (X-001) | 4 (X-003) |
| Structure | 4 | 5 (spec-shaped, schema section) |
| Clarity | 5 | 4 |
| Risk coverage | 4 | 4 |
| Invariant and edge case | 4 | 4 |
| **Total / 30** | **25** | **25** (B's risk score would be 5 but for the incomplete claim "No SQLite precedent exists" in B section 9: it holds for `issue_watch` and `issue_pipeline` only; `review/telemetry.py` imports `sqlite3`) |
| **qual_score** | **0.833** | **0.833** |

Edge-case floor: both pass.

## Position-Bias Mitigation
Not independently executed (see the note at the top); recorded as a degradation.

## Combined Scoring

| Variant | 0.5 x quant | 0.5 x qual | Score |
|---|---|---|---|
| B (variant-2, SQLite) | 0.476 | 0.417 | **0.893** |
| A (variant-1, files) | 0.465 | 0.417 | 0.882 |

Margin 1.1 points: inside the 5% band, so the tiebreaker applies.
Tiebreaker level 1, points won in the debate (both rounds, after Round 2 concessions): B won S-002, C-001, C-006, C-007, X-001, X-002 (6); A won C-008, C-009, X-003, X-004 (4); tied or merged: S-001, C-002, C-003, C-005, C-010, C-011, C-012, A-005; C-004 left as an owner decision. B wins on 6 to 4. Tiebreaker applied: yes (level 1).

## Selected Base: Variant 2 (sonnet:architect, SQLite ledger)

The base wins by a narrow, tiebroken margin, and the merge must not read this as "the debate chose a database now". The debate's closing position is a phased one (files and a JSONL ledger now, SQLite behind named triggers); the base is chosen because it is the more complete specification, and the refactor plan re-orders its migration.

Strengths to preserve: schema with CHECKs and a unique key; `Ledger` Protocol with `FakeLedger` and a contract suite on both stores; backups and `quick_check`; the `/sc:implement` gate; stated costs (section 9).

Strengths to incorporate from A: no data migration and revert-the-release rollback; reading with `cat`; reuse of the `Store` seam and `marker_comments` pattern; the advance marker as an owner decision; the run id sidecar and the O_EXCL marker (the file form of the unique key).

Weaknesses of the base to repair: it builds SQLite in phase 1 although both advocates ended at "files first behind triggers"; "exactly-once effect" is overstated (X-003); "no SQLite precedent" is incomplete; it assumes the coordinator can write the watcher's state dir (INV-009) and does not say how its verbs coexist with the 240 s watcher lock (INV-001).
