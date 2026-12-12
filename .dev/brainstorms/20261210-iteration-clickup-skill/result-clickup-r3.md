# ClickUp skill design: third revision, result (12 December 2026)

Design file: `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (1,441 lines). It supersedes `result-clickup-r2.md` on the open finding B-4. Nothing is built, nothing was called live, nothing was committed.

## Verdict

**PASS.** Clay allowed one more fix and one more review past the usual limit. The fix for B-4 is applied, and a fresh independent reviewer (fourth review, `review/review-r1-4.md`) found B-4 fixed and no blocking finding. The name check against the requirements prints `Result: PASS` (32 error codes, 12 template rows in section 4 and 14 template files in all, 26 test rows, six delete conditions, four approval kinds). The design file has no em or en dashes.

## What changed (the fix for B-4)

B-4 was: the skill reads the scratch task with its own ClickUp login, which cannot see a subtask another person made private, so the one allowed delete could have taken one.

- **Condition 2 of the delete rule now also requires that the scratch list is one only the skill's login can open** (a private list shared with no other person or team). Clay states this in the words of the yes to the write half of the first live test. Without that statement the probe stops with the error code `E-CLK-DELETE-REFUSED` before it creates anything, and the cleanup step refuses the same way. The conditions stay six: the rule is a clause inside condition 2. The time the write half logs by hand is logged by the skill's login.
- **One concrete detail I did not specify in the brief and the editor added:** the quoted words must hold the exact sentence `only the writer can open list <scratch list id>`, and the probe records the result as one field, `yes.only_writer`, in its state file before the first write. Reason: free text could not be pinned by a test. The reviewer checked it and found it buildable, testable, and consistent with the other conditions.
- **Clay's approval sentence** (the one shown before the delete) has a new third line: "A subtask that another person made private cannot be seen by any read; that is why the scratch list must be one only you can open." The same fact is in the results file and the approval table.
- **Open-facts table (section 19)** has the new UNVERIFIED row: whether ClickUp's `DELETE /task/{id}` also deletes a subtask the deleting login cannot see. The older row about subtasks names condition 2 as the control.
- **Tests:** `test_no_delete_no_time.py` has the paired negative (a write half whose recorded yes does not state it stops before the create, nothing sent) and a cleanup case for a state file without the field; `test_live_smoke.py` says the write half's yes states it. Both fit inside existing rows, so the count stays 26.
- About 26 passages were touched (log `review/fix-log-r1-3.md`; the text before the fix is `review/design-spec-before-fix-r1-3.md`; the one new name, `only_writer`, is in `design-checks/added-by-design.json`). Line 7 of the design records the review history.

## Reviews of this revision

| Review | Verdict | Blocking | Fixed by |
|---|---|---|---|
| 1 (`review/review-r1-1.md`) | FAIL | 2 | fix cycle 1 |
| 2 (`review/review-r1-2.md`) | FAIL | 1 (B-3) | fix cycle 2 |
| 3 (`review/review-r1-3.md`) | FAIL | 1 (B-4) | fix cycle 3, allowed by Clay past the cap |
| 4 (`review/review-r1-4.md`) | PASS | 0 | none needed |

## Still UNVERIFIED (waits for the first live read or write, as the design says)

- That `Closed` is a real status of the iteration list (the word Clay used on Iteration 3; no receipt shows it).
- That ClickUp's task read lists closed and archived subtasks. Until a read-only live check records this, the delete step refuses.
- Whether ClickUp's `DELETE /task/{id}` also deletes a subtask the deleting login cannot see. The private scratch list keeps such a subtask from existing; the fact itself is not settled.
- Whether ClickUp's delete takes the task's subtasks and logged time along with it (ClickUp's help pages say the app does; the API is not shown), and how ClickUp answers a delete.
- That the recovery line survives a round trip through ClickUp's description field; whether a 429 on a create can have taken effect; whether a closed task still accepts time; the other items in section 19.
- ClickUp's own privacy behaviour was read only from its help pages, not tested.

## Recorded, not applied (follow-up candidates)

From review 4 (two Medium, three notes; none blocks):
- **Medium 1:** Clay's statement is made once, before the first write, and nothing re-checks it when the delete is about to be sent. A workspace admin can change a list's sharing at any time, so someone could open the list up after the yes. Cheapest fixes: make the sentence cover the period until the scratch task is deleted, or have the cleanup also read the list's members and refuse if anyone but the skill's login is named (that read is an extra UNVERIFIED API fact).
- **Medium 2:** the approval sentence says "only you" while the control says "only the writer"; they differ if the writer is not the approver. True in the usual case (Clay is both).
- **Notes:** the template table row for the results file does not list the new statement; the cleanup verb row does not name the `yes.only_writer` refusal; whether the sentence match is an exact substring, and which error wins when both the approver rule and this rule fail, is left to the build plan.
- Also not applied: the optional list-members read from the review 3 fix text.
- Earlier recorded follow-ups stay as listed in `result-clickup-r2.md` section 4. No issue has been filed for any of them.

## Question for Clay

Should I file one issue that lists these follow-up candidates, so they are not lost when the build starts?
- Yes: I open one issue on the fork (`IronbellyOrg/IronClaude`) listing them.
- No: they stay in the review files only; the build worker can still read them there.
