# Diff Analysis: plan review card comparison

## Metadata
- Generated: 2026-12-24T06:41:00Z
- Variants compared: 2 (variant 1: analyzer card; variant 2: qa card)
- Total differences found: 8
- Categories: structural (1), content (3), contradictions (1), unique (2), shared assumptions (1)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Card layout | verdict, root cause, findings, checks, not checked | header block, empty deviation table, coverage list, summary, notes | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity |
|---|-------|-----------|-----------|----------|
| C-001 | Files skipped as a whole (state: skipped-file list) | blocking gap F1 | not examined | High |
| C-002 | Skipped test that moved lanes (guard of the new-test rule) | weakness F2, not blocking | not raised; calls the rule order consistent | Medium |
| C-003 | Where a rename line splits (parsing boundary) | weakness F3 | says rename reading is covered at plan lines 30-38 | Low |

## Contradictions

| # | Point of conflict | Variant 1 | Variant 2 | Impact |
|---|-------------------|-----------|-----------|--------|
| X-001 | Is every requirement met by the plan? | "one blocking gap" for REQ-1691001 and REQ-1691003 | "All five explicit requirements and five inferred requirements are represented" | High |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | 1 | Traces `tests/ci_support/record.py:136-141` against the comparison | High |
| U-002 | 2 | Points at the existing approved-change test (`test_selection_check.py:821-839`) as the check that old behaviour stays | Medium |

## Shared Assumptions

| # | Assumption | Source agreement | Impact | Status |
|---|------------|------------------|--------|--------|
| A-001 | Every skipped test still has a test id in the candidate record (variant 2 assumes it; variant 1 disputes it) | both accept the difference loop as the place to change | High | CONTRADICTED (`record.py:136-141`) |

## Summary
- Structural 1, content 3, contradictions 1, unique 2, shared assumptions 1 (UNSTATED 0, STATED 0, CONTRADICTED 1)
- Highest severity: C-001, X-001, A-001
