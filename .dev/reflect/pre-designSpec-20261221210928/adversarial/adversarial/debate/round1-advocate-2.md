# Round 1 advocate for Variant 2 (reviewer 2, qa lens, opus class)

Root: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2. Cites are repo-relative and were opened by me this round. P = the plan file in .dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/ (P:n = TASK-WF-designSpec-20261221-210348.md line n), S = source.md in the same folder.

## 1. Steelman of Variant 1
- A1 is correct and Variant 2 missed it. `_seed` builds the baseline from `rows` (changes.py:195-203) and returns `seeded=True` (:216), so a complete scan with zero workers gives a seeded, EMPTY baseline. P:99 says the marker is set "for every source present in the stored baseline", so an empty old baseline sets no marker, the worker source reads as "late", and a new worker joins silently. That breaks P:99's own test `test_new_row_in_first_tick_after_upgrade_is_announced`.
- A1's fix is the cleaner design: mark the sources the old file format already supported, rather than infer them from rows.
- A3 is a real internal contradiction that Variant 2 graded "fixed". P:159 says each `not_seeded` tick increases `count` and writes fault.json. P:161 says that same tick "leaves both files as they are". S:223 and S:303 forbid only deleting or resetting to turn health green. P:161 over-states the source. Even for a failed tick with watch.json present, `_health_only` changes `consecutive_unreadable` (changes.py:150-170), so "as they are" is false for the existing code too.
- A2 names the same mechanism as Q2, with exact lines (pending.py:163-175, 345-362, 389-404). Its card had 31 of 31 citations pass.
- Weak points of V1: it graded F1 and F5 "fixed" and missed Q1 and Q3 (both verified below); it has no Medium or Note findings; A3 is labelled MEDIUM but graded Blocking (S-002); A2's "rows discarded silently" is overstated (see X-003); model_class is null.

## 2. Honest weaknesses of Variant 2
- Q2 "cannot pass" is true only for the accepted-resend path (`_accept` sets baseline to the old `slot["snapshot"]`, pending.py:175, called at :355). On a refused retry with an unchanged event id, the stored baseline still holds this tick's record (:346 builds it from `d.state()`, :389 skips the rebuild, :405 saves), and it is lost only at a later accept. A test that asserts "kept" straight after a refused retry passes. The calibrator was right to call Q2 partly overstated.
- Q4 is graded Medium but is the cause of A1. Verified: `Row` has no source field (observation.py:78-93) and `Observation` has only observed_at, run, window, rows, complete (:116-127). P:99 cannot be computed as written. Together with A1 it makes the F13 rule wrong, not just vague. I concede the grade.
- F10 "fixed" is wrong (misses A3).
- Verified now: Q4 holds (above). Q5 holds: the stand-in hard-codes `"rule": "running"` and `"notes": []` and lists a source only as unscanned worker-list when `incomplete` (tests/engine/fake_modules.py:305-320), and P:81 needs 14 settled rows with contract notes and contract-source gaps, with no edit to that file named in Task 3. Q10 holds: the only matrix rows citing source line 285 or later are 292, 302, 303 (coverage-matrix.json:536, 547, 558).

## 3. Contradictions and differences (merged verdict and grade)
| ID | More correct | Grade | Reason |
|----|--------------|-------|--------|
| C-001 | V1 grade, V2 mechanism: merge A1 + Q4 into one finding | Blocking (Decision) | P:99 is uncomputable (observation.py:78-127, no source on rows) and wrong for an empty baseline (changes.py:195-216); the fix needs one decision: which sources the old format covers |
| C-002 | Both; carries merged, consequence narrowed | Blocking (Decision) | P:122 says the two-map write keeps the record; the accepted-resend path overwrites it (pending.py:175, 355). Decide: edit `_accept` in pending.py, or accept the re-hold S:299 describes and change the test at P:126 |
| C-003 | V1 | Medium | P:159 against P:161 (S:223, S:303); a failing acceptance test ("three ticks send one notice", P:164) exposes it and the fix is one sentence, no design choice. V1's own label was MEDIUM |
| C-004 | V2 | Blocking (Missing) | P:124 lists 3 files; tests/coord_watch/test_pending.py:40 (`row()` defaults to "working"), test_send.py:153-173 (new "working" d2 asserts a slot), test_module.py:42 (ASKING d2 "waiting", not a CLASSES name) and tests/engine/test_cli.py:565 (same ASKING) all expect a wake the hold silences. No choice involved, files are missing |
| C-005 | V2 | Blocking (Decision) | KIND_ORDER (changes.py:48-57) has no `pr_new`/`inbox_new`; `_sorted` calls `KIND_ORDER.index` (:130), so P:115/P:126 raise ValueError in Task 5. Two fixes (move the kinds up, or move the test down) |
| C-006 | V2 | Medium | fake_modules.py:305-320 cannot produce P:81's rows; file unnamed in Task 3 |
| C-007 | V2 | Medium | Q6 as calibrated: VERBS lacks gh and probes.py is unscanned (tests/engine/test_callsite_static.py:27-31); no acceptance line proves the audit works |
| C-008 | V2 | Medium | P:25 lists Tasks 5-9, 12 only; Tasks 3, 4, 11 have no Start state bullet (calibrator-supported; not reopened by me) |
| C-009 | V2 | Medium | WORKER-CONTRACT.md:165, :167 vs P:264 (calibrator-supported) |
| C-010 | V2 | Medium | sweep-engine.md:164-165 repeat the date; cheap fix (calibrator-supported) |
| C-011 | V2 | Note | Verified (section 2); plan text unaffected, the coverage figure is not a check of Revision 1 |
| C-012 | V2 | Note | Calibrator confirmed workspace.py:105; other two slips unopened by me |
| C-013 | Merged | Medium | F1 partly (V2), F5 partly (V2: Q3 crash), F6 partly (both), F10 partly (V1), F13 partly (both). Neither card's full list is right |
| X-001 | V2 | Blocking (Missing) | see C-004 |
| X-002 | V1 | Medium | see C-003 |
| X-003 | Neither exactly | Medium | A2's "rows discarded silently" is wrong: a dropped record leaves the row with no baseline entry, so the next tick sees `prev is None` (changes.py:286) and holds or announces it again; the 600 s timer slips (the plan already says this, P:122). V2's "a test could pass" holds only for the refused-retry subcase |

## 4. Shared assumptions
- A-001 QUALIFY: reading is fine for a static plan review, but each claimed consequence must be traced to the line where it happens; both cards overstated the Q2/A2 consequence by stopping at the overwrite.
- A-002 QUALIFY: a plan line that cannot pass is a defect, but grade by repair type: Q3 (certain ValueError) and A1/Q4 need a decision; A3 and the C-004 files are mechanical and the executor's own test run exposes them.
- A-003 QUALIFY: true of the plan text (Task 5 names no pending.py edit), but the plan does not forbid one. That makes Q2/A2 an omission to name (pending.py `_accept`), which supports keeping C-002 as a decision between editing pending.py and accepting the re-hold.
