# Round 1 advocate for V2 (reviewer 2, persona qa)

## Position summary
V2 finds the one defect that decides the plan (the Task 16 gate that cannot pass), gives the right verdict (FAIL), and is the only card to find the Task 12 dependency gap, which is true. V1 is stronger on detail and finds the L4b gap V2 misses; V2 is stronger on locators and on stating a verdict. Neither card is complete.

## Steelman of V1
V1 is the better-evidenced card. Its F1 names four exact-list tests (`tests/skills/test_issue_prepare.py:1025-1033, 1052-1062, 1079-1089, 1152-1159`), explains the mechanism (the fake World has no `priorityField`, so the new row is `not set ... field not found` and the last line becomes `prepare: partial`), and gives two repairs. Its F2 is a real catch: Task 1 says the eight mutations show every `layout_problems` message except two, yet L4b (`source.md:63`, `source.md:76`, "Acceptance Criteria is not after Priority") appears in no mutation row. Its 14-bullet "checked and true" list lets a reader see the ground covered. Calibrated, F1 0.90, F2 0.70, F3 0.85, card 0.77 beats V2's 0.72.

## Strengths claimed (V2)
1. F1 is the same blocking defect, with correct plan ranges. Plan lines 243 ("still passes before the new tests of Task 17"), 253 ("change or remove no existing test") and 258 ("no removed assertion line") are exactly what V2 cites (240-243, 253-258). Calibrator: "F1 holds", 0.85. V1's plan ranges for the same claim (55, 76, 97, 69) are wrong (X-004).
2. F2 (Task 12 dependency gap) is true. Plan line 188 reads `Depends on: Task 11, Task 7`, and line 196 requires "all 28 items passed". Tasks 8, 9, 10 (plan lines 132-160) depend only on Task 3 and Task 8, so nothing in Task 12's chain orders them first. Calibrator 0.80. V1 never raised it.
3. F2 and F3 are graded correctly as non-blocking. Under rule 5 neither changes a named decision or acceptance check. V2 says "Medium" for both, which matches rule 5.
4. V2 states a verdict ("FAIL: one blocking finding and two nonblocking findings") and says per finding what correcting it changes ("Correcting this changes the required test-update work and when the passing-test gate runs"). That is the deviation-classification focus of this debate.
5. F3 audits coverage, a different layer from V1. `coverage-matrix.json` rows for `source.md:118-119` are INF-031 to INF-035 (five fragments), so read-back, agreement output and mismatch-to-partial are not separate rows. Part of F3 is true.

## Weaknesses identified (V1)
1. F4 is false. Plan line 290 (Task 20) names `sc-closeout-protocol/refs/done-check.md`, so "not in the Task 20 lead list" is wrong. Calibrator 0.15.
2. Four plan line ranges are wrong (55, 76, 97, 69; real 24, 40, 61, 34), while V1 says "almost every name, line and quoted sentence ... exists exactly as quoted". The substance is right, so this is form, but it makes later citation checks harder.
3. F3 is a Note at most: the sentence "lines 74 to 76" is true (74 is `_FENCE`, 75-76 the regexes), only one line wide.
4. F2 leaves its own gap: how `layout_problems` behaves when `## Priority` is absent (mutation 7) or `## Acceptance Criteria` is absent (mutation 1) is unspecified, so V1 does not show L4b fails to fire there (calibrator: "behaviour under mutations 1 and 7 is unspecified").
5. V1 gives no PASS or FAIL word, and its prose says "Two defects ... do not hold up" while the block marks two blocking. Readable, but a gate cannot read a verdict from it.

## Concessions (V2)
- V2 misses C-002 (L4b). That is a real, High-impact miss, and its checked-list is one sentence, so a reader cannot tell what it covered.
- V2's F3 claim "Tasks 16-17 carry them" is false for case-insensitive Project option matching: `source.md:118` says "(case-insensitive)", plan line 240 says only "a value missing from its options gives `option not found`", and `issue_prepare.py:1175` does an exact `value not in field.options` test. This is a more serious gap than V2 saw, and V2 wrongly cleared it.
- V2 names neither the four tests nor the repair, and misses `test_a_run_with_every_item_stays_inside_the_call_budget` (lines 1180-1189), as V1 also does.
- Prose "Medium" against block `MAJOR`, `blocking:false` is inconsistent (S-004). "Decision" and "consumer-unknown" are not 4-category taxonomy words. The self-report "ChatGPT" does not match the stated model. F1's `refs` is empty and there are no quote fields.

## Shared assumptions
- A-002: ACCEPT. The orchestrator found the quotes in both cards match the live lines (except V1's plan ranges).
- A-003: REJECT. `test_a_run_with_every_item_stays_inside_the_call_budget` (1180-1189) uses `BOTH[2:]` (`--priority high`, line 1022) and asserts `prepare: complete`, so it also breaks before Task 17.
- A-004: QUALIFY. Repair is a local plan edit unless the owner bars editing existing tests (`source.md:46` is silent); V2's "Decision" is the review-grade name, not an owner decision.
- A-005: QUALIFY. `source.md:112` says the Project field was not read, but the plan degrades to `field not found`/`option not found`; option-name case is what matters, and it is the unaddressed point in A-003's neighbour C-004.
- A-006: ACCEPT. Under rule 5 V2's F2 and F3 are Medium and V1's F3 is a Note, which matches their `blocking:false`.

## Vote table
| Point | Superior or true position | Confidence | One-line evidence |
|---|---|---|---|
| S-001 | NEITHER | 60 | V1 line 58 and V2 line 25 self-reports both differ from the header model |
| S-002 | V1 | 55 | V1 adds a "Not verified" paragraph; 4 findings, one false (F4) |
| S-003 | V2 | 75 | V2 opens "FAIL: one blocking finding"; V1 has no verdict word |
| S-004 | V1 | 85 | V2 prose "Medium" vs block `MAJOR`; V1 prose and block agree |
| S-005 | V2 | 65 | V2's plan ranges are right; V1 quotes help but four ranges are wrong |
| S-006 | V1 | 80 | 14 verified-true bullets against one sentence |
| S-007 | V2 | 60 | V2 labels each finding; labels are not all taxonomy words |
| C-001 | BOTH | 90 | Plan 243, 253, 258 vs tests 1025-1062; V1 more specific |
| C-002 | V1 | 85 | L4b at `source.md:63`, 76 is in no mutation row |
| C-003 | V2 | 85 | Plan line 188 `Depends on: Task 11, Task 7`; Tasks 8-10 not in chain |
| C-004 | V2 | 55 | Matrix rows INF-031..035 only; but V2's case-insensitive claim is false |
| C-005 | V1 | 85 | `issue_criteria.py:74` is `_FENCE`; a Note |
| C-006 | V2 | 80 | Task 20 names `done-check.md`; V1's F4 is wrong |
| C-007 | BOTH | 80 | Both say nothing was run; the 9/19 prediction is at plan line 67 |
| X-001 | NEITHER | 85 | V1's claim false (plan line 290); V2 silent |
| X-002 | NEITHER | 70 | Read-back and partial rule carried; case-insensitive match not (plan 240, `issue_prepare.py:1175`) |
| X-003 | V1 | 85 | V2 block and prose disagree; V1's agree |
| X-004 | V2 | 85 | V1 cites 55, 76, 97, 69; real 24, 40, 61, 34 |
| X-005 | V1 | 85 | L4b is a third message no mutation shows |
| A-002 | ACCEPT | 85 | Quotes match live lines |
| A-003 | REJECT | 85 | Test 1180-1189 uses `--priority high` and asserts `prepare: complete` |
| A-004 | QUALIFY | 70 | Local plan edit; owner has not ruled on editing existing tests |
| A-005 | QUALIFY | 65 | Plan degrades safely; option-name case is the live risk |
| A-006 | ACCEPT | 80 | Rule 5 matches both cards' `blocking` flags |

## Severity calls
- C-001: blocking. Task 16's passing-test gate and Task 17's "no existing test change" cannot both hold; correcting it changes the acceptance check and the order of the gate.
- C-002: blocking. Correcting it changes Task 1's acceptance sentence or the 28-item count; a required message is unproven. (V1's win; V2 missed it.)
- C-003: Medium. The declared list is incomplete, but numeric order works and no named check changes.
- C-004: Medium as V2 framed it (coverage rows). The hidden case-insensitive gap in Task 16 is closer to blocking (required behaviour absent), but no card raised it.
- C-005: Note. A true statement with a one-line-wide range.
- C-006: Note at most, and false as raised, since Task 20 names `done-check.md`.
