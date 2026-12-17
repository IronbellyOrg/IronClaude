# Fix log, cycle 3, for review-r1-3 (B-4)

Brief: `review/fix-brief-r1-3.md`. Review: `review/review-r1-3.md`. Backups (made before this fix, not remade): `review/design-spec-before-fix-r1-3.md`, `review/added-by-design-before-fix-r1-3.json`. Files edited: `design-spec.md`, `design-checks/added-by-design.json`. The check script was not changed.

## Applied as given / with changes

- **(a) Condition 2 of DV-R7: applied as given, with one concrete mechanism added (a change).** The brief says the owner states, in the words of the write half's yes, that only the writer can open the scratch list, recorded in `state.json` before the first write. So that the probe can read the statement from the recorded words, the design fixes the sentence the quoted words must hold, `only the writer can open list <scratch list id>`, and adds one field, `yes.only_writer` (true only when the quoted words hold it). Why: without a fixed sentence the probe would judge free text, which no test can pin. Without the statement the probe stops with `E-CLK-DELETE-REFUSED` before it creates anything; `probe --cleanup` also refuses when the recorded field is not true. The conditions stay six (the rule is a clause inside condition 2). The time the write half logs by hand is logged by the writer. One sentence added to DV-R7 says condition 2 is the control for a private subtask and condition 6 for every other subtask.
- **Where the statement is asked for and recorded:** the probe record paragraph (line 330), the `state.json` row (369), the `probe` verb row (1066), transport rules 1 and 2 (1087, 1088), section 18's C-0 write half row (1336) and its opening (1331), Q5 (1383) and risk 2 (1421). The owner's yes to the write half must hold the sentence; the `probe` write half reads it from the recorded quoted words (as the design already records that yes) and refuses without it.
- **(b) The owner's sentence: applied as given.** The `probe-delete` approval text has a new third line (772): "A subtask that another person made private cannot be seen by any read; that is why the scratch list must be one only you can open." D8's reason (73) names condition 2 beside condition 6 and says the time was logged by the writer. The "nothing else is deleted" statements (the owner's sentence, DV-R7's closing sentences, risk 2) carry the private-subtask case with condition 2 as its control. The `results.md` row (370) and the approval-kind table (701) say the same.
- **(c) Section 19: applied as given.** One new UNVERIFIED row (1405): "Whether `DELETE /task/{id}` also deletes a subtask the deleting token cannot see (one another person made private) | the one `DELETE` could take it, with its logged time | not settled; a scratch list only the writer can open keeps such a subtask from existing (condition 2 of DV-R7)". The existing "also deletes the task's subtasks" row (1403) also names condition 2. Grep found no stated count of section 19 rows or of UNVERIFIED rows, so no count changed.
- **(d) Tests: applied as given.** `test_no_delete_no_time.py` (1257) has the paired negative (a write half whose recorded yes does not state that only the writer can open the scratch list stops with `E-CLK-DELETE-REFUSED` before the create, with no `POST` and no `DELETE` sent) plus a case for `probe --cleanup` of a run whose `state.json` lacks `yes.only_writer` true (no `DELETE`), both inside the existing row; its passing case's fixture includes the statement. `test_live_smoke.py` (1270) says the write half's yes states it. Test rows stay 26.
- **Line 7:** the last sentence (B-4 OPEN, naming `result-clickup-r2.md`) is replaced by one saying the owner allowed one more fix cycle past the house cap, B-4 was applied (`review/fix-log-r1-3.md`; the text before it `review/design-spec-before-fix-r1-3.md`), and one more independent review of only the changed passages follows. The rest of line 7 is unchanged.
- **`design-checks/added-by-design.json`:** one new key `state_fields: ["only_writer"]` and one sentence in its note. The check script needs no change: its generic check requires every listed name to appear in the design.

## Propagation list (design-spec.md lines changed, numbers after the fix; the file is 2 lines longer than the backup)

7, 23, 73, 125, 330, 369, 370, 527, 701, 743, 772 (new line), 786, 826, 861, 1066, 1087, 1088, 1257, 1270, 1331, 1336, 1383, 1403, 1405 (new row), 1407, 1421. Taken from a diff against the backup.

## Not applied

- The optional read of the list's members (`GET /list/{list_id}/member`) is not added. It cannot prove a list private and adds one more API fact. It is a follow-up candidate, not part of this cycle.

## Checks run

- `cd D && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` printed `Result: PASS`; counts unchanged: 32 codes, 12 template rows in section 4, 26 test rows in section 16, six conditions, four approval kinds.
- `grep -c '—\|–' design-spec.md` printed 0.
