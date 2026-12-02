# Diff Analysis: plan-review card comparison

## Metadata
- Generated: 2026-12-02
- Variants compared: 3 (V1 reviewer-1 analyzer/sonnet; V2 reviewer-2 qa/haiku; V3 reviewer-3 refactorer/opus)
- Total differences found: 12 distinct findings + 3 shared assumptions
- Categories: structural (3), content (12), contradictions (2), unique (6), shared assumptions (3)
- Focus: correctness, coverage, deviation-classification

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|------|----|----|----|----------|
| S-001 | Finding labels | F1-F8 with Blocking/Medium/Note labels, citations per finding | F1-F4 with Blocking basis plus a separate "Severity label" HIGH/MEDIUM that disagrees with the Blocking label on F2 and F4 | F1-F6 plus a "No problems found" list | Low |
| S-002 | Evidence form | file:line for plan and code | "Evidence read" lines, plan lines plus code ranges | file:line for plan and code | Low |
| S-003 | Coverage statement | Tasks 1 and 3 "nothing found" | Adherence summary: Tasks 1 and 3 adherent; admits RP-4 plan not read | Lists checked-clean areas and "Not checked" | Low |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|-------|----|----|----|----------|
| C-001 | Task 7 wonsol asserts vs allowed-files list | F1 Blocking (Decision) | absent | F1 Blocking (Decision) | High (duplicate) |
| C-002 | Task 5 ledger keys (`reviewers`, `confidence`, member keys) | F2 Blocking (Missing) | absent | F2 Blocking (Missing) | High (duplicate) |
| C-003 | Task 2 null anchor in carried-row branch | F3 Medium | F2 "Blocking (Missing)" but labelled MEDIUM | F4 Medium | Medium (three-way duplicate, grades differ) |
| C-004 | Task 5/6 verdict vs ledger rows; count populations | F4 Medium (verdict FAIL with empty brief_ids) | F1 Blocking (Decision) (confirmed count vs priors/labels) | absent | High (different angles on the same equality check) |
| C-005 | Task 6 fixture route / priors path into `begin` | F5 Medium | absent | absent | Medium |
| C-006 | merge_round refusal true only for some review numbers | absent | absent | F3 Medium | Medium |
| C-007 | Depends on chain (Tasks 3, 4 vs 7) | absent | absent | F5 Medium | Medium |
| C-008 | Task 1 helper and import leftovers | absent | absent | F6 Note | Low |
| C-009 | Negative-test list narrower than stoprule refusals | absent | F3 Blocking (Missing) | absent | Medium-High |
| C-010 | No pr-submit step in Task 7 | absent | F4 Blocking (Missing), labelled MEDIUM | absent | Medium |
| C-011 | Label case, CAP_SENTENCE `in` | F8 Note | absent | absent | Low |
| C-012 | Minor mapped to open vs deferred; RP-4 rule 3 departure | F6, F7 Notes (not defects) | absent | absent | Low |

## Contradictions

| # | Point of Conflict | V1 | V2 | V3 | Impact |
|---|-------------------|----|----|----|--------|
| X-001 | Grade of the carried-row null anchor (C-003) | Medium | Blocking (Missing) | Medium | Medium; decided by the grading rule and the code |
| X-002 | Whether the Task 6 count equality fails on the fixture (C-004) | holds only on the fixture, so a defect elsewhere | fails even on the fixture (priors add rows) | not raised | High; code-checkable at stoprule.py:1165-1196 and 1233-1257 |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | V1 | Verdict/ledger disagreement mechanism (stoprule.py:1156-1184 vs ledger.py:273-274) | High |
| U-002 | V1 | Fixture-route analysis of `check` recomputing grade records (stoprule.py:1608-1639) | Medium |
| U-003 | V2 | Refusal-coverage gap against stoprule's chain and final/verdict checks | Medium |
| U-004 | V2 | Missing pr-submit step | Medium (needs plan-text check) |
| U-005 | V3 | merge_round round-number logic (ledger.py:114-118) | Medium |
| U-006 | V3 | Depends-on chain and Task 1 lint leftovers | Medium/Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact |
|-------|------------|------------------|----------------|--------|
| A-001 | Plan lines 97 and 103 list every key `from_stoprule` must write (an executor follows the list literally and does not read ledger.py) | C-002 (V1, V3) | UNSTATED | Decides whether C-002 is Missing or a mere elaboration |
| A-002 | The reviewer brief lines (RP-4 requirements, "Done-when") are part of what "named by the task or acceptance criteria" means | C-009, C-010 (V2) | UNSTATED | Decides whether C-009 and C-010 are Missing at all |
| A-003 | The Task 7 allowed-files check is run mechanically and any extra file fails it | C-001 (V1, V3) | STATED (Task 7 text) | Makes C-001 a Decision defect |

## Summary
- Total structural differences: 3
- Total content differences: 12
- Total contradictions: 2
- Total unique contributions: 6
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-004
