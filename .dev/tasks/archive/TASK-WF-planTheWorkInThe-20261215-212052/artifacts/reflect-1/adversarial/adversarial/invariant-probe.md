# Invariant Probe Results

## Round 2.5 : Fault-Finder Analysis

Source: `debate/round2-5-fault-finder.md` (the fault-finder's full text, with every evidence detail). All 24 entries carry the six required fields; ids are sequential INV-001 to INV-024; every Status is ADDRESSED or UNADDRESSED and every Severity is HIGH, MEDIUM or LOW. Evidence below is a short pointer; the full evidence is in the source file. Orchestrator spot checks: live `gh issue view` confirms #672 CLOSED with assignee swill-ib and #1118, #1143, #1210 CLOSED; `plan/SPLIT-ALL.tsv` has 208 rows (129 Y, 79 N) with 95079 and 95080 (GFxAI #79, #80) as Later Clay rows; `check-workmap.py:232` holds the "outside the four" failure.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | Only #825 and #1163 get swill-ib written back by Task 3's live refresh | UNADDRESSED | HIGH | #672 (Later, raw file already holds swill-ib) is CLOSED with swill-ib live; Task 3 refreshes every issue whose raw assignees include swill-ib (plan line 56); check 11 loops over all stories (`check-workmap.py:223-232`) |
| INV-002 | state_variables | `./artifacts/` paths resolve to the package's artifacts folder | UNADDRESSED | MEDIUM | Scripts run from the planning folder (plan line 19), Task 14 from the worktree root; only plan line 137 says "in this package" |
| INV-003 | state_variables | The 15 Dec snapshot has the same relative layout as the changed files | UNADDRESSED | MEDIUM | Snapshot is flat (no `plan/`, no `open-issues-raw.json`); `snapshots/before-refresh-6dec/` is the layout the plan assumes |
| INV-004 | state_variables | The run finishes on Tue 15 Dec 2026 Central | UNADDRESSED | LOW | A long run can cross midnight Central; only the log heading and `-15dec` names would mismatch (plan lines 124, 164, 177) |
| INV-005 | guard_conditions | Nothing in the check suite still needs #869 in Iteration 4 | UNADDRESSED | MEDIUM | `plan/work-map/start-waits.tsv` line 2 holds #869; check 5 (`check-workmap.py:130-132`) fails for a start-wait outside Iteration 4; no task edits the file |
| INV-006 | guard_conditions | Task 4's DEPENDENCIES.md guard is enough to leave no stale instructions | UNADDRESSED | LOW | `mapinputs.sh:39-71` heredoc (lines 48, 57, 58, 62) still sequences #869 with staying stories |
| INV-007 | guard_conditions | `/sc:pr-submit --monitor 3` makes only the push and the creation as GitHub writes | UNADDRESSED | MEDIUM | Monitor 3 pushes fixes and replies to and resolves review comments (project CLAUDE.md); plan line 20 bans comments; plan line 193 |
| INV-008 | guard_conditions | "One sentence" counts the same thing in Tasks 8, 11 and 12 | UNADDRESSED | LOW | The proposed sentence names William twice (plan line 124); the README template line 3 is one long line |
| INV-009 | count_divergence | Check 2 fails on 28 closed stories | UNADDRESSED | HIGH | Check 2 loops over all 208 stories (`check-workmap.py:74`); live replay: 28 closed Iteration 4, 4 closed Later (672, 1118, 1143, 1210), 2 not found (95079, 95080): 34 failures |
| INV-010 | count_divergence | `check-workmap.py` has 16 William lines, not 15 | UNADDRESSED | LOW | 15 lines with capital W; 16 with `grep -i` (line 205 adds `william-not.tsv`), the form Task 8 uses |
| INV-011 | count_divergence | The other consensus counts agree with the files | ADDRESSED | LOW | Five assignee hits; 23 rows (16 + 5 + 2); 38 William rows (24 + 14); after rebuild Clay 71, Ryan 53, total 124 if closed stories stay |
| INV-012 | collection_boundaries | Task 11's five classes cover every differing file | UNADDRESSED | MEDIUM | Generated pages carry a build stamp (`epic-files4.py:19`, templates line 3, `work-map.sh:140`), so stamp-only differences fit no class |
| INV-013 | collection_boundaries | Lane id E2-L13 names the same lane after the rebuild | UNADDRESSED | MEDIUM | Ids follow first appearance (`work-map.sh:90, 101`); E2 gains 13 stories and loses 2; renumbering likely, not proven |
| INV-014 | collection_boundaries | Task 5's rename rule gives one correct owner per William sentence | UNADDRESSED | LOW | `XLINK-21.md:524`, `XLINK-22.md:52, 60` have no single correct replacement |
| INV-015 | interaction_effects | The check-2 decision row and the live-refresh, Clay-count, Task 3 grep and check 11 rows can be repaired independently | UNADDRESSED | HIGH | Each closed-story option (exclude, keep and relax, mark done) changes those rows differently; `route-overrides-4.tsv` line 4 still routes closed #825 |
| INV-016 | interaction_effects | The Task 9 snapshot path row is stand-alone | UNADDRESSED | MEDIUM | The first-choice path contains "william", so Task 9's own grep (plan line 127) fails if the script keeps it; non-blocking because that path does not exist |
| INV-017 | interaction_effects | Adding "Depends on: Task 6" to Task 5 fixes the ordering row | ADDRESSED | LOW | No cycle (plan lines 75, 88, 135); Task 3's refresh cannot flip an owner by rule 1 |
| INV-018 | sufficiency_challenge | Narrowing Task 3's grep to assignee arrays makes Task 3 pass | UNADDRESSED | HIGH | Bullets 1 and 2 (plan lines 59-60) contradict for #672, #825, #1163 (closed, swill-ib live): writing live fails bullet 1, skipping leaves #672's stale swill-ib |
| INV-019 | sufficiency_challenge | Deciding closed-story handling lets check 2 and Task 11 reach ALL PASS | UNADDRESSED | HIGH | Check 2 also fails 4 Later closed and 2 not-found keys; check 5 (#869), check 11 (#672, #825, #1163) and check 12 (first run) also fail |
| INV-020 | sufficiency_challenge | Changing the assert to 2 makes `check-handoff-regressions.py` pass | ADDRESSED | LOW | Lines 7-50 enumerated; the script prints PASS on today's folder; only line 38 counts epics |
| INV-021 | sufficiency_challenge | Adding PROCESS.md, apply-log.md and apply-xlink outputs closes the snapshot gap | UNADDRESSED | MEDIUM | `plan/min50/SPLIT-S.tsv`, `late-additions.tsv`, `row-notes.tsv` (`mapinputs.sh:11-12`) and `plan/xlink-adjustments.tsv` are also rewritten and unlisted |
| INV-022 | sufficiency_challenge | Correcting "17" to 13 makes the E2 epic loop pass | UNADDRESSED | MEDIUM | The wording subtracts the five twice; 13 holds only while #825 stays (12 under exclusion) |
| INV-023 | sufficiency_challenge | An allow-list fixes the Task 6 and Task 8 greps | ADDRESSED | LOW | The allow-list must name split4.sh lines 25, 27, 31 and check 10's line in check-workmap.py |
| INV-024 | sufficiency_challenge | Correcting the reassign-rows count and members makes Task 2 pass | ADDRESSED | LOW | Task 2's four bullets enumerated; nothing else fails |

## Summary

- **Total findings**: 24
- **ADDRESSED**: 5 (INV-011, INV-017, INV-020, INV-023, INV-024)
- **UNADDRESSED**: 19
  - HIGH: 5 (INV-001, INV-009, INV-015, INV-018, INV-019)
  - MEDIUM: 9 (INV-002, INV-003, INV-005, INV-007, INV-012, INV-013, INV-016, INV-021, INV-022)
  - LOW: 5 (INV-004, INV-006, INV-008, INV-010, INV-014)

CONVERGENCE BLOCKED: 5 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001, INV-009, INV-015, INV-018, INV-019
These invariant violations must be resolved before convergence can be declared.
Action: Address the flagged items in a subsequent debate round or acknowledge as accepted risk.

WARNING: 9 MEDIUM-severity UNADDRESSED invariant(s) detected
Items: INV-002, INV-003, INV-005, INV-007, INV-012, INV-013, INV-016, INV-021, INV-022
These items do not block convergence but should be reviewed.

## Gate Resolution

Both advocates answered every HIGH item in a gate-response round (`debate/invariant-response-variant-1.md`, `debate/invariant-response-variant-2.md`): ACCEPT from both on INV-001, INV-009, INV-015, INV-018 and INV-019, each with an agreed amendment to a consensus finding (see `debate-transcript.md`, Round 2.5). The refactor plan carries each amendment into the merged card, so after the response:

| ID | Severity | Status after response | How addressed |
|----|----------|-----------------------|---------------|
| INV-001 | HIGH | ADDRESSED | Live-refresh finding names #672, #825, #1163 |
| INV-009 | HIGH | ADDRESSED | Check-2 finding states 34 failures of 208 stories |
| INV-015 | HIGH | ADDRESSED | Shared-precondition note linking the closed-story decision to five rows |
| INV-018 | HIGH | ADDRESSED | Both Task 3 rows state that Task 3's bullets 1 and 2 contradict and must be repaired together |
| INV-019 | HIGH | ADDRESSED | Check-2 finding states the decision is necessary but not sufficient for ALL PASS |

HIGH UNADDRESSED after the response: 0. The gate no longer blocks convergence. MEDIUM UNADDRESSED (warnings, non-blocking): INV-002, INV-003, INV-005, INV-007, INV-012, INV-013, INV-016, INV-021, INV-022. LOW items take no action.
