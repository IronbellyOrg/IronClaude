# Diff Analysis: plan review card comparison

## Metadata
- Variants compared: 2
- Categories: structural (1), content (5), contradictions (2), unique (5), shared assumptions (1)

## Structural Differences
| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Card shape | Findings plus a "checked and sound" list | One finding plus a coverage audit | Low |

## Content Differences
| # | Topic | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| C-001 | Full suite, lint and sync checks named in source.md:25 but in no plan task | Not raised | Blocking omission | High |
| C-002 | Task 5 acceptance check about files the guide bullet names (plan line 91) | Blocking: cannot pass | Not raised | High |
| C-003 | Report meaning settled by a coordinator message, not a person (source.md:13) | Medium | Not raised | Medium |
| C-004 | "line 23" of the handoff document in the same guide bullet | Note | Not raised | Low |
| C-005 | Signed-in account not dropped by the report without owner_account_id | Note | Not raised | Low |

## Contradictions
| # | Point of Conflict | Variant 1 | Variant 2 | Impact |
|---|---|---|---|---|
| X-001 | Is there a blocking defect in an acceptance check | Yes, Task 5 | "no confirmed blocking defect" among the other criteria | High |
| X-002 | Are all required work items planned | "The issue's four points each have a task", no gap raised | Final verification is missing and blocking | Medium |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | 1 | Task 5 unpassable check | High |
| U-002 | 1 | Decision provenance | Medium |
| U-003 | 1 | Handoff line number | Low |
| U-004 | 1 | Signed-in account edge | Low |
| U-005 | 2 | Missing final verification | Medium |

## Shared Assumptions
| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The five-account test can be built with the existing test helpers or a small local one | Neither raises the fake-runner need | Low | UNSTATED |

## Summary
- Total diff points for convergence: 9 (S 1, C 5, X 2, A 1)
