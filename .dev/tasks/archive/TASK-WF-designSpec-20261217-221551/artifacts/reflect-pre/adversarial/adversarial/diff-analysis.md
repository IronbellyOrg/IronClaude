# Diff Analysis: reflect Tier 2 reviewer cards (UC-1, plan vs design spec)

## Metadata

- Generated: 2026-12-17T22:42Z
- Variants compared: 2 (variant-1 = reviewer-1-card, analyzer lens, sonnet class; variant-2 = reviewer-2-card, qa lens, haiku class). Each card's full findings and citations are in `../../panel/cards/reviewer-1.md` and `../../panel/cards/reviewer-2.md` (relative to this folder: `../../panel/cards/`).
- Subject under review: plan `.dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/TASK-WF-designSpec-20261217-221551.md`; spec `.dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/source.md`.
- Finding ids are per card: the two cards both use `F8` for different findings. They are written R1-F8 and R2-F8 below.
- Total differences found: structural (2), content (11), contradictions (5), unique (6), shared assumptions (4)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Card layout | Header, one-line disposition per Tier 1 finding, new findings, a "checked, no defect" list | Header, disposition per Tier 1 finding with a reason, new findings; no "checked, no defect" list | Low |
| S-002 | Severity labels | F1 CRITICAL blocking; F2-F4, R1-F8 MAJOR not blocking; F5-F7 MINOR | F1, F4, R2-F8, F9, F10 MAJOR and blocking; F5 MINOR | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| C-001 | Log-hash proof (Tier 1 F1; plan 34, 41, 51, 69, 74; spec 286-288) | Upheld, blocking (Decision), CRITICAL: live logs in the frozen set break the unchanged-hash checks | Upheld with a narrower claim, blocking (Decision), MAJOR: the plan freezes names and hashes but rereads originals | Medium |
| C-002 | Test files for Task 20 and Task 23 vs the 35-path allowed list | F2 upheld, MAJOR not blocking | Rejected as a proven failure: existing allowed test files can hold the tests | Medium |
| C-003 | Placement in issue-summary.md vs pinned lines 8-10 (Task 12) | F3 upheld, MAJOR not blocking (a missing instruction) | Rejected as a proven failure: a placement that keeps the pinned lines is permitted | Medium |
| C-004 | Commit boundaries (hook last and alone, one revert) | F4 upheld, MAJOR not blocking | F4 upgraded to blocking (Missing) | High |
| C-005 | Helper sentence labelled Task 9 (really Task 10) | F5 MINOR | F5 MINOR, adds that the final gate depends on Task 10 | Low |
| C-006 | Launch-guard refusal on hook test commands | F6 upheld, MINOR, unverified | Not upheld: refusal output not in evidence | Low |
| C-007 | Reading other projects' logs | F7 upheld as a MINOR note | Rejected as a deviation (the design requires it) | Low |
| C-008 | Task 27 (constants freeze) after the hook tasks | R1-F8 MAJOR not blocking: slice C cannot be last and alone | Folded into F4 only | Medium |
| C-009 | Completeness of the 26-row coverage matrix | Not raised (checks the 35-path count only) | R2-F8 blocking (Decision): the matrix omits whole design contracts; also two mappings need correction | High |
| C-010 | Task 29 changed-files check vs private working files | Not raised | F9 blocking (Decision): "every changed path must be allowed" rejects required working files and lacks a staged-file check | High |
| C-011 | Task 30 writes only text; no step for the owner's typed go, the monitored submission or the URL check (REQ-1298004) | Not raised | F10 blocking (Missing) | High |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Are F2/F3 defects? | Upheld as Medium defects: the plan gives no file or placement | Rejected: not proven to fail because a valid placement exists | Medium |
| X-002 | Severity of the missing commit boundaries | Not blocking | Blocking (Missing) | High |
| X-003 | Launch-guard note (F6) | Keep as an unverified note | Not upheld | Low |
| X-004 | F7 (other projects' logs) | Keep as a note | Reject as a deviation | Low |
| X-005 | Is the spec's slice ordering (spec 345) violated by Task 27? | R1-F8: yes ("the spec puts the constants before B's fixture") | Not claimed; the calibrator found the spec only says slice 0 comes before both | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | R1-F8 (Task 27 edits slice A and C files late) | Medium |
| U-002 | 1 | "Checked, no defect" list (35-path count, helper size 9,597 under 9,600, WC-20 pins, plugin copies) | Medium |
| U-003 | 2 | R2-F8 (matrix incomplete; two existing mappings wrong) | High |
| U-004 | 2 | F9 (changed-files gate wording) | High |
| U-005 | 2 | F10 (no submission or owner-go step in the plan) | High |
| U-006 | 2 | Reason-bearing dispositions for each Tier 1 finding | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The tasks run strictly one after another in numeric order, so "later task edits a file" is a real ordering fact | Both cards reason about Task 27, Task 8/10 and the hook tasks as sequential | Medium (decides F4, R1-F8, F5) | UNSTATED |
| A-002 | At least one live (still growing) log is in the frozen 50 at run time | Both accept F1; neither measured it (R1 relied on Tier 1's count, R2 said it did not verify). The reflect orchestrator measured on 2026-12-17: 19 of 2,386 logs over 1,000,000 bytes were modified in the last 60 minutes, 6 in the last 5 | High (decides whether F1 is blocking) | STATED (Tier 1 card) |
| A-003 | The plan itself is the unit that must deliver REQ-1298004 (a submission step), not the launch prompt's submit block that runs after the plan | R2-F10 assumes yes; R1 never raises it; the plan's own Goal says "delivered as one pull request" | High (decides F10) | UNSTATED |
| A-004 | "Blocking" means the reflect rubric (Decision, Missing, Safety), not the reviewer's own label | Both apply it in their claims | Medium | STATED |

## Summary

- Total structural differences: 2
- Total content differences: 11
- Total contradictions: 5
- Total unique contributions: 6
- Total shared assumptions surfaced: 4 (UNSTATED: 2, STATED: 2, CONTRADICTED: 0). Promoted to debate: A-001, A-003 (UNSTATED); A-002 and A-004 are recorded for the debate to accept or qualify.
- Highest-severity items: C-004, C-009, C-010, C-011, A-002, A-003
- Taxonomy tags: L1 surface: S-001, S-002, C-005, C-006, C-007; L2 structural: C-002, C-003, C-004, C-008, C-009, C-010, C-011, X-001, X-002, X-005; L3 state mechanics: C-001, A-001, A-002, A-003, A-004
