# Diff Analysis: reviewer-card comparison

## Metadata
- Generated: 2026-12-03T12:23:00Z
- Variants compared: 2 (variant-1 = reviewer 1 card, analyzer; variant-2 = reviewer 2 card, qa)
- Total differences found: 11
- Categories: structural (1), content (6), contradictions (1), unique (3), shared assumptions (2)

## Structural Differences
| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Card shape | 2 blocking findings (F1, F2) plus 2 notes (N1, N2); all 4 cite file:line | 1 blocking finding (F1) plus 2 notes (F2, F3); all cite file:line and test line numbers | Low |

## Content Differences
| # | Topic | Variant 1 | Variant 2 | Severity | Level |
|---|-------|-----------|-----------|----------|-------|
| C-001 | Task 2 outcome check: succeeded contract with Orca `failed` | Blocking: plan accepts every such pair; WC-5 allows it only when an authorized commit failed or was refused; check should tell the two apart | Not raised | High | L3 (guard condition) |
| C-002 | Task 2 acceptance bullet for `keys_present=None` | Blocking: bullet says `()` is returned, but the task text says only the missing-key check is skipped | Not raised | Medium | L1 (wording) |
| C-003 | Task 3 report host | Not raised | Blocking: no host works: a new SECTIONS entry breaks the 13-section test; inside `_could_not_determine` the early return hides invalid contracts on other classes; filter must be any-note-starts-with | High | L2 (component) |
| C-004 | Seven-key rule (first-pass risk R1) | Note: not a defect, spec requires all seven keys | Note: matches the spec; side effect: test helper omits None-valued keys so contracts built with it get the invalid note | Low | L3 |
| C-005 | Task 4 / Task 1 edge cases | Not raised | Note: status in different case, whitespace-only question, non-mapping YAML, Orca `partial`, non-string status | Low | L3 |
| C-006 | Existing-test impact | Note: entry points exist | Note: checked builders, the new field's default, import limits, JSON key set, note rendering; all fine | Low | L2 |

## Contradictions
| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is Task 3 sound as written? | N2: cited report entry points exist and the 16 requirements are covered (no Task 3 defect) | F1: Task 3 cannot meet its own acceptance checks as written | Medium |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | 1 | Commit-exception precision (C-001) | High |
| U-002 | 1 | Acceptance-bullet contradiction for `keys_present=None` (C-002) | Medium |
| U-003 | 2 | Report-host defect with test and early-return evidence (C-003), plus filter rule | High |

## Shared Assumptions
| A-NNN | Assumption | Source agreement | Classification | Promoted |
|---|---|---|---|---|
| A-001 | The signal that a failed Orca outcome came from a refused or failed commit is not available to the sweep (so a precise check is impossible) | Both cards leave the exception check at "accept the pair" or do not consider a signal | UNSTATED | yes |
| A-002 | All seven WC-4 keys must be present on every contract, even a succeeded one (spec line 12-14 reading) | Both cards | STATED (source.md:12-14) | no |

## Summary
- Total structural differences: 1
- Total content differences: 6
- Total contradictions: 1
- Total unique contributions: 3
- Total shared assumptions surfaced: 2 (UNSTATED: 1, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-003
