# Diff Analysis: reviewer-card comparison (plan review of TASK-WF-issue1479Release-20261220-155944)

## Metadata

- Generated: 2026-12-20T16:14:00Z
- Variants compared: 2 (Variant 1 = reviewer 1, analyzer persona, sonnet class; Variant 2 = reviewer 2, qa persona, haiku class)
- Focus: correctness, coverage, deviation-classification
- Total differences found: 14
- Categories: structural (2), content (6), contradictions (2), unique (8 contributions, counted inside content), shared assumptions (2)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Granularity | 8 deviation rows plus an advisory correctness-gap table | 4 deviation rows, no correctness-gap table, an explicit "Review outcome: FAIL" line | Low |
| S-002 | Grade vs label columns | Rows carry a bold grade and a separate severity label; row 5 grade "Blocking (Decision)" disagrees with its MEDIUM label | Every row is "Blocking" while every label is MEDIUM | Medium |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Person-activation text and its test pin | Two separate blockers: row 1 (`refs/promote.md:71` untouched, Task 5's grep fails) and row 2 (`tests/skills/test_release_testing_protocol.py:1032-1035` pins the `refs/run.md:33` sentence Task 5 deletes) | One blocker (row 1) covering both | Low |
| C-002 | End-to-end proof deliverable | Row 5: Task 12's `ready` and G06 entry evidence goes only to `./artifacts/`, not `.dev/issues/1479/proof/` (location) | Row 3: the source asks for ONE proof task; the plan spreads it over Tasks 8, 9, 10, 12, and Task 12 cannot write under `proof/` (scope and location), Blocking (Missing) | Medium |
| C-003 | Task 10 (A5) acceptance | Row 8 (Note): the plan's example wording would fail the `a5_problems` regex if copied | Row 4 (Blocking): the acceptance lacks the PRECONDITION counts and the validated judge ruling, so an unexercised run could pass | High |
| C-004 | Task 3 (rehearsal test) | Listed as fully adherent | Row 2 (Blocking): Task 3 rewrites a prose check into another prose check, against the plan's own constraint | Medium |
| C-005 | New script vs existing tests | Row 3 (Blocking, Regression): `live-session.sh` breaks `test_release_testing_e2e_install.py:849-857` (exact script list), `test_release_testing_build_template.py:1772-1777` (G01 presence loop at `G01-routing-help.md:68`) and the branch-word scan of `test_release_testing_promote.py:448,469-477` | Not raised | High |
| C-006 | Live proof and run discipline | Rows 4, 6, 7: the scripted-tier-on-workspace method is not written in any task (Blocking); `send`, `open --shell` and the `exited` wait end are never run live (Medium); no rule for a script defect found in Tasks 8-10, no `ready` before them, no source for `--version` (Medium) | Not raised | Medium |

## Contradictions

| # | Point of conflict | Variant 1 position | Variant 2 position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is Task 3 adherent? | "Fully adherent: 5 (Tasks 1, 2, 3, 7, 11)" | Task 3 contradicts "deleted, never rewritten to pin the new text" (plan line 19 vs line 52) | Medium |
| X-002 | Grade of the proof-location finding | Row 5 text "Blocking (Decision)", label MEDIUM; summary lists it under Blocking | Same defect inside row 3 as "Blocking (Missing)" | Low |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | 1 | New script breaks three existing tests and the G01 presence loop (C-005) | High |
| U-002 | 1 | Scripted tiers on the workspace: method missing from every task (row 4) | High |
| U-003 | 1 | `send`, `open --shell`, `exited` never proven live (row 6) | Medium |
| U-004 | 1 | No rule for script defects found in live tasks; no `ready` before Tasks 8-10 (row 7) | Medium |
| U-005 | 1 | `record.sh:672` dead `C?` capture (advisory) | Low |
| U-006 | 2 | Task 10 acceptance lacks PRECONDITION counts and judge ruling (row 4) | High |
| U-007 | 2 | Task 3 rewrites a prose pin (row 2) | Medium |
| U-008 | 2 | The proof is required as ONE task (row 3) | Medium |

## Shared Assumptions

Agreement points: both variants accept the plan's Task 1 (one row per group) and Task 2 (record fixture move) as correct; both accept `design.md` as the build target; both read the plan's Constraints as binding.

| # | Assumption | Source agreement | Classification | Promoted |
|---|------------|------------------|----------------|----------|
| A-001 | The design's flow (`design.md` section 5) is consistent with the step files it edits, so a plan that follows the design inherits no contradiction | Both audit the plan against the design and never the design against the step files | UNSTATED (and CONTRADICTED by evidence: `design.md` line 93 and plan Task 5 post SKIP for every affected row "A5 too", while plan Task 10 line 143 and `XC-cross-cutting.md` keep A5 "never SKIP") | Yes |
| A-002 | One live run on the shared test workspace is enough to prove a step, so a single passing run settles Tasks 8-10 | Both accept "run once and fix until it ends as written" | UNSTATED (the 1478 proof saw a run-to-run varying `gh issue view` call in A5 Part 3: `t7-load-update.md`) | Yes |
| A-003 | Prose-pinning tests broken by changed text are deleted, not rewritten | Both | STATED (plan line 19) | No |

## Summary

- Total structural differences: 2
- Total content differences: 6
- Total contradictions: 2
- Total unique contributions: 8
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0 as classified; A-001 carries contradicting evidence)
- Highest-severity items: C-003, C-005, U-001, U-002, U-006
