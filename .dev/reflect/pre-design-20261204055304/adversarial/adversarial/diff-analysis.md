# Diff Analysis: reflect reviewer-card comparison

## Metadata

- Generated: 2026-12-04T06:06:00Z
- Variants compared: 2 (variant-1 = analyzer card, haiku class; variant-2 = qa card, opus class)
- Subject of both variants: the same plan TASK-WF-design-20261204-054924 reviewed against the same spec source.md
- Total differences found: 13
- Categories: structural (2), content (6), contradictions (2), unique (4), shared assumptions (2)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Findings layout | Deviations table (Id, Category, Location, Grade, Claim, Evidence, Severity) holding one empty row | Findings table (id, grade, claim, evidence) holding nine rows | Low |
| S-002 | Closing sections | Adherence summary plus Notes | "What I checked and found sound" list | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|---|---|---|---|
| C-001 | Task 4 acceptance check that names `test_route_floor_guarantee_problems_catch_each_mutation` | States the guarantee checks were independently checked and the plan adherent | Grades it Blocking (Decision): the named test still passes when the sentence is removed; `test_route_floor_guarantee_paragraph_is_honest` is the test that fails | High |
| C-002 | Comment list in Task 8 (cli.py) | Says Task 8 requests no behavioral change | F2 Medium: the list omits `issue-dir-mismatch` raised by `_check_issue_dir` | Medium |
| C-003 | Task 9 dependency | Not examined | F3 Medium: Task 9 depends only on Task 8, so a dependency-ordered executor could run the gate early | Medium |
| C-004 | Coverage matrix (Wave 1B) | Not examined | F4 to F7 Notes: rows missing or mapped to the wrong task; all five unmatched rows are covered in substance | Low |
| C-005 | Pinned-test files for Task 3 | Says H2/H6 text was checked | F8 Note: `tests/skills/test_worker_contract.py` also pins H2 text and is not in Task 3's run | Low |
| C-006 | Strength of enforce tests 3 and 4 | Not examined | F9 Note: tests 3 and 4 also pass on today's code, so they do not prove `enforce` calls the check | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Overall verdict on the plan | "Verdict: PASS", "Fully adherent: 7", zero deviations (variant-1:5, :19) | "Verdict: FAIL" because one acceptance check names the wrong test (variant-2:3) | High |
| X-002 | Whether the guarantee-test wiring is correct | "Independently checked the existing ... guarantee checks, stage-text checks" (variant-1:33) | The mutation test cannot detect removal of the new sentence (variant-2, F1) | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | Variant 1 | Adherence summary: seven source items audited, mapped to Tasks 1 to 9 | Medium |
| U-002 | Variant 1 | States the review was static and that no runtime PASS is claimed | Medium |
| U-003 | Variant 2 | F1 to F3: one Blocking and two Medium findings with file:line evidence | High |
| U-004 | Variant 2 | "Found sound" list: checks that confirm Tasks 1, 2, 5, 6, 7 and 8 target real code | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The test names and behavior that the source and the plan quote for the guarantee wiring are accurate | Both variants accept Task 4's acceptance wording without re-deriving what the named test does (variant 1 explicitly; variant 2 only for the other tasks) | High | UNSTATED, promoted |
| A-002 | The two enforce tests that pass on today's code (held chain, stage exemption) are meant to guard the new behavior | Both accept Task 2's four-test list | Medium | UNSTATED, promoted |

## Summary

- Total structural differences: 2
- Total content differences: 6
- Total contradictions: 2
- Total unique contributions: 4
- Total shared assumptions surfaced: 2 (UNSTATED: 2, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-001, X-001, X-002, A-001
