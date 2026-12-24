# Diff analysis: reviewer card 1 (variant 1) against reviewer card 2 (variant 2)

Mode A, depth quick, focus: correctness, coverage, deviation-classification.

Note: the body was written after the advocates were launched (the first edit was blocked by a read-before-edit check).

## Structural differences

| ID | Difference | Severity | Level |
|----|------------|----------|-------|
| S-001 | Same card shape. Variant 2 adds two new findings (Q1, Q2); variant 1 has none. | Medium | L2 |

## Content differences

| ID | Topic | Variant 1 | Variant 2 | Severity | Level |
|----|-------|-----------|-----------|----------|-------|
| C-001 | F1 failing fixture | Blocking (Decision) | Blocking (Decision) | none | L3 |
| C-002 | F2 token cut point | Blocking (Safety), "earliest eligible prefix" | Blocking (Safety), "earliest uncovered eyJ", tests with eyJ payloads | Low | L3 |
| C-003 | F3 rerun does not repair | Blocking (Decision) | Blocking (Decision) | none | L3 |
| C-004 | F4 code comment on wrong redaction | does not hold, Note | partly holds, Medium | Medium | L1 |
| C-005 | F5 pinned command string | not blocking, Note | holds, Medium (list the test in Task 3) | Medium | L2 |
| C-006 | F6 reuse lost after fallback | Medium | Medium | none | L3 |
| C-007 | F7 caller statement | Note | Note | none | L1 |
| C-008 | F8 planning-name exemption | Note | Note | none | L2 |
| C-009 | Coverage summary | 11 requirements, 2 with blocking gaps | all 11 have a task | Low | L2 |
| C-010 | Q1 existing repair text wraps a damaged summary | absent | Blocking (Decision) | High | L3 |
| C-011 | Q2 missing refused test rows | absent | Medium | Medium | L3 |

## Contradictions

| ID | Claims in conflict | Level |
|----|--------------------|-------|
| X-001 | F4: "the warning example is true, not exhaustive" against "only URL-safe base64 over the cap is affected". | L1 |

## Unique contributions

Q1 (High value), Q2 (Medium value), both from variant 2.

## Shared assumptions

| ID | Assumption | Classification |
|----|------------|----------------|
| A-001 | Cutting before the earliest eligible eyJ is enough to close the leak (a carried piece then matches the jwt pattern). | UNSTATED, L3 |
| A-002 | No other existing test or tracked file under .dev/, besides the fixture named in F1, breaks under the new header rule. | UNSTATED, L3 |
| A-003 | A fresh capture without the two reuse options really rewrites a damaged summary. | UNSTATED, L3 |
