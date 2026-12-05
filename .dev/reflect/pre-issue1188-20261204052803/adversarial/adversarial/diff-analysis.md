# Diff Analysis: reviewer-card Comparison

## Metadata

- Generated: 2026-12-04T05:45:00Z
- Variants compared: 2 (variant-1 = reviewer 1, analyzer lens, model class haiku slot; variant-2 = reviewer 2, qa lens, model class opus slot)
- Total differences found: 20 diff points
- Categories: structural (2), content (11), contradictions (4), unique (6), shared assumptions (3)
- Focus: correctness, coverage, deviation-classification

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Section set | Verdict, Findings, Checked-no-defect, Brief items (C1, C3, C4, C5), Self-confidence | Same plus a `Coverage audit` section; Brief items cover C1, C2 | Low |
| S-002 | Finding granularity | 2 findings, both graded Blocking | 5 findings: 3 Medium, 2 Note, none Blocking | Medium |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Level |
|---|-------|--------------------|--------------------|----------|-------|
| C-001 | Task 3 acceptance (`test_dnsp_all_agents_fail_bypass.py` passes before Task 6) | Finding F1, graded Blocking (Decision) | Brief item C1 "confirmed" with the same evidence, but not listed as a finding | High | L3 |
| C-002 | Task 11 gate agent counts vs "(5 intermediate, 6 output or final)" floor | Finding F2, graded Blocking (Decision) | Not addressed (reviewer was told it was already found) | Medium | L3 |
| C-003 | Task 14 deletes whole command-matrix rows 846, 849, 850 | Not addressed (C2 not in its brief) | Finding F1, Medium: loses the mapping of three existing commands | Medium | L2 |
| C-004 | `Depends on` lines of Tasks 11 and 17 | Not addressed | Finding F2, Medium: Task 11 has none and Task 17 names only Task 16 | Medium | L2 |
| C-005 | Task 17 `make verify-sync` with stale dev copies | Not addressed | Finding F3, Medium: sync-dev never deletes; plan forbids touching dev copies | Medium | L3 |
| C-006 | Task 13 says the sentence is at line 11 | Not addressed | Finding F4, Note: it is at line 9 | Low | L1 |
| C-007 | Task 4 "20 agents" wording | Not addressed | Finding F5, Note: three more places still say 20 | Low | L1 |
| C-008 | Brief item C3 (re-assigning analyst slots changes a gate rule) | Refuted as stated; narrower count conflict kept (F2) | Not addressed | Medium | L2 |
| C-009 | Brief item C4 (orphan analysis template) | Refuted (Task 8 keeps the template) | Not addressed | Low | L2 |
| C-010 | Brief item C5 (line-number drift) | Confirmed as an observation, not a defect | Line references of Tasks 4, 7, 13, 15 re-verified as correct | Low | L1 |
| C-011 | Coverage of spec requirements | No missing work unit established | No spec requirement lacks a task; 40 grep hits all mapped | Low | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Overall verdict | FAIL (two Blocking findings) | PASS ("no Blocking finding") | High |
| X-002 | Is the Task 3 check a defect to be graded? | Yes, Blocking | Confirmed true in Brief items C1 yet absent from Findings, so ungraded | High |
| X-003 | Task 11 agent-count wording | Incompatible instructions, Blocking | No position | Medium |
| X-004 | Weight of the dependency/order problem | Fixed only for Task 3 (move the check or the order) | Wider: Task 11 and Task 17 share the same order problem; strict numeric order makes it work | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | F2: Task 11 conflict between "keep each gate's total" and the five-agent floor, evidenced at template lines 789-791 and 813 | High |
| U-002 | 2 | F1: Task 14 row deletion widened from one row to three | Medium |
| U-003 | 2 | F2: `Depends on` gaps for Tasks 11 and 17 | Medium |
| U-004 | 2 | F3: stale dev copies versus `make verify-sync` and the plan's own prohibition | Medium |
| U-005 | 2 | F4: wrong line number for the Task 13 sentence | Low |
| U-006 | 2 | F5: other "20 agents" mentions in the policy test | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Promoted |
|-------|------------|------------------|----------------|----------|
| A-001 | Acceptance criteria are executed when each task finishes (not only at the end), in plan order | Both rely on this when judging that Task 3's pytest check "cannot pass" or "works with strict numeric order" | UNSTATED | Yes |
| A-002 | The gate-count tables in `src/superclaude/templates/workflow/01_*` and `02_*` are normative for downstream skills, so a changed count changes behaviour | Both treat Task 11 edits as significant (V1 F2) or leave them unchallenged (V2) | UNSTATED | Yes |
| A-003 | The release tags v5.0.0, v6.0.0 and v6.1.0 exist locally, so Task 2's generator can hash the six files | Both accept Task 2 as sound; V2 states it did not check the tags | UNSTATED | Yes |

### Promoted shared assumptions

| # | Assumption | Impact | Status |
|---|------------|--------|--------|
| A-001 | Per-task acceptance runs at the task's position, in plan order | Decides whether C-001, C-004 are defects | Open |
| A-002 | Template gate tables are normative | Decides the grade of C-002 | Open |
| A-003 | Release tags are present locally | Task 2 acceptance depends on it | Open |

## Summary

- Total structural differences: 2
- Total content differences: 11
- Total contradictions: 4
- Total unique contributions: 6
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-001, X-001, X-002
