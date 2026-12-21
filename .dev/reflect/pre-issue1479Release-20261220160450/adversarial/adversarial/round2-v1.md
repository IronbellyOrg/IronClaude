### Variant 1 Advocate — Round 2 rebuttal

**Response to criticisms.**
1. One-task requirement: conceded. `source.md:1` asks for one task over five parts recorded under `.dev/issues/1479/proof/`; row 5 caught only the location; the final script is proven on two of five parts.
2. A5 acceptance gap: conceded. Plan line 147 omits both PRECONDITION counts and `shim writes refused: 0` (`XC-cross-cutting.md:364`) and Part 2's judge ruling (`:289-291`); `t7-load-update.md:68` prints `shim writes refused: 1`, explained at `:85`. Row 8 is a Note at most.
3. Task 3: conceded narrowly. Plan line 19 says such asserts "are deleted"; the assert at `test_release_testing_step_files.py:1018` pinned the `GnnC` ids; plan line 52 keeps it as an absence check, a rewrite. Low, not Blocking: it pins no new wording and `design.md:84` lists "the rehearsal pin" among pins that are "deleted or follows".
4. Row 3(c): conceded; drop or keep as a caution. Only the promote test scans every file in `scripts/` (`test_release_testing_promote.py:463-477`). Parts (a) and (b) carry the row.
5. Row 5 grade/label mismatch and row 7 version point: conceded; row 7's other two parts stand (no rule for a script defect found in Tasks 8-10; no `ready` before them).

**Updated assessment of Variant 2.** Rows 3 and 4 confirmed and its most valuable; row 2 real but Low; row 1 correct but missing the `:1086` pin. V2 still misses the broken existing tests, the `design.md:94` method, and the unproven `send`, `open --shell`, `exited`. Best merge: V1 rows 1, 2, 3(a)(b), 4, 6, 7 (minus the version point) plus V2 rows 3 and 4 (with `shim writes refused: 0` added) plus V2 row 2 as Low; V1 row 5 folds into V2 row 3; V1 row 8 a Note or dropped.

**New evidence.**
1. The A5 gap is specific to Task 10: Tasks 8 and 9 require the check output "meets the step's expected result" (plan lines 125, 136); Task 10 alone swaps that for a hand-picked list (plan line 147). The fix is that one clause.
2. Grading vocabulary (`refs/run.md:18`): Missing = "a required step cannot be shown to work"; Decision = a change to what the owner decides. The source already decided the proof is one task under `proof/`, so V2's "Blocking (Missing)" is the better type.

**Final per-point positions.** S-001 V1; S-002 V1; C-001 V1; C-002 V2; C-003 V2; C-004 V2 qualified (Low); C-005 V1; C-006 V1; X-001 V2 narrowly; X-002 V2 narrowly; A-001 both equal; A-002 both equal.
