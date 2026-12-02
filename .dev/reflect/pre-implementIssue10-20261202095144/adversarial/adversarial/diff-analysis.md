# Diff Analysis: reviewer-card comparison (second reflect run, regenerated plan for issue 1009)

## Metadata

- Generated: 2026-12-02T10:06:00Z
- Variants compared: 3 (variant-1 reviewer 1 analyzer/sonnet, variant-2 reviewer 2 qa/haiku, variant-3 reviewer 3 refactorer/opus)
- Focus: correctness, coverage, deviation-classification
- Total differences found: 12
- Categories: structural (1), content (6), contradictions (2), unique (4), shared assumptions (2)

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|------|----|----|----|----------|
| S-001 | Card form | prior_blockers map plus findings F1-F4 | prior_blockers map plus findings F1-F2, checked and limits lists | prior_blockers map (with M6-M13 not-repeated list) plus findings F1-F5 | Low |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|-------|----|----|----|----------|
| C-001 | Prior blockers M1 to M4 | all resolved | all resolved | all resolved (and M6-M13 not repeated) | Low (all agree) |
| C-002 | Task 5 acceptance check on `./artifacts/diff-stat.log` (plan:87) | reads it as fine: Task 5's whole-diff check expects the `.dev/tasks` package | silent | F1 Blocking (Decision): the archived first-plan package also appears in the diff and the check says "only" the test, the document and "the package" | Medium |
| C-003 | Task 5 pytest command `-q` hides skip reasons (plan:83-86, :47, :60) | silent | F1 Blocking (Decision) in text (severity column MEDIUM): `-q` cancels the configured `-v` and gives no skip summary; add `-rs` | silent | Medium |
| C-004 | Leg C reflect half: `review cluster` inputs unnamed and output has no ledger rows | F1 Medium (cards folder, `--snapshot`, `--out`, `--coverage`; assert row fields on parse_block) | silent | F2 Medium (same inputs; names the existing pattern `tests/review/test_review_cluster_cmd.py:14-71`) | Low (agree) |
| C-005 | Leg B skip/xfail written as a decorator | F2 Note: needs a runtime skip | silent | F3 Medium: also a strict-xfail decorator hides "command line cannot be found" | Medium |
| C-006 | Coverage-matrix completeness | silent | F2 Medium: matrix is not an exhaustive inventory; plan covers the work | silent | Low |

## Contradictions

| # | Point of Conflict | V1 position | V2 position | V3 position | Impact |
|---|-------------------|-------------|-------------|-------------|--------|
| X-001 | Whether the Task 5 "lists only" diff check is broken | not broken (expects the package) | silent | broken (archive package also listed): Blocking | Medium |
| X-002 | Grade of the leg B decorator defect | Note | silent | Medium | Low |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | V1 | F3 Note: leg E's "Wave 4 invocation line" is not pinned (SKILL.md lines 40, 91, 115 mention `/sc:reflect --mode pre`) | Low |
| U-002 | V1 | F4 Note: leg A alone is not a cross-caller comparison; honest skip reporting is in the plan | Low |
| U-003 | V3 | F4 Note: the Rollback section covers reflect and spec-panel but the table has a cli-eval row; say the spec-panel entry suffices | Low |
| U-004 | V3 | F5 Note: `git diff --stat` omits untracked files, so the log does not prove the test file is part of the change | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | Line-level claims are true as read; no reviewer ran code or tests | All three cards cite lines only | Low | UNSTATED (promoted) |
| A-002 | At Task 5 time the archived first-plan package and the new package are both staged, so the diff lists them | V3 F1 relies on it ([INFERRED]); V1 and V2 do not address it | Medium | UNSTATED (promoted) |

## Summary

- Total structural differences: 1
- Total content differences: 6
- Total contradictions: 2
- Total unique contributions: 4
- Total shared assumptions surfaced: 2 (UNSTATED: 2, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-002, C-003, X-001
