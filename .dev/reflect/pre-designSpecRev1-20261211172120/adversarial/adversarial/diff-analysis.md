# Diff Analysis: reviewer-card comparison (UC-1 second review of the regenerated plan for issue 1209)

Short names: V1 is `variant-1-original.md` (reviewer 1, persona analyzer, sonnet slot). V2 is `variant-2-original.md` (reviewer 2, persona qa, haiku slot). PLAN is `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md`. SOURCE is `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md`. Finding ids F1 to F6 (V1) and F1 to F3 (V2) name different findings; they are written V1-F1 and V2-F1 below.

## Metadata

- Generated: 2026-12-11
- Variants compared: 2
- Total differences found: 28
- Categories: structural (4), content (9), contradictions (3), unique (9), shared assumptions (3)

## Structural Differences

| # | Area | V1 | V2 | Severity | Taxonomy level |
|---|------|----|----|----------|----------------|
| S-001 | Layout | Prose analysis with a long "what traces cleanly" list, then six findings | Three narrative findings, a deviations table, an adherence summary | Low | L1 |
| S-002 | Overall verdict | "no blocking defect and six minor ones" | "FAIL, three blocking findings" | High (see X-001) | L1 |
| S-003 | Citation path form | repo-relative paths, as the brief asked | absolute paths in the findings block and prose | Low | L1 |
| S-004 | Severity labelling | prose, flags and block agree: one MAJOR non-blocking, five MINOR | table labels HIGH or MEDIUM, block says MAJOR and blocking true for all three | Medium | L2 |

## Content Differences

| # | Topic | V1 approach | V2 approach | Severity |
|---|-------|-------------|-------------|----------|
| C-001 | Task 10 dependency on Task 7 | V1-F1: Task 10 pins the contract clause that Task 7 writes but does not list Task 7; MAJOR, non-blocking | not raised | Medium |
| C-002 | Task 7 acceptance bullet on "no send to a released terminal" | V1-F2: the bullet says the unchanged line 459 "carries" the rule; line 459 sends the hand-back to the agent in the terminal; the real carrier is Task 14; MINOR | not raised | Low |
| C-003 | Task 12 classification scope | V1-F3: Task 12 lists only the `gh pr` or `gh api` lines Task 2 adds to `settle.sh`; the scan also walks Markdown files; Tasks 3 to 5 may add such text; MINOR | not raised | Medium |
| C-004 | Task 8 wording "terminal close stay banned" | V1-F4: `NEVER_IN_A_SCRIPT` has no terminal-close entry today; MINOR | not raised | Low |
| C-005 | Task 5 Will bullet | V1-F5: the Will bullet must equal the `SKILL.md` Will Do line; not checked until Task 11; MINOR | not raised | Low |
| C-006 | Task 2 implicit helper calls and the issue number for gate 8 | V1-F6: `make_work`, `resolve_repo` and the source of the issue number are not stated; MINOR | not raised | Low |
| C-007 | Required check after every edit group (SOURCE:333) | not raised | V2-F1: the plan defers the three-file run to Task 13 and earlier groups cannot pass it; blocking | Medium |
| C-008 | New O9 limit against the retained key phrase (Task 12) | V1 says the new O9 text keeps all six pinned phrases and finds no problem | V2-F2: the new limit `` `/sc:closeout` itself ends `` overlaps the key phrase `ends the finished worker's terminal ...`; deleting it breaks the key phrase first, so `test_deleting_one_limit_fails_only_its_order` raises "O9 key phrase" instead of "O9 limit"; blocking | High |
| C-009 | The command's STOP rule "a flag with no value" against the value-less `--handback-clear` (Task 5, Task 11) | V1 checks the line budget of Task 5 (98 to 100) and not the STOP rule | V2-F3: `closeout.md:39-41` refuses "a flag with no value"; a valid `--handback-clear` would be refused; blocking | High |

## Contradictions

| # | Point of Conflict | V1 position | V2 position | Impact |
|---|-------------------|-------------|-------------|--------|
| X-001 | Does the plan have a blocking defect | No blocking defect | Three blocking defects | High |
| X-002 | Label of V2's own rows (intra-variant) | not applicable | The table labels F1 and F3 MEDIUM; the block marks all three MAJOR and blocking true | Medium |
| X-003 | Does Task 12's whole-file acceptance pass | Task 12's pins are checked and hold (the O9 tuple keeps all six pinned phrases) | It cannot pass: the new limit breaks the deletion test | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V1 | Task 10 lists no dependency on Task 7 (C-001) | Medium |
| U-002 | V1 | Wrong rationale in Task 7's acceptance bullet (C-002) | Low |
| U-003 | V1 | Markdown lines also reach the write-verb scan (C-003) | Medium |
| U-004 | V1 | "terminal close stay banned" misdescribes `NEVER_IN_A_SCRIPT` (C-004) | Low |
| U-005 | V1 | The Will bullet equality is unchecked until Task 11 (C-005) | Low |
| U-006 | V1 | Task 2 omits helper calls and the gate 8 issue number source (C-006) | Low |
| U-007 | V2 | The after-every-edit-group check frequency (C-007) | Medium |
| U-008 | V2 | The O9 limit overlaps the key phrase (C-008) | High |
| U-009 | V2 | The no-value option conflicts with the STOP rule (C-009) | High |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|-------|------------|------------------|----------------|--------|--------|
| A-001 | A task's acceptance check binds at the point of that task, not only at the end of the plan | C-001, C-007 | UNSTATED | Decides whether C-001 and C-007 are defects or ordering conveniences | Promoted |
| A-002 | A defect is repaired by changing the plan (and the design copy it follows), not by changing the existing tests or sources outside the plan's edit list | C-008, C-009 | UNSTATED | Decides where the repair of C-008 and C-009 is made | Promoted |
| A-003 | The plan and the design did not change between the snapshot and the reviewers' reads | all citations | UNSTATED | If false, line citations drift | Promoted |

## Summary

- Total structural differences: 4
- Total content differences: 9
- Total contradictions: 3
- Total unique contributions: 9
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: S-002, C-008, C-009, X-001, X-003
- Total diff points for convergence: S 4 + C 9 + X 3 + A 3 = 19
