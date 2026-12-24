# Diff Analysis: plan review card comparison

## Metadata
- Generated: 2026-12-24T20:13Z (done by the orchestrator)
- Variants compared: 2 (variant 1 = reviewer-1, analyzer; variant 2 = reviewer-2, qa)
- Categories: structural 1, content 5, contradictions 2, unique 4, shared assumptions 3

## Structural Differences
| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Card layout | table, a fix and detail prose per main finding, findings block | table, coverage counts, no fixes, findings block | Low | L1 |

## Content Differences
| # | Topic | Variant 1 | Variant 2 | Severity | Level |
|---|-------|-----------|-----------|----------|-------|
| C-001 | Unmeetable quiet check, plan:53 (scope and fix) | empty words and bare `$NAME`/reference forms; move them to Task 2 | the five empty literals only; no fix | Medium | L3 |
| C-002 | Task 4 miss list, plan:108-115 | F2, Medium: list is inaccurate | silent | Medium | L2 |
| C-003 | Unclosed quote or backtick, plan:35-36 | F3, Medium | silent | Medium | L3 |
| C-004 | `max_new_token: 4096`, plan:42/63/110 | F4, Medium | silent | Medium | L3 |
| C-005 | Coverage matrix in the reviewer brief | silent | F2, Note: matrix omits four obligations | Low | L1 |

## Contradictions
| # | Point of Conflict | Variant 1 | Variant 2 | Impact |
|---|-------------------|-----------|-----------|--------|
| X-001 | Is coverage complete? | "Each has a task" | "full-coverage claim is unsupported" (about the brief's matrix) | Low |
| X-002 | Deviation classification | 4 rows Drift, "plan-versus-spec gaps only" | 2 rows Drift in the table, but "Drift: 1 spec unit" | Low |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | 1 | Task 4 miss list (F2) | Medium |
| U-002 | 1 | Unclosed quote (F3) | Medium |
| U-003 | 1 | Single number after underscore-joined name (F4) | Medium |
| U-004 | 2 | Matrix omissions (F2) | Low |

## Shared Assumptions
| # | Source agreement | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | both cite plan:22 | The existing pattern stays byte for byte, so the added check can never remove a flag | STATED | no |
| A-002 | both block only on the plan:53 empty words | Every other quiet check and "fails when removed" check in plan:53 and plan:78-80 can be met as written | UNSTATED | yes, [SHARED-ASSUMPTION], L3 |
| A-003 | neither faults Task 3 | Task 3's comparison can run as written and its pass condition can be met | UNSTATED | yes, [SHARED-ASSUMPTION], L2 |

## Summary
- Highest-severity items: the shared plan:53 finding (both cards, blocking). No High-severity contradiction.
- Similarity skip does not apply (differences are far above 10%).
- Points in the convergence denominator: S-001, C-001 to C-005, X-001, X-002, A-002, A-003 = 10.
