# Diff Analysis: plan review card Comparison

## Metadata
- Generated: 2026-12-22T17:58:36Z
- Variants compared: 2 (variant-1-original = reviewer-1-card.yaml, analyzer persona, sonnet class; variant-2-original = reviewer-2-card.yaml, qa persona, haiku class)
- Total differences found: 28
- Categories: structural (3), content (9), contradictions (3), unique (9), shared assumptions (4)
- Focus: correctness, coverage, deviation-classification
- Subject under review by both cards: plan `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md` against its spec `source.md` (same folder)

## Structural Differences

| # | Area | Variant 1 (reviewer 1) | Variant 2 (reviewer 2) | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Section order | Frontmatter, DONE/NEXT table, H1, verdict, In plain words, What I checked, Findings (numbered list), Findings block | Frontmatter, H1, verdict header block, DONE/NEXT table, Inputs, Blocking findings (H3 per finding), Non-blocking findings, Independent assessment table, Acceptance-check audit, Review limits, Findings block | Low |
| S-002 | Plain-words opening | Has `## In plain words` with Background / What each answer does / Risks | No `## In plain words` section | Medium |
| S-003 | Record of what was checked | `## What I checked, and what held up`: per-task positive checks with file:line citations | `## Independent assessment of the inferred requirements` table (INF-001 to INF-010) plus `## Acceptance-check audit` per task and `## Review limits` (nothing run) | Medium |

Hierarchy depth: V1 max H2 with nested bullets; V2 max H3. Difference of one level (Low).

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | Task 4 second real-Git test: positive control `assert_plant_works` on `zz-last.dat` | F1 blocking: helper makes index-only entries (plan line 89), no file on disk, plain status runs no clean filter, control fails; helper cannot add the extra path | No finding; acceptance audit says "Actual runtime and the positive-control setup remain unverified until execution" | High |
| C-002 | Task 5 claim that its first case "can only pass when the production code sends the paths in batches" (plan line 109) | F2 blocking: the stand-in has no size bound, old one-call code passes; reason false | F4 non-blocking (Medium): same defect, but Tasks 3 and 4 pin batching | High |
| C-003 | Task 1 `GitFake.__call__` signature `limit=probes.OUTPUT_LIMIT` with a method-local import (plan line 34, conftest.py:78-79) | Says adding `limit` to `GitFake.__call__` "is enough"; no defect | F1 blocking: default evaluated at class definition, `probes` not imported at module level, NameError at conftest load | High |
| C-004 | Whether the chosen reading method is "bounded" (spec source.md:18-19, :24; plan lines 23, 32) | "The plan's production design (Tasks 1 and 2) holds up" | F2 blocking: output buffered whole and checked after child exits; bounds accepted size, not bytes read or retained | High |
| C-005 | Sync verification (spec source.md:27, effort breakdown line p4) | Not raised | F3 blocking (Missing): no task schedules sync verification | Medium |
| C-006 | Task 4 acceptance reason "the reply of `check-attr` is over 8 MiB" (plan line 95) | F3 minor: `ls-files` reply (about 10 MB) fails first; outcome unchanged | Not raised; audit says the test "checks the old output-size boundary directly" | Low |
| C-007 | Task 4 feeding index-info lines on stdin through the file's `git()` helper (test_git_config_hole.py:49-57) | F4 minor: helper has no stdin parameter; plan names no helper change | Not raised; audit says "The named helpers and integration marker exist" | Low |
| C-008 | Coverage of the spec's cheatsheet compatibility items (source.md:43-51) | Not raised as a finding; checks consumer rules in observation.py and Task 1 caller `commands.py:534` | F5 Medium: the Tier 1 coverage matrix (t1-card.md:11-32) has no explicit rows for them | Medium |
| C-009 | Task 3 run-time criterion "well under a second" (plan line 80) | Not raised | Noted in acceptance audit only (no precise cutoff, no timing record); not in the findings block | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Soundness of the production design of Tasks 1 and 2 | "The plan's production design (Tasks 1 and 2) holds up." (In plain words, Risks) | "The proposed limit does not bound reading" (F2, blocking) | High |
| X-002 | Grade of the Task 5 false batching claim | "F2, blocking" ("its stated reason is false") | "F4 ... Medium ... does not independently block the required batching behavior because Task 3 ... and Task 4 ..." | Medium |
| X-003 | Whether the Task 1 conftest change works as written | "`GitFake.__call__` (`tests/sweep/conftest.py:78`) is the only `probes._git` stand-in in `tests/`. Adding `limit` to it is enough." | "Following that instruction raises `NameError` while loading the test configuration" (F1, blocking) | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 1 | Task 4 second test positive-control defect (F1) | High |
| U-002 | Variant 1 | Task 4 old-code failure reason is `ls-files`, not `check-attr` (F3) | Low |
| U-003 | Variant 1 | `git()` helper lacks stdin (F4) | Low |
| U-004 | Variant 1 | Line-cited positive verification of Tasks 1, 2, 3 and 5 (line numbers, `_git` callers, `GitFake` sole stand-in, Budget clock, size arithmetic, observation.py rules) | High |
| U-005 | Variant 2 | `GitFake` default-argument NameError (F1) | High |
| U-006 | Variant 2 | Bounded-reading challenge to the chosen method (F2) | Medium |
| U-007 | Variant 2 | Sync-verification gap (F3) | Low |
| U-008 | Variant 2 | Coverage-matrix accounting gap for cheatsheet items (F5) and the INF-001 to INF-010 judgment table | Medium |
| U-009 | Variant 2 | Per-task acceptance-check audit, including the Task 3 timing criterion | Medium |

## Shared Assumptions

Agreement points scanned: both variants say FAIL; both find the Task 5 batching claim false (C-002); both accept the stricter exact-triple-count check of Task 2; both accept Task 3 as the test that pins batch sizes; neither flags Task 4 run time inside the per-call timeout as a defect.

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | Both grade a plan step blocking when following its literal text fails its own acceptance check (V1 F1, V2 F1) | A defect that the implementer would see at the first test run (a collection error, a failing control) still counts as blocking for a plan review, because the acceptance check rests on the literal text | UNSTATED | Yes |
| A-002 | Neither flags Task 4 run time | Real `git ls-files`, `check-attr` batches and `git status` over 90,000 index-only entries each finish inside `Budget().call_timeout()` (`min(per_call_s, remaining)`, probes.py:264-270), so the Task 4 tests read rather than hit the timeout guard | UNSTATED | Yes |
| A-003 | Both accept Task 2's exact count check | `git check-attr --stdin -z filter` (probes.py:112) returns exactly one triple per stdin path | STATED (V1 "each return exactly one triple per path"; V2 "complete attribute triples") | No |
| A-004 | Both accept Task 3 as the batching proof | Task 3's fake asserts batch sizes and joined stdin, so batching is pinned without Task 5 | STATED (V1 F2 fix text; V2 F4) | No |

Promoted shared-assumption diff points:

| # | Assumption | Impact | Status |
|---|------------|--------|--------|
| A-001 | [SHARED-ASSUMPTION] Literal-text defects that an implementer would fix at once are still blocking | Decides the grade of V1 F1 and V2 F1 | Open for debate |
| A-002 | [SHARED-ASSUMPTION] Task 4 real-Git calls finish inside the per-call timeout | If false, Task 4 rows come back `worktree not readable` (timeout) and the tests fail for a reason neither card names | Open for debate |

## Summary

- Total structural differences: 3
- Total content differences: 9
- Total contradictions: 3
- Total unique contributions: 9
- Total shared assumptions surfaced: 4 (UNSTATED: 2, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, C-004, X-001, X-003
- Debatable diff points (convergence denominator, S + C + X + promoted A): 3 + 9 + 3 + 2 = 17
- Taxonomy tags: L1 (surface) S-001, S-002, C-006, C-009; L2 (structural) S-003, C-005, C-007, C-008, X-002, A-001; L3 (state mechanics: guard, boundary, validation) C-001, C-002, C-003, C-004, X-001, X-003, A-002
- Similarity check: the variants share 1 of 9 findings topics; not substantially identical, debate proceeds
