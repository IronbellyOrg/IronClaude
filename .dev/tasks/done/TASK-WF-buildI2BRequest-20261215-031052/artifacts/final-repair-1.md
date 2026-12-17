# Repair after the first two FINAL attempts

- Attempt 1 of the archive FINAL ran out of turns and wrote no verdict. Attempt 2 returned `FINAL: issues` with two blocking findings:
  - F1.1: `design-spec.md` lacked the I-2 sentence of the "What an unbuilt wave reports" paragraph that the shipped design copy already carried (a difference older than this plan, from the finished I-2). Fixed by adding the sentence to `design-spec.md` with the shipped copy's wording; `t2-design-diff.txt` regenerated and now holds only the offset and the scrubbed values.
  - F2.1: row 6 of the selection table in `refs/select.md` said "is not on the board"; the code tests the board Iteration value, which is also empty for an issue on the board with no Iteration. Row 6 now says "shows no iteration on the board (it is off the board, or on it with the Iteration field empty)".
- The two fixes are end-state edits after the task lines; the ledger grammar has no line for them, so they are recorded here and in the result file.
- Test run after the two repairs: `artifacts/t18-repair-test.log` (protocol test, command test, `tests/skills/iteration_plan`).
