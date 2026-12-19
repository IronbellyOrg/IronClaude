# Diff Analysis: reflect reviewer cards (re-review of the regenerated issue 790 plan)

## Metadata
- Generated: 2026-12-01
- Variants compared: 2 (V1 = reviewer 1, analyzer lens, haiku class; V2 = reviewer 2, qa lens, opus class)
- Plan under review: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-072839/TASK-WF-design-20261201-072839.md (`PLAN`)
- Total differences found: 17 diff points
- Categories: structural (1), content (13), contradictions (1), unique (see U table, not counted as diff points), shared assumptions (2)

## Structural Differences

| # | Area | V1 | V2 | Severity |
|---|---|---|---|---|
| S-001 | Card layout | Analyzer layout: empty findings table, Deviations section, adherence summary (48 of 48), prose order walk as a task-by-task table | QA layout: findings table with 4 Medium and 5 Note rows, earlier-finding lines, checked list, prose order walk | Low |

## Content Differences

| # | Topic | V1 approach | V2 approach | Severity |
|---|---|---|---|---|
| C-001 | Earlier Blocking findings F1, F2, F4, F5 | All four resolved, with plan line evidence | All four resolved, with plan line evidence (same verdict, same lines) | Low (agreement) |
| C-002 | Earlier Medium and Note findings N1 to N12 | All resolved | All resolved; N1 resolved in wording but leaves a gap that becomes new finding M1; N8 resolved with one range slightly off (new Note N1) | Medium |
| C-003 | Command-line refusal case of T10 (Task 6 versus Task 8 and 9 bullets) | Not raised | M1 (Medium): Task 6 lists only direct-call and exit-2 cases for T10; Task 9 relies on a "refusal part" no task writes | Medium |
| C-004 | T13 render level | Not raised | M2 (Medium): T13 does not say it renders level `full`; at level `worktree` it can never pass | Medium |
| C-005 | Task 10 scope versus the Goal's "every existing pinned test" | Not raised | M3 (Medium): Task 10 runs six files only; other tests read the changed files; a vanished baseline id passes the check | Medium |
| C-006 | Task 11 bullet "each deferred item with its issue number" | Not raised | M4 (Medium): the closeout audit has no issue number yet | Medium |
| C-007 | Constraints bullet on line shifts (Task 7 moves lines "below 309") | Not raised | N1 (Note): the range should start at 299 | Low |
| C-008 | Naming rule bullet sits in Task 1 | Not raised | N2 (Note): checked before any round test exists | Low |
| C-009 | Optional rename in Task 7 | Not raised (calls the search guard safe) | N3 (Note): "nothing else cites it" cannot be true, so the rename never happens | Low |
| C-010 | T2 duty from the spec ("fix" as commit type) | Not raised | N4 (Note): Task 1's T2 text drops it | Low |
| C-011 | Render matrix and "passed" wording | Not raised | N5 (Note): worktree + submit only by direct call; "passed" ambiguous | Low |
| C-012 | Verdict and confidence | PASS, 0 findings, confidence 0.90 (calibrated 0.80) | PASS, 4 Medium and 5 Note, confidence 0.80 (calibrated 0.86) | Medium |
| C-013 | Coverage of the 48 labelled units | All 48 land in tasks | All land in tasks | Low (agreement) |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | Impact |
|---|---|---|---|---|
| X-001 | Does the plan hold new defects of substance? | "No new or still-open findings established"; "Fully adherent in the plan: 48" (V1 card, Findings and Adherence summary) | M1 to M4 stand as Medium findings (V2 card, Findings table) | Medium: the finding counts differ (0 Medium versus 4 Medium) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | V1 | Task-by-task static result table (Tasks 1 to 11) and a statement that the unselected `round` block leaves renders unchanged (orca_worktree.py:877-889) | Medium |
| U-002 | V1 | Explicit check that the optional rename in Task 7 is guarded by a repository search | Low |
| U-003 | V2 | M1 to M4 (four Medium findings with evidence and fix wording) | High |
| U-004 | V2 | N1 to N5 (five Notes) | Low |
| U-005 | V2 | Checks of the write-verb scan scope, T1 anchor uniqueness and other pinned tests (test_st8, test_pr4, test_r23, test_st12) | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The five baseline test files and `make lint` are green on the committed code | Both cards say they ran nothing and never checked baseline state | Medium: Task 1's zero-failure baseline and Task 10's checks assume it | UNSTATED as a risk in both verdicts (both name it only in a "not checked" line) |
| A-002 | The cited plan line numbers (PLAN:NN) refer to the plan file as it is on disk now | Both cite PLAN lines | Low: a stale line number would make a citation unfounded | UNSTATED |

## Summary
- Total structural differences: 1
- Total content differences: 13
- Total contradictions: 1
- Total unique contributions: 5
- Total shared assumptions surfaced: 2 (UNSTATED: 2, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: none High; Medium: C-002 to C-006, C-012, X-001, A-001
- Total diff points for convergence: 17 (S 1 + C 13 + X 1 + A 2)
- Taxonomy tags: L1 S-001, C-007 to C-011; L2 C-001, C-002, C-005, C-006, C-012, C-013; L3 C-003, C-004, X-001, A-001, A-002 (state and guard terms: guard, invariant, validation rule)
