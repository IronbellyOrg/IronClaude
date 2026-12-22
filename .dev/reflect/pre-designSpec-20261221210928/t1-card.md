# Tier 1 card: pre-review of TASK-WF-designSpec-20261221-210348 (second review, regenerated plan)

Hypothesis source: inline orchestrator card. Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/TASK-WF-designSpec-20261221-210348.md` (15 tasks, 7 phases). Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/source.md` (design text plus a final "Revision 1" section at `source.md:285-311` that lists the review findings the plan fixes).

Claim: the plan fixes the five blocking findings of the first review and avoids the nine Medium ones, and introduces no new blocking defect.

## Coverage (Step 1B)

- Parsed requirement ids: 4 of 4 mapped (`coverage_pct` 1.0). REQ-1347001 on Task 15 (plan:293 onward), REQ-1347002 on Tasks 1-12, REQ-1347003 on Task 13 (plan:253), REQ-1347004 on Task 14 (plan:276).
- Union: 47 inferred rows, `coverage_pct_union` 0.7255; 14 unmapped rows, 13 of them headings or notes (rows INF-004, 006, 013, 018, 019, 021, 027, 031 are section headings of the design; INF-002, 030, 034, 043 are statements the plan carries in its Constraints). Pre-filter `coverage_degraded: parsed-sparse` forces Tier 2.

## Findings of the first review, checked against the plan (Read on 2026-12-21)

- F1 fixture moves: plan:124-130 lists tests and a `t5-fixture-moves.md` artifact, moves fixtures to wake-now classes; plan:57-58 (Task 2) unchanged. Present.
- F2 paging: plan:203 `PR_LIST_LIMIT = 300`, one template, no paging; plan:205 `t10-gh-limit.md`. Present.
- F3 origin read: plan:221 names `_origin_repo` and the allowed config read, no widening of `ALLOWED_GIT`. Present.
- F4 Start state: Task 2 real bullet (plan:63), Task 8 opt-out (plan:181), Task 12 opt-out (plan:249). Present.
- F5 class rule exemption: plan:115 exempts `pr:` and `inbox:` rows. Present.
- F6 to F14: held record in baseline and snapshot (plan:122), red-green artifacts per task, `_isolated_orca` (plan:189), Q-D1 row (plan:299), same pull request (plan:267, :303), `sources` default (plan:97), gate reading in Constraints. Present.

## Risks not obviously closed (candidates for Tier 2)

- Task 5 now carries many duties (class rule, exemption, held record in two maps, fixture moves, seven new tests): blast radius is high and its acceptance lines depend on lines of existing tests that the executor must list first (plan:130).
- Task 11 sets a fixed class string for `pr:` rows and exempts them from the hold; whether `_parse_row` (`observation.py:146`) accepts an arbitrary class string is left to the executor (plan:225 region).
- Task 4 sets the source marker for every source in an old baseline (plan:97 region): this interacts with Task 11's "late source joins silently" rule, since a pull-request source added later is absent from an old baseline but a worker source is present.
- Task 12 depends on Tasks 8, 9, 10 and 11 but edits `engine status` only on its blocked branch.

[INFERRED] The plan's line references to existing tests (for example `tests/engine/test_quiet_tick.py` lines 199 to 241) were copied from the first review's validated cites and not reopened by this card.

Self-reported confidence: 0.80.
