# Refactoring Plan: merged reviewer card

## Overview

- Base variant: Variant 1 (reviewer-1-analyzer-sonnet), selected by score 0.8282 vs 0.7085 (base-selection.md)
- Incorporated: Variant 2 rows 3, 4 and 2; debate shared assumption A-001; Round 2.5 invariant probe findings INV-001 to INV-009 and INV-016, INV-017
- Planned changes: 9
- Overall risk: Low (the merged output is a review card; changes add or regrade rows)

## Planned Changes

### Change 1: Fold V1 row 5 into V2 row 3 (one end-to-end proof task)
- Source: Variant 2 row 3; debate C-002 (V2, 95%), X-002 (V2)
- Target: base row 5
- Approach: replace. Row text: the source asks for ONE implementation task proving the script end to end (ready, one G06 Tier C entry, G01 Step 13, G06 Step 5, A5 Part 2 then Part 3) with commands and outputs under `.dev/issues/1479/proof/`; the plan spreads it over Tasks 8, 9, 10, 12 and Task 12 writes only to `./artifacts/`. Grade: Blocking (Missing).
- Risk: Low

### Change 2: Add V2 row 4 (Task 10 acceptance) with the debate's addition
- Source: Variant 2 row 4; debate C-003 (V2, 95%); Round 2 new evidence (both advocates)
- Target: new row after base row 4
- Approach: insert. Task 10's acceptance (plan line 147) omits both Part 3 PRECONDITION counts, Part 2's validated judge ruling, and `shim writes refused: 0` (`XC-cross-cutting.md:289-291`, `:364-366`); Tasks 8 and 9 already require output that "meets the step's expected result" (plan lines 125, 136). Grade: Blocking (Decision).
- Risk: Low

### Change 3: Add V2 row 2 (Task 3 rewrites a prose check) as a Note
- Source: Variant 2 row 2; debate C-004, X-001 (V2 qualified, Low)
- Approach: insert as Note: plan line 19 vs line 52; Task 3's grep (plan line 56) already proves absence.
- Risk: Low

### Change 4: Drop base row 3(c)
- Source: debate (V1 conceded) — but see Change 9
- Approach: replace row 3(c) with the INV-016 evidence (Change 9).
- Risk: Low

### Change 5: Downgrade base row 8 to Note and give the exact phrases
- Source: debate (both: Note); INV-017
- Approach: modify: Task 10's sentence must keep "with no session, the row stays MISSING" and "never SKIP and never PASS" (`test_release_testing_step_files.py:53`, `:55`).
- Risk: Low

### Change 6: Correct base row 7 (version point)
- Source: calibrator "partly"; both advocates
- Approach: modify: keep "no rule for a script defect found in Tasks 8-10" and "no `ready` before them"; drop "does not say where `--version` comes from" (plan line 166 names it), keep "how to obtain it is missing".
- Risk: Low

### Change 7: Add the A5 SKIP vs never-SKIP contradiction
- Source: debate A-001 (both REJECT); T1 calibration note
- Approach: insert row: Task 5 (plan line 86) and `design.md:93` post SKIP for every affected row "A5 too" on `LIVE not_ready`; Task 10 (plan line 143) and `XC-cross-cutting.md:236` keep A5 "never SKIP". Grade: Blocking (Decision).
- Risk: Low

### Change 8: Add the HIGH invariant finding INV-001
- Source: invariant-probe.md INV-001 (HIGH, UNADDRESSED, blocks convergence)
- Approach: insert row: A5 Part 2 (Task 10) and G06 Step 5 (Task 9) get no `--path-first ../bin`, so their sessions would run the real, logged-in `gh` and `git` with permission prompts off; Part 2's audit log would never exist. Grade: Blocking (Safety).
- Risk: Low

### Change 9: Add the MEDIUM invariant findings and INV-016
- Source: invariant-probe.md INV-002 to INV-009, INV-016
- Approach: insert rows, each graded by the reviewer rule:
  - INV-002 setups with no `cd` (G07, G10, G14): Medium
  - INV-003 `ls -A` checks see `.claude` (G07:158, G10:67, :101): Blocking (Decision) (three checks post a false FAIL)
  - INV-004 G01 Step 8, G09 Step 13, G15 Step 23 cannot start through `open`: Blocking (Missing) (issue criterion: every live entry gets a result)
  - INV-005 `SKILL.md:104` failure clause keeps the stand-in and waiver route: Blocking (Decision) (Task 5's acceptance misses it)
  - INV-006 16 rows become `live`, so Tier A/B wait for the build and are discarded on `LIVE not_ready`: Medium
  - INV-007 six more file-tests tests hard-code 5 rows: Blocking (Decision) (Task 1's own test run fails)
  - INV-008 the workspace's real `~/.claude` persists between runs (G15 Step 23): Medium
  - INV-009 `send`/`close`/`ready` safety rules are prose only: Medium
  - INV-016 two protocol tests scan every skill file for `integration`/`master`/`main` (`test_release_testing_protocol.py:135-140`): Medium (replaces row 3(c))
- Risk: Low

## Changes NOT Being Made

| Diff point | Non-base approach | Rationale |
|---|---|---|
| S-002 | V2: severity labels all MEDIUM | Unresolved; the merged card grades each row in its text and keeps labels as information (`reflect-reviewer.md:122`) |
| V2 row 1 as one row | V2 combined the person-step and pin findings | V1's two rows plus the `:1086` pin are more complete (C-001, V1 90%) |
| INV-010 to INV-013, INV-018 to INV-020 | LOW probe findings | Recorded in invariant-probe.md; not rows (Note level) |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| 1-9 | Low | The merged card holds more Blocking rows; the caller's routing reads the counts | Remove the inserted rows |

## Review Status

- Approval: auto-approved
- Timestamp: 2026-12-20T16:42:00Z
