# Diff Analysis: reviewer-card comparison (issue 774 plan review)

## Metadata

- Generated: 2026-12-03T13:55Z
- Variants compared: 3 (variant-1 = reviewer 1 analyzer, variant-2 = reviewer 2 qa, variant-3 = reviewer 3 refactorer)
- Mode: A (--compare), depth quick, focus correctness, coverage, deviation-classification
- Categories: structural (1), content (16), contradictions (3), unique (6), shared assumptions (2)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Card layout | One findings table, verdict paragraph | Findings table, adherence summary, coverage note | Findings table, "sound (checked)" list, verdict | Low |

## Content Differences

Cell text: B = Blocking, M = Medium, N = Note, - = not raised.

| # | Topic | V1 | V2 | V3 | Severity |
|---|-------|----|----|----|----------|
| C-001 | Task 1: "per worker" drops the lineage unit, so the restart cap resets on every restart | B (Decision) | - | B (Decision) | High |
| C-002 | Task 1 acceptance check forbids a hunk at line 199 that the task requires | B (Decision) | B (Decision) | N | Medium |
| C-003 | Existing pin `1 per rolling 60 minutes, 2 per lineage` (test_worker_contract.py:443-449) fails after Task 1 and no task replaces it | B (Missing) | - | M | Medium |
| C-004 | No step re-fetches origin/integration (source.md:38) | B (Missing) | B (Missing) | M | High |
| C-005 | Task 16 "Depends on" list omits tasks | M (15; 7, 11-14) | - | M (4, 5, 7, 11-15) | Medium |
| C-006 | Task 6 "live" wording unsupported (source.md:45) | M | - | - | Medium |
| C-007 | Task 1 silent on cause classes and same-class rule (:201) | M | - | - | Low |
| C-008 | Task 2 edits :463, a line pinned word for word against `worker-brief.txt:26` and used as the swap key at `brief.py:121-127` | - | - | B (Decision) | High |
| C-009 | Task 1 Never-bullet rewrite contradicts the kept line 406 and the adoption row at 416 for claimed-issue agents | - | - | B (Decision) | High |
| C-010 | Constraints say docs and docstring edits only, but Tasks 15 and 16 edit Python tests | - | B (Decision) | - | Medium |
| C-011 | The stops-after-implementation message also sits at sc-issue-claim-pipeline-flag.md:162, not in Task 15 or Task 8 | - | - | M | Medium |
| C-012 | Task 14 quotes "acceptance pending"; lines 759 and 772 say "awaits your acceptance" | - | - | N | Low |
| C-013 | Plugin copy parity test already exists (test_routing_plugin_parity.py:38) | - | - | N | Low |
| C-014 | Task 11 lines 105-106 check has no criterion; Task 12 "changes only those lines" conflicts with the 772 prose | N | - | - | Low |
| C-015 | Task 2 acceptance misquotes line 463 | N | - | - | Low |
| C-016 | Coverage matrix omits the end-of-work restart boundary (source.md:45) | - | N | - | Low |

## Contradictions

| # | Point of conflict | V1 position | V2 position | V3 position | Impact |
|---|-------------------|-------------|-------------|-------------|--------|
| X-001 | Grade of C-002 | Blocking | Blocking | Note (hunks 196-201 form one diff hunk anyway) | Medium |
| X-002 | Grade of C-003 | Blocking (Missing) | not raised | Medium | Medium |
| X-003 | Grade of C-004 | Blocking (Missing) | Blocking (Missing) | Medium | Medium |

No card contradicts another on a fact; all three disagreements are about severity.

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V3 | C-008, the test and swap-key coupling of line 463 | High |
| U-002 | V3 | C-009, the Never bullet versus lines 406 and 416 | High |
| U-003 | V2 | C-010, the Constraints versus test edits conflict | Medium |
| U-004 | V1 | C-006, the unsupported "live" wording | Medium |
| U-005 | V3 | C-011, second copy of the stops-after-implementation message | Medium |
| U-006 | V1 | C-007, the cause classes at :201 | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The plan's line numbers (baseline 55ee4b49b) are still valid at the commit the executor will edit | All three cite plan and contract lines without checking they hold on the executing checkout | High: C-004 turns on it | UNSTATED, promoted (taxonomy L3: state) |
| A-002 | "Five restarts per worker" is the owner's exact wording and "per worker" has one meaning | C-001 agreed by V1 and V3; V2 never opened the owner answer | High: C-001 turns on it | UNSTATED, promoted (taxonomy L3: state, count) |

## Summary

- Total structural differences: 1
- Total content differences: 16
- Total contradictions: 3
- Total unique contributions: 6
- Total shared assumptions surfaced: 2 (UNSTATED: 2, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-001, C-004, C-008, C-009
- Similarity check: the cards differ on 11 of 16 content points, so they are not substantially identical; debate runs.
