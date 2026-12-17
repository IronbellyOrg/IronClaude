# Invariant Probe Results

## Round 2.5, fault-finder analysis

Source: the fault-finder's own file `round25-fault-finder.md` (same folder), which holds the full evidence for each row. The fault-finder read files and ran only read-only commands; it argued for neither card.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | One added class (renumbered ids, added feature files) is enough to make plan line 206 passable | UNADDRESSED | MEDIUM | Task 10 (plan line 140) rewords the William mention in the E2 goal of `plan/work-map/epics.tsv` ("... stay with William"); `scripts/epic-files4.py:100` and `:212-213` write the goal into every story file (line 5); 84 published story files name William on line 5. Every Clay story file therefore differs on line 5, a change none of the named classes covers unless "changed owner text" is stretched. |
| INV-002 | state_variables | The published folder Task 12 compares against equals what Task 15 overwrites after the rebase | UNADDRESSED | MEDIUM | Plan line 165 compares at Task 12 time; line 203 fetches, rebases and runs a delete-copy with no second comparison. Holds today (HEAD and origin/integration at f718c22af; folder identical to the planning copy). |
| INV-003 | guard_conditions | The Task 13 reviewer can tell the five moved stories and the two Coder moves from lost stories with the paths it is given | UNADDRESSED | MEDIUM | Plan line 180 gives the reviewer no `plan/moved-later.tsv` and no override rows, and does not name the five; the old lane row `epics/E2-clayphi.md:59` shows #993, #994, #995 that will be gone. Risk: a false blocking finding and a spent round (plan lines 180, 183 allow two rounds). |
| INV-004 | count_divergence | With ids allowed to change, the plan still proves mechanically that no story was lost or changed owner except the intended ones | UNADDRESSED | MEDIUM | Only a reviewer checklist item (plan line 180) and prose counts (line 172) carry this. Key-level numbers from the files: 5 removed, 21 owner changes (13 to Clay, 6 to Ryan, 2 Coder to Ryan), 103 unchanged, 124 total; Clay 71, Ryan 53. |
| INV-005 | sufficiency_challenge | Card 2 F1's fix (a board read or the apply-log citation, plus rewording line 203) is complete | UNADDRESSED | LOW | `scripts/pull.sh:47` writes the board read into a root input file, so the read must go to `./artifacts/`; plan line 63 says the live-read log lists only `gh issue view` calls; Task 4 (line 68) has no stop rule for a board value that is not Iteration 5. |
| INV-006 | state_variables | Task 12's classification is still valid when Task 15 tests against it after a repair round | UNADDRESSED | LOW | Plan line 180 re-runs "the chain of Task 11 and the checks of Task 12" after a fix, not the comparison, classification, counts or lane rows (lines 165, 171, 172). |
| INV-007 | interaction_effects | Card 1 F2's fix (same-owner rule plus grep) works with check 15 | ADDRESSED | LOW | `scripts/check-workmap.py:241-245` never matches the "holds" form of `xlink/XLINK-21.md:629`; the grep should flag both equal-name "Different owners" and wrong "Same owner" sentences. |
| INV-008 | interaction_effects | The F1 class fix and the F5 delete guard do not interact badly | ADDRESSED | LOW | The rebuild deletes 16 files by name; keep the new class a named kind with no "other" class, so a deleted `progress/` file stays visible. |
| INV-009 | count_divergence | The counts the plan pins agree with the files | ADDRESSED | LOW | 24, 18, 6, 13, 26, 23 (18 and 5), 21 of 23, 14 Later, five swill-ib assignees and two author lines all match the files. |
| INV-010 | state_variables | A check or reviewer step relies on an id the renumbering changes | ADDRESSED | LOW | Plan lines 159, 165, 171, 180 and both check scripts key on issue numbers; story files are named by issue number (`scripts/epic-files4.py:99`). |
| INV-011 | collection_boundaries | No epic, feature or lane is left empty in a way that breaks a generator or check | ADDRESSED | LOW | Lane E2-L13 shrinks to #991 alone (a normal one-story lane); no feature with an Iteration 4 story loses all of them; both epics keep stories (Clay 71, Ryan 53). |

## Summary

- **Total findings**: 11
- **ADDRESSED**: 5
- **UNADDRESSED**: 6
  - HIGH: 0
  - MEDIUM: 4 (INV-001, INV-002, INV-003, INV-004)
  - LOW: 2 (INV-005, INV-006)

Invariant gate: no HIGH and UNADDRESSED item, so convergence is not blocked.

WARNING: 4 MEDIUM-severity UNADDRESSED invariant(s) detected
Items: INV-001, INV-002, INV-003, INV-004
These items do not block convergence but should be reviewed. The refactor plan carries INV-001 and INV-004 into the fix of merged finding M1, INV-005 into M2, INV-007 into M3 and INV-002 into M6, and lists INV-003 and INV-006 as probe additions.

Orchestrator spot-check: INV-001 was confirmed by reading `plan/work-map/epics.tsv` (the E2 goal contains "stay with William") and line 5 of the published `stories/1041.md`; 84 published story files carry William on line 5.
