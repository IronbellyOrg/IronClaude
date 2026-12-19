# Diff Analysis: Reviewer Card Comparison (second plan, issue 1452)

## Metadata

- Generated: 2026-12-18T20:39:00Z
- Variants compared: 2 (variant-1-original: reviewer 1, analyzer lens, haiku class; variant-2-original: reviewer 2, qa lens, opus class)
- Subject both cards review: plan TASK-WF-remediationSourc-20261218-202752.md against source.md (UC-1 pre-execution review); the plan replaces a first plan that failed review
- Total differences found: 14 diff points (structural 2, content 8, contradictions 1, shared assumptions 3) plus 6 unique contributions
- Focus areas: correctness, coverage, deviation-classification
- Categories: structural (2), content (8), contradictions (1), unique (6), shared assumptions (3)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Taxonomy |
|---|------|-----------|-----------|----------|----------|
| S-001 | Number of findings and grade spread | 1 finding (Blocking) | 8 findings: 2 Blocking, 4 Medium, 2 Note | Medium | L2 |
| S-002 | Model self-report | `reviewer_model_self_report: GPT-5.4` for the haiku-pinned slot | `Claude, served as claude-gw-tier1a` for the opus-pinned slot | Low | L1 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Taxonomy |
|---|-------|--------------------|--------------------|----------|----------|
| C-001 | The split count is made before Task 5 and never repeated | F1 Blocking (Decision): add a final count when Task 5 stays | F1 Blocking (Decision): same conclusion; adds that the plan expects 460 to 530 lines in total | Low | L2 |
| C-002 | No procedure for carrying out the split | not raised | F2 Blocking (Missing): no skip condition, branch or instruction in Task 5 | High | L2 |
| C-003 | New tests are run by id only in Task 4 | not raised | F3 Medium: Tasks 1, 2, 3, 5 run folders; the rewritten repair test need not pass | Medium | L2 |
| C-004 | The Task 4 sweep-payload test cannot use the sweep fixtures from tests/asks | not raised | F4 Medium: fixtures live in tests/sweep/conftest.py; record time hard-coded 10 minutes | Medium | L2 |
| C-005 | `_marker_key(ask)` signature against Task 5's dict views | not raised | F5 Medium (confirms Tier 1 card F1) | Medium | L2 |
| C-006 | Limits M18 and M21 missing from the pull request description duties | not raised | F6 Medium | Low | L2 |
| C-007 | Coverage matrix gaps and wrong mappings | not raised | F7 Note | Low | L1 |
| C-008 | Two test descriptions omit a needed condition (refusal record between copies; payload dictionaries carrying project_key) | not raised | F8 Note | Low | L3 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Whether the plan already carries a way to split | F1 treats the split as decided in Task 4 (plan line 112): the defect is the missing recount | F2: the plan has no step that carries out the split at all | Medium; decides whether M-level fix is a recount only or a recount plus a procedure |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 2 | No procedure for the split case (F2) | High |
| U-002 | 2 | Tests run by id in every task (F3) | Medium |
| U-003 | 2 | Fixture location of the Task 4 integration test (F4) | Medium |
| U-004 | 2 | `_marker_key` signature (F5) | Medium |
| U-005 | 2 | Missing limits M18 and M21 (F6) and matrix and test-description notes (F7, F8) | Low |
| U-006 | 1 | Explicit statement that no test was run (consequence text) | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | C-001 (both grade the recount Blocking (Decision)) | An executor builds Tasks 1 to 5 on one branch in plan order, so a count made after Task 4 cannot see Task 5 | UNSTATED | Yes |
| A-002 | C-001 | "Changed lines" means the numstat sum of everything outside .dev/tasks, and the plan's own 460 to 530 estimate is a fair predictor | UNSTATED | Yes |
| A-003 | C-001, C-002 | A defect in a plan's process rule (when to split) is Blocking when it changes which pull request holds a task, even though only text is edited | UNSTATED | Yes |

### Promoted shared-assumption diff points

| # | Assumption | Impact | Status | Taxonomy |
|---|------------|--------|--------|----------|
| A-001 | One branch, plan order | Decides whether the recount belongs at the end of Task 5 | Open | L3 |
| A-002 | What counts as the diff and the estimate's reliability | Decides the recount threshold | Open | L3 |
| A-003 | Process-rule defects grade Blocking | Decides the grade of C-001 and C-002 | Open | L2 |

## Summary

- Total structural differences: 2
- Total content differences: 8
- Total contradictions: 1
- Total unique contributions: 6
- Total shared assumptions surfaced: 3 (UNSTATED 3)
- Highest-severity items: C-002, X-001
- Taxonomy coverage: L1 (S-002, C-007), L2 (S-001, C-001 to C-006, X-001, A-003), L3 (C-008, A-001, A-002)
- Denominator for convergence: S 2 + C 8 + X 1 + A 3 = 14 diff points
