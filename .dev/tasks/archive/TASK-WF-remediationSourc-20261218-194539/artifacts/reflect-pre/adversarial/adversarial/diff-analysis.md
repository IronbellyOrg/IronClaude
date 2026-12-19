# Diff Analysis: Reviewer Card Comparison

## Metadata

- Generated: 2026-12-18T19:59:30Z
- Variants compared: 2 (variant-1-original: reviewer 1, analyzer lens, haiku class; variant-2-original: reviewer 2, qa lens, opus class)
- Subject both cards review: plan TASK-WF-remediationSourc-20261218-194539.md against source.md (UC-1 pre-execution review)
- Total differences found: 15 diff points (structural 3, content 8, contradictions 1, shared assumptions 3) plus 7 unique contributions
- Focus areas: correctness, coverage, deviation-classification
- Categories: structural (3), content (8), contradictions (1), unique (7), shared assumptions (3)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Taxonomy |
|---|------|-----------|-----------|----------|----------|
| S-001 | Number of findings (granularity) | 2 findings | 9 findings | Medium | L2 |
| S-002 | Grade spread | 2 Blocking | 3 Blocking, 2 Medium, 4 Note | Medium | L2 |
| S-003 | Path form of evidence and extra fields | absolute paths; a `limitations` block | repo-relative paths; no `limitations` block | Low | L1 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Taxonomy |
|---|-------|--------------------|--------------------|----------|----------|
| C-001 | Pull request description duties missing from the plan (spec line 7) | F2 Blocking (Missing): only the proposal for the settled-elsewhere rule | F3 Blocking (Missing): the proposal, the split notice and the seven outside files; cites the owner ruling file | Low | L2 |
| C-002 | Task 1 test "a person's reply between two equal copies gives two asks" through the sweep helpers | F1 Blocking (Decision): cannot pass, the detector drops the earlier marker after a reply (sweep/asks.py:108; test helper at tests/sweep/test_asks.py:1397) | not raised; F7 says the plan carries spec line 11 at plan line 29 | High | L3 |
| C-003 | Measuring the diff against the 400 line cap | not raised | F1 Blocking (Missing): no task step counts the diff or decides the split | Medium | L2 |
| C-004 | Where the full gate (make test, make lint, make verify-sync) and the file-list check run | not raised | F2 Blocking (Missing): only in Task 5, which the plan expects to split off | Medium | L2 |
| C-005 | How the "five equal marker copies relays one message" test builds its payload | not raised | F4 Medium: unspecified; a hand-made payload relays five messages | Medium | L2 |
| C-006 | Task 5 acceptance "old pending view is still settled by a later reply" has no listed test | not raised | F5 Medium | Medium | L3 |
| C-007 | `record_scan` guarantee for expired asks has no direct test | not raised | F6 Note | Low | L2 |
| C-008 | Coverage matrix gaps, "38 callers" wording, owner D1 wording | not raised | F7, F8, F9 Notes | Low | L1 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Whether Task 1's acceptance (reply between copies leaves two asks) is satisfiable as written | Not satisfiable through the sweep helpers: Blocking (F1, citing sweep/asks.py:108 and plan lines 31 and 35) | Treats Task 1 as carrying spec line 11 and the spec's reply rule; raises nothing against it (F7 cites plan line 29) | High; decides whether the plan needs a Task 1 correction |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | The Task 1 reply-between-copies test cannot pass at the sweep level; the two-ask outcome exists only in the decision-ledger reader | High |
| U-002 | 1 | `limitations` statement (no commands run, runtime unverified) | Low |
| U-003 | 2 | No step measures the 400 line diff cap or decides the split | Medium |
| U-004 | 2 | The full gate and file-list check sit only in Task 5, the task the plan expects to split off | Medium |
| U-005 | 2 | Payload construction of the relay "one message" test | Medium |
| U-006 | 2 | Missing test that a later reply settles the old pending view | Medium |
| U-007 | 2 | `record_scan` test gap, "38 callers" wording, owner D1 wording check | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | C-001 (both grade the missing pull request description Blocking) | A pull request description duty belongs in the implementation plan, although the plan's executor does not write the pull request | UNSTATED | Yes |
| A-002 | C-001, C-003 (both treat the Constraints section as not carrying a requirement) | A requirement stated only in the Constraints section counts as absent in substance, because only task acceptance criteria are run | UNSTATED | Yes |
| A-003 | C-003, C-004 (the gate and the cap are judged by task acceptance only) | The plan's tasks are executed in isolation, so a check that is not in a task acceptance criterion is never run (the dispatch's own regression gate before commit is not counted) | UNSTATED | Yes |

### Promoted shared-assumption diff points

| # | Assumption | Impact | Status | Taxonomy |
|---|------------|--------|--------|----------|
| A-001 | Pull request description duties are plan content | Decides whether C-001 is Blocking or Medium | Open | L2 |
| A-002 | Constraints-only text is not a deliverable | Decides the grade of C-001, C-003, C-004 | Open | L2 |
| A-003 | Task acceptance is the only check that runs (guard condition on the executor) | Decides the grade of C-003 and C-004 | Open | L3 |

## Summary

- Total structural differences: 3
- Total content differences: 8
- Total contradictions: 1
- Total unique contributions: 7
- Total shared assumptions surfaced: 3 (UNSTATED 3, STATED 0, CONTRADICTED 0)
- Highest-severity items: C-002, X-001
- Taxonomy coverage: L1 (S-003, C-008), L2 (S-001, S-002, C-001, C-003, C-004, C-005, C-007, A-001, A-002), L3 (C-002, C-006, X-001, A-003)
- Denominator for convergence: S 3 + C 8 + X 1 + A 3 = 15 diff points
