# Candidate verdicts (Wave 3D distillation)

Reviewers: 1 analyzer (sonnet alias, C = 0.80), 2 qa (haiku alias, C = 0.85), 3 refactorer (opus alias, C = 0.89). All three cards: verdict FAIL. calibrator class sonnet (not disjoint: all three classes were reviewers) => `calibrator_diversity: degraded`. `t2_model_class_diversity: full` (three distinct models); `t2_vendor_diversity: single` (all gateway models); executor class unresolved (`executor_class_source: unknown`, `executor_class_resolved: false`).

| cluster | claim | raised by | calibrated weight | proposed verdict |
|---|---|---|---|---|
| A | Task 2 fifth test (`commits=100`, expects `unchecked`) cannot pass after Task 5: `rebase_pairs` stops at the first unequal pair (squash vs `pr N commit 1`) and returns `differs`; the failed-identity-read path of source.md:30 has no workable test. Fix: Task 5 states every pair is read first and a failed call wins over an unequal pair, or Task 2 gives test 5 a setup where early pairs match and a later read fails | 1 (Blocking Decision), 2 (Blocking Decision), 3 (Blocking Decision) | 0.80, 0.85, 0.89 | consensus, Blocking (Decision) |
| B | Task 1 lacks `message=` and author-date support in `squash`; Task 2's fourth test needs it | 1 (Medium), 3 (Medium) | 0.80, 0.89 | consensus, Medium |
| C | no task verifies "No new lint or type errors" (source.md:34): `make lint` is architecture lint plus Ruff; mypy is configured in pyproject.toml (lines 55, 210) | 2 (Blocking Missing) | 0.85 | single reviewer; orchestrator verified the mypy configuration; Blocking (Missing) |
| D | Task 8 omits stale reopen wording in sc-closeout.md lines 77, 429, 617 (row 24), 632 (U2) and the second phrase at line 332; grep acceptance ambiguous | 3 (Note x4), 1 (Note) | 0.89, 0.80 | Note |
| E | wording: Task 5 line 89 "(if Task 6 is done)" is never true; Task 6 edits a comment beyond line 387; downstream closure restriction (source.md:49) carried by no task | 1, 2, 3 (Notes) | | Note |
| F | R1 `%at`/subject preservation on GitHub rebase unverified (failure direction `differs`); R2, R3, R4, R5 refuted or handled | 1, 3 | | Note |

The six originally unmapped coverage rows (INF-008, 010, 012, 017, 019, 020) were each confirmed substantively covered by reviewers 2 and 3; reviewer 1 confirmed its slice. The only real matrix gap is INF-016 (cluster A). No cluster is outlier-only on a safety claim.
