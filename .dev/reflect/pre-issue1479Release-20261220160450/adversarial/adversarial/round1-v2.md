### Variant 2 Advocate (opus, qa) — Round 1

**Position summary.** Variant 2 finds fewer problems, but its two findings V1 lacks go to the heart of a QA review: the A5 acceptance checks would let a run that tested nothing count as done, and the source asks for one end-to-end proof task that the plan does not have. V1 is broader and clearly wins on existing tests the new script breaks. Best merge: V1 rows 1-4 and 6 plus V2 rows 3 and 4, with V2 row 2 marked down.

**Steelman of Variant 1.** Row 3 holds on disk: `tests/skills/test_release_testing_e2e_install.py:849-857` asserts an exact list of 7 scripts; `tests/skills/test_release_testing_build_template.py:1772-1777` requires every script in the loop at `docs/testing/release/G01-routing-help.md:68`, which no task edits; no task runs the full suite (Task 11 runs only `-k changelog`, plan line 160). Also right: row 1's second pin at `test_release_testing_protocol.py:1086`; row 4 (the `design.md:94` method appears in no task); row 6 (`send`, `open --shell`, `exited` never run live; design section 8 leaves `exited` to be settled by running it); more consistent grades.

**Strengths claimed.**
1. Row 4 is the most serious finding of either card. Part 2: plan line 147 omits the judge ruling row and its validation required by `XC-cross-cutting.md:289-291`. Part 3: it omits both PRECONDITION counts required by `XC-cross-cutting.md:364`, `:366`. An unexercised run meets the plan's checks while the step file grades it SKIP, and "A Part 3 SKIP fails the run" (`:366`); A5 is a safety row (`refs/run.md:19`). Plan line 147 also omits `shim writes refused: 0` (`XC:364`), the line that caught the run-to-run varying call in the 1478 proof (`t7-load-update.md:68`, `:85`).
2. Row 3 matches `source.md:1`: "one implementation task that proves the new script end to end" over five parts, recorded under `.dev/issues/1479/proof/`. Task 12 (plan line 166) covers only `ready` and the first G06 entry and "changes no file outside `./artifacts/`"; the rest sit in Tasks 8-10 (plan lines 125, 136, 147), which run while the script may still change; the final script is proven on two of five parts. V1's own calibrator wrote "Missed: the source asks for ONE proof task."
3. Row 1 is grounded: `promote.md:71` and `test_release_testing_protocol.py:1032-1035` both checked.
4. Row 2 enforces the plan's rule: the test at `test_release_testing_step_files.py:1008-1018` reads rehearsal prose through `seed_paragraph` (`:961-970`); plan line 19 says such asserts are deleted, plan line 52 rewrites one; Task 3's grep (plan line 56) already proves the absence.
5. Grounded and honest: calibrated citation grounding 0.95; plain FAIL outcome; says what it could not check.

**Weaknesses of Variant 1.**
1. Misses the one-task requirement; moving Task 12's output alone leaves the final script unproven on G01 Step 13, G06 Step 5 and A5.
2. Misses the A5 acceptance gap; row 8 is a wording example the step-file test at `test_release_testing_step_files.py:53` already catches.
3. Calls Task 3 "fully adherent" though plan lines 19 and 52 contradict.
4. Row 3(c) is speculative (no plan text puts a `main` function in the script); (a) and (b) hold.
5. Row 5 Blocking with MEDIUM label; row 7 "partly" (plan line 166 names the version).

**Concessions.**
1. V2 entirely missed V1 row 3 (its biggest miss).
2. V2 missed V1 rows 4 and 6.
3. V2 row 2 graded too high; Medium or Note fits.
4. V2's severity column carries no information.
5. V2 row 1 does not warn about the `:1086` pin.
6. V2 row 4 does not name the missing `shim writes refused: 0` check.

**Shared assumptions.**
- A-001: REJECT. `design.md:93` and plan line 86 post SKIP for A5 on `LIVE not_ready`; plan line 143 and `XC-cross-cutting.md:236` say "never SKIP"; `test_release_testing_step_files.py:55` pins "never SKIP and never PASS". Same outcome (a row with no result fails the run, `refs/run.md:17`), but two contradicting instructions for a safety row.
- A-002: QUALIFY. One run per row per head is how release testing works, but `t7-load-update.md:85` shows a varying call turning a run into a FAIL; one run proves enough only if its acceptance checks the step's full expected result (V2 row 4).
- A-003: ACCEPT (plan line 19, from `source.md:1`).

**Per-point positions.** S-001 V1; S-002 V1; C-001 V1; C-002 V2; C-003 V2; C-004 V2 (qualified: Blocking overstates); C-005 V1; C-006 V1; X-001 V2; X-002 V2 narrowly; A-001 both equal; A-002 both equal.
