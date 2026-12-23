# Round 2 advocate for V2 (reviewer 2, persona qa)
Short names: plan = `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md`; source = `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md`; tests = `tests/skills/test_issue_prepare.py`; helper = `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`.

## Response to V1's rebuttal
Vote tables: after V1's concessions on S-007, C-001 and X-002 and my moves below, every row agrees; only confidence gaps of 10 or less remain (S-001, S-006, C-004, C-007).
- Strict subset: accept for the blocking set. V2's F1 names two of the five tests (tests:1025-1062) and V2 misses L4b. V2's F2 (Task 12) is true and V1 never raised it, so the whole card is not a subset.
- Budget test, timing half versus list half: accept, re-read today. `BOTH[2:]` at tests:1185 carries `--priority high`, line 1186 asserts `prepare: complete`, and `grep priorityField tests/skills/test_issue_prepare.py` finds nothing. So between Task 16 and Task 17 the new row is `not set ... field not found` and the last line is `prepare: partial`. After Task 17 it passes if the count stays at 30 or below. The four lists (tests:1025-1033, 1052-1062, 1079-1089, 1152-1159) stay wrong after Task 17.
- Insertion-only repair: accept with one change. Plan 258 holds if the default `World` keeps the issue on the Project (plan 253 names "issue not on the Project" as a special case, so it does). Plan 24 says "deleted or loosened", and inserting rows does neither, so plan 24 needs no rewording. Only plan 253 ("change or remove no existing test") and the gate at plan 243 need rewording. No owner ruling: source:46 asks for "new cases" and bars nothing, so the stricter rule is the plan's own.
- C-002 blocking: accept. Plan 61 gives each mutation item one named message. Mutation 2 (route heading above Priority) leaves Acceptance Criteria after Priority, so it cannot show L4b. Mutations 1 and 7 might trip it incidentally (plan 34 leaves this open), but no item asserts it, so plan 40 is false whichever way that goes.
- I concede V2's F3 "Tasks 16-17 carry them" is false for the case-insensitive match (see M-4) and that V2's "Drift" label on F2 is unsupported (the source sets no dependencies).

## Verdict on the proposed merged findings
- M-1 ACCEPT, blocking (Decision: acceptance check). Change the wording: name five tests (the four lists plus the budget test tests:1180-1189), say the repair inserts the two new rows and removes none, say the gate at plan 243 must move after Task 17 or name the five tests as expected to change, and reword plan 253 only. Raised by V1 F1 and V2 F1. plan:243, 253, 258; tests:1025-1062, 1079-1089, 1152-1159, 1180-1189.
- M-2 ACCEPT, blocking (Decision: acceptance check). Plan 40 says every message but two is shown by a mutation item; L4b `Acceptance Criteria is not after Priority` is shown by none, and the 28-item count (plan 53, 66, 67, 196) depends on which repair is chosen. V1 F2. plan:40, 61; source:63, 76, 78.
- M-3 ACCEPT, Medium, extended: Task 13 has the same gap. Plan 201 says `Depends on: Task 12` and plan 208 requires the whole file to pass "against the edited templates of Tasks 8 to 11", yet Task 12's chain (Task 11, Task 7, so Tasks 5, 6 and 3) holds none of Tasks 8-10. Numeric order hides it, so no named check changes. V2 F2 plus my check. plan:132-160, 188, 196, 201, 208.
- M-4 MODIFY, Medium (not blocking), split in two. (a) Task 16 drops "(case-insensitive)" from the option match: source:118 requires it; plan 240 says only "a value missing from its options gives `option not found`"; the sibling caller matches exactly (helper:1175 `value not in field.options`) while `sync_fields` casefolds (helper:790). Medium because the field is still set to the matching option, the failure is safe (`option not found`, `prepare: partial`, nothing written), nothing named in the plan's checks rests on the case rule, and the live option names were never read (source:112). It turns blocking only if those names differ in case from Urgent/High/Medium/Low, which no one has verified. Repair: one clause in plan 240 and one case in Task 17. (b) The matrix rows for source:118-119 (INF-031..035) lack read-back, agreement format and mismatch-to-partial, but plan 240 carries all three (`read_live`, the printed format, `not set` makes `prepare: partial`), so that part is a Note. V2 F3 (matrix half) and the V1-found case gap. plan:240; source:112, 118-119; `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/artifacts/reflect-pre/artifacts/coverage-matrix.json:540-595`.
- M-5 ACCEPT, Note. `plan:34` "lines 74 to 76" is true and one line wide (V1 F3). V1 F4 stays rejected (plan 290 names `done-check.md`).

## New evidence
- M-6 (added), Medium: plan 246 requires a worst-case call count in `./artifacts/t16-calls.txt` at Task 16, but the only fake that can count the Project Priority write and its read-back is the `World` extended in Task 17 (plan 253; no `priorityField` exists in tests today). A count taken at Task 16 omits those calls and can read 30 or below when the real figure is higher; the budget test at tests:1180-1189 is the later and real bound. Not run: inferred from plan 240, 246, 253 and the grep above. Repair joins M-1: take the count after Task 17. plan:246, 253; tests:1180-1189.

## Deviation classification
- M-1: Drift. Plan 253 adds "change or remove no existing test", which source:46 ("new cases") and source:106 (scoped to the extra files) do not say, and it contradicts the gate at plan 243 and the output change source:44 requires.
- M-2: Drift (mild). Plan 40 claims coverage that the spec's own eight mutations (source:78) do not give for L4b.
- M-3: none. The source sets no task dependencies; it is a gap inside the plan.
- M-4(a): Drift. The plan drops an explicit spec clause (source:118) with no authority. M-4(b): none (form).
- M-5: none. M-6: none (plan-internal ordering).

## Revised vote table
| Point | Superior or true position | Confidence | One-line evidence |
|---|---|---|---|
| S-001 | NEITHER | 55 | Both self-reports differ from the header models |
| S-002 | V1 | 60 | V1 3 of 4 hold; V2 F3 half false |
| S-003 | V2 | 75 | V2 opens FAIL; V1 has no verdict word |
| S-004 | V1 | 80 | V2 prose Medium against block MAJOR |
| S-005 | V2 | 65 | V2 plan ranges right; V1 four wrong |
| S-006 | V1 | 70 | 14 verified bullets against one sentence |
| S-007 | V2 | 55 | V2 labels findings, but F2 "Drift" is unsupported; V1 none |
| C-001 | BOTH | 85 | V1 names tests and repair; V2 names the gate timing (plan 243, 253) |
| C-002 | V1 | 85 | Plan 61 gives no item for L4b; plan 40 claims it |
| C-003 | V2 | 85 | Plan 188 and 201 omit Tasks 8-10; plan 196, 208 need them |
| C-004 | V2 | 60 | Matrix gap true but Note; "carried" false for case match |
| C-005 | V1 | 85 | Note; `issue_criteria.py:74` is `_FENCE` |
| C-006 | V2 | 85 | Plan 290 names `done-check.md`; V1 F4 false |
| C-007 | BOTH | 70 | Both say nothing ran; predictions at plan 67 |
| X-001 | NEITHER | 85 | V1 false (plan 290); V2 silent |
| X-002 | NEITHER | 75 | V2 false for case match; V1 silent; Medium (helper:1175) |
| X-003 | V1 | 80 | V2 prose and block disagree |
| X-004 | V2 | 85 | V1 ranges 55, 76, 97, 69 against real 24, 40, 61, 34 |
| X-005 | V1 | 85 | No mutation shows L4b (plan 61) |
| A-002 | ACCEPT | 80 | Quotes match live lines; re-read plan 186-258, source 40-121 |
| A-003 | REJECT | 85 | Budget test also breaks; timing half (tests:1185-1186) |
| A-004 | QUALIFY | 75 | Insertion-only; reword plan 253 and 243, not 24; no owner ruling |
| A-005 | QUALIFY | 70 | Plan degrades to `option not found`; only case match depends on it |
| A-006 | ACCEPT | 90 | The caller's rule, applied above |
