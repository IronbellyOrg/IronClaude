# Diff analysis: two review cards of one plan (Mode A, depth quick)

Focus: correctness, coverage, deviation-classification.
Variant 1 = `variant-1-original.md` (analyzer, haiku, verdict FAIL). Variant 2 = `variant-2-original.md` (qa, opus, verdict PASS).

## Structural differences

| ID | Level | Difference | Severity |
|----|-------|------------|----------|
| S-001 | L1 | Variant 1 lists N1 to N3 only. Variant 2 lists N1 to N3 plus four new findings (QA1 to QA4). | Low |

## Content differences

| ID | Level | Topic | Variant 1 | Variant 2 |
|----|-------|-------|-----------|-----------|
| C-001 | L3 | N1 grade: order of the header check and the size limit (a guard) | Blocking (Decision) | Medium |
| C-002 | L3 | N2 grade: re-running a capture over the same file (state) | Blocking (Safety) | Medium |
| C-003 | L2 | N1 fix | header check before size check and before the early return; oversized damaged case | same, plus say what to do with raw output that only quotes a header |
| C-004 | L2 | N2 fix | cited check before the repair; if cited keep and report | rewrite only when uncited AND proven new; state the legacy-run case |

## Contradictions

| ID | Level | Contradiction |
|----|-------|---------------|
| X-001 | L2 | Overall verdict: FAIL (Variant 1) against PASS (Variant 2). It follows from C-001 and C-002. |

## Unique contributions (Variant 2 only)

| ID | Claim | Value |
|----|-------|-------|
| QA1 | No acceptance check covers running the repair without the two naming options | Medium |
| QA2 | The "new token tests fail on the unchanged file" check is weak | Medium |
| QA3 | The "another pattern's match does not cover a candidate" rule has no test | Medium |
| QA4 | The git skill text still describes the refusal as oversized or spool files only | Low |

## Agreement points (not debated)

- Earlier blockers F1, F2, F3, Q1: both cards say resolved.
- N3 (a test pinning the edited wording is not run by Task 2): both say holds, Medium.

## Shared assumptions

| ID | Level | Assumption | Class |
|----|-------|------------|-------|
| A-001 | L3 | The header guard must sit before the "not a generated file" early return in `decide` | STATED |
| A-002 | L3 | A summary can reach a damaged state at run time although `capture` writes valid ones | UNSTATED, promoted to [SHARED-ASSUMPTION] |

Total diff points: 8 (S 1, C 4, X 1, A 2).
