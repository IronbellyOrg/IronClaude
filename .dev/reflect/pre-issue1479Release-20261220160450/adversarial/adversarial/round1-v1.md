### Variant 1 Advocate (opus, analyzer) — Round 1

**Position summary.** Variant 1 is the better review: seven of its eight rows hold on re-read. It alone finds that the new script breaks existing tests no task re-runs, and that the plan never writes how the scripted tiers run on the workspace. Variant 2 is right about Task 10's A5 acceptance and the source's demand for one proof task.

**Steelman of Variant 2.** Row 4: Task 10's acceptance (plan line 147) lists Part 3's outputs but not the two PRECONDITION counts, and omits Part 2's validated judge ruling; the step file needs both (`XC-cross-cutting.md:289-291`, `:364-366`), so an unexercised run could meet the plan's acceptance while the step file calls it SKIP. A5 can never be waived. Row 3 reads `source.md:1` ("Include one implementation task that proves...") more faithfully than Variant 1. Every Variant 2 citation checked is correct.

**Strengths claimed.**
1. Only V1 finds the regression from the new script (row 3): `test_release_testing_e2e_install.py:849-857` asserts the exact list of 7 scripts; `test_release_testing_build_template.py:1772-1777` requires every script in the G01 presence loop at `G01-routing-help.md:68` (last two entries `record.sh`, `build-template.sh`). Task 8 edits G01 line 206, not 68. No task catches it: Task 4 runs only its own test file; the only all-tests run (plan line 160) is `-k changelog`.
2. Row 1: fixing `refs/promote.md:71` to pass Task 5's grep (plan line 89) breaks `tests/skills/test_release_testing_protocol.py:1086` (`test_the_promote_md_build_section_states_no_number_or_bound_and_names_the_states`). Neither plan, source nor design mentions `promote.md`.
3. Row 2 is exact: `refs/run.md:33` holds "is a person's step and is said in words only"; the test at `:1032-1035` asserts it; Task 5 deletes only the asserts at `:1320-1321`, so its own test run (plan line 92) fails.
4. Row 4: `design.md:94` gives the method (clone, check out the head, `run-test.sh run`, read back with `check`); `design.md:101` calls it "`check` with a fixed block"; no task writes that block; plan line 86 says only "run on the test workspace".
5. Rows 6 and 7: Tasks 8-10 type one line per session, so `send`, `open --shell` and the `exited` wait end are never proven live (`design.md:119` lists `exited` as unverified). Tasks 8-10 never run `ready`, yet design step 3 allows live parts only after `LIVE ready`; they "fix the step" (plan lines 121, 132, 143) with no rule for a script defect while Task 12 requires the script "unchanged".
6. Better calibrated: self 0.82 vs calibrated 0.77 (V2: 0.94 vs 0.74); V1 lists what it did not read.

**Weaknesses of Variant 2.**
1. Misses the C-005 regression.
2. Row 1 incomplete: names `promote.md:71` and `:1032-1035` but not the `:1086` pin.
3. Row 2 overreaches: `design.md:77` ("the test that pins that paragraph follows") and `design.md:84` ("every `GnnC` pin is deleted or follows") allow an update; the replacement assert checks absence, not new text, and repeats Task 3's own grep (plan line 56). Calibrator scored it "partly".
4. Grades contradict: every row Blocking in text, MEDIUM in the column; "Review outcome: FAIL" with no HIGH row; row 4 typed Decision but is a Missing finding.
5. Adherence count "Fully adherent: 14" is unchecked.
6. Misses all three C-006 items.

**Concessions.**
1. V1 missed V2 row 4 (A5 acceptance gap); V1 row 8 is only a wording note.
2. V1 row 5 covers only the save location, missing the one-task requirement; Tasks 8-10 run before the script is final, so their proofs may test an earlier script.
3. V1 contradicts itself on counts: header "4 blocking" (line 11) vs summary "Blocking: rows 1-5" (line 31); row 5 Blocking text vs MEDIUM column.
4. Row 3(c) partly wrong: only the promote test scans every file in `scripts/` (`test_release_testing_promote.py:463-477`); the record tests scan only `record.sh` (`test_release_testing_record.py:783`, `:2263`); `:798` does not break; the `main` failure happens only if the new script contains that word.
5. Row 7 partly right: plan line 166 names the version ("the template version of that head"); only how to obtain it is missing.
6. Row 4's Blocking grade could fairly be Medium, because the method exists in `design.md:94`.
7. The `record.sh:672` note adds little (plan line 24 handles it).

**Shared assumptions.**
- A-001: REJECT. Plan line 86 (Task 5) and `design.md:93` post SKIP for every affected row "A5 too"; plan line 143 (Task 10) and `XC-cross-cutting.md:236` keep A5 "never SKIP"; `a5_problems` requires "never SKIP and never PASS". Both labels fail the run (lines 236, 366), but the posted label is contradictory. Both cards missed it.
- A-002: QUALIFY. One run is the proof the source asks for; the `gh issue view` variation (`t7-load-update.md:85`) is handled by Task 10's fix, but the plan has no rule for other run-to-run variation.
- A-003: ACCEPT (plan line 19).

**Per-point positions.** S-001 V1; S-002 V1; C-001 V1 (catches `:1086`); C-002 V2; C-003 V2; C-004 V1 (design allows update); C-005 V1; C-006 V1; X-001 V1; X-002 both equal; A-001 both equal (both missed); A-002 both equal.
