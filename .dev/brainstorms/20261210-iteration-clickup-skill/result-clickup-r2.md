# ClickUp skill design: second revision, result (11 December 2026)

Design file: `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (1,439 lines). The first result, `result.md` in the same folder, is unchanged and is out of date on the points below.

| Status | Result |
|---|---|
| DONE | Clay's answers to questions 1 to 5 are in the design, the one allowed deletion is written exactly, the two item template files are in, and reuse review items 2 to 7 are applied. |
| DONE | Name check against the requirements prints `Result: PASS` (32 error codes, 14 template files, no dashes). |
| DONE | Three independent reviews ran (house cap). |
| OPEN | The third review FAILED with one blocking finding (B-4, below). The cap is reached, so I applied nothing further and ran no fourth review. |
| NEXT | Clay decides whether to allow one more small fix and one more review (question at the end). |

## 1. What changed in the design

**Clay's six answers.**
- Question 1, yes: the skill pins the planning skill's files it reads to version 1 of their format (`iteration-plan-read/1`), so a later change there cannot silently break it.
- Question 2, yes: every ClickUp entry carries a "Sync reference" line, which lets the skill find its own entries again after an interrupted run.
- Question 3, yes: the skill writes a receipt file after each push.
- Question 4, yes: the closing status word is `Closed`. This is the word Clay used on Iteration 3, but no receipt shows it, so it stays UNVERIFIED until the skill's first live read checks it against the list's real statuses.
- Question 5, yes, with Clay's change: the one scratch task of the first live test (the probe) is deleted after Clay confirms the probe results. This is the only deletion the skill may ever do. It happens only to that scratch task, only in the scratch list, only after Clay's own words (by chat, or a relay of the coordinator quoting them), and only through its own approval line (`probe-delete`). Everywhere else the design still says the skill never deletes anything. The test that scans the code for deletions was rewritten to allow exactly this one.
- Question 6, not answered: left as a note. Nothing in the design is built on it.

**Six conditions on the deletion.** The skill sends the one delete only if all of these hold: (1) the task id comes from the probe's own record as created by this probe run; (2) the list is the scratch list, read live; (3) Clay's `probe-delete` approval is recorded and quotes Clay's own words; (4) the only code path is the probe's cleanup step; (5) the approval is tied to this task, this list and the results file; (6) a live read just before shows no subtask (open, closed or archived), only the scratch list, the exact name the probe sent, and the probe's recovery line still in its description. Any failure stops with a new error code (`E-CLK-DELETE-REFUSED`), sends nothing, and leaves the task for Clay to delete by hand. Condition 6 also refuses until the first read-only live check records that ClickUp's task read really lists closed and archived subtasks.

**Item template files (the gap Clay named).** `templates/build/item-parent.md` and `templates/build/item-subtask.md` now fix every ClickUp entry: the name pattern; the description in order (the worker's 2 to 3 sentences, the fixed line "All instructions, results and discussion are on the GitHub issues linked below.", the GitHub issues list with cleaned titles and links, the acceptance criteria lines, the Sync reference line, the time line); and the fields (tags, priority, status, Department, due date, assignee, parent link). I checked both against the real Iteration 4 items that were pushed (the build and push scripts and the preview file): names, order, the "GitHub issues (16):" heading, the issue line form and the acceptance bullets all match. The one addition is the Sync reference line. The `render` step fills the templates; the preview shows each entry exactly as rendered; both files are in the template table; a new test (`test_item_templates.py`) checks that a rendered entry equals its template with only the fill markers replaced. The fill markers use the form `{{NAME}}`; the reviewer judged that correct for this skill.

**Reuse review items 2 to 7** are applied (item 1, a shared approval recorder, is not adopted, as decided): configurable names for the text worker and the planning scripts; the first live test split into a read half (writes nothing) and a write half that needs Clay's separate yes at the time; the ClickUp read facts taken from the existing report skill's client and marked verified; the page and rate-limit reading rules; closed-state read from the status type and closing date; three ClickUp clients named with the parity test widened; no review loop in version 1; the lock reasoning. The test that compared worker preflights was removed, and its two departures were withdrawn.

## 2. Reviews

| Review | Verdict | Blocking findings | What happened |
|---|---|---|---|
| 1 (`review/review-r1-1.md`) | FAIL | 2 | The no-delete scan could not pass on the design's own files; nothing checked what hangs under the scratch task. Fixed in fix cycle 1. |
| 2 (`review/review-r1-2.md`) | FAIL | 1 (B-3) | The live read might not show a closed or archived subtask. Fixed in fix cycle 2. |
| 3 (`review/review-r1-3.md`) | FAIL | 1 (B-4) | B-3 confirmed fixed. One new finding, below. At the cap. |

## 3. Open: B-4 (blocking, not fixed)

**What it is.** Condition 6 reads the task with the skill's own ClickUp login. ClickUp lets a person make a task they created private, and then nobody else, including that login, can see it. If another person who can open the scratch list adds a subtask under the scratch task, makes it private and logs time on it, condition 6 sees no subtask, all six conditions pass, and the one delete may take that person's subtask and its time. Whether ClickUp's delete also takes a subtask the deleting login cannot see could not be settled without a live call, so the review kept it open as a safety point.

**The reviewer's minimal fix** (small; four text changes and one test):
- Condition 2 gains: the scratch list must be one only the skill's login can open (a private list shared with no other person or team), as Clay states in the words of the write half's yes, recorded in the probe run's state file before the first write. Without that statement the probe stops with the same error code before it creates anything. The time the write half logs by hand is logged by the skill's login.
- Clay's approval sentence gains: "A subtask that another person made private cannot be seen by any read; that is why the scratch list must be one only you can open."
- Section 19 (open facts) gets one UNVERIFIED row for whether the delete takes a subtask the deleting login cannot see; the reason for the delete (D8) names the new condition.
- `test_no_delete_no_time.py` gets one paired negative: a write half whose recorded yes lacks that statement stops before the create, with no create and no delete sent.
- Optional extra, not a replacement: the probe may also read the list's members and refuse if anyone but the login is named; that read cannot prove a list private, so the statement stays the base.

I recorded the open state in line 7 of the design file. Nothing else in the design was changed after review 3.

## 4. Recorded, not applied (follow-up candidates)

These are real but not blocking, so no fix cycle was spent on them: from review 1 eight medium findings and six notes (`review/review-1.md`); from review r1-1 notes N-1, N-3 to N-7 and N-9 (`review/review-r1-1.md`); from review 3 two edges (a comment or time that another person leaves on the scratch task goes with it when it is deleted) and three wording points (`review/review-r1-3.md`). No issue has been filed for them.

## 5. What I did not verify

- Nothing was called live: no ClickUp request, no GitHub write. Every "read" fact that depends on ClickUp's real behaviour (the closed status word, closed and archived subtasks in the task read, whether the delete takes a hidden subtask) is marked UNVERIFIED in the design and waits for the first live read.
- The deletion step is design only. Nothing is built.

## 6. Question for Clay

Allow one more fix and one more review (past the usual limit of two fixes) so the scratch list for the first live test must be a list only the skill's login can open?
- Yes: I apply the fix above to the design, run the name check, and run one fresh independent review of only those changed passages. If it passes, the design is complete.
- No: the design stays as it is, with the deletion step marked blocked until this is fixed; the skill's other parts are unaffected, and Clay can delete the scratch task by hand.

Recommendation: yes. The fix is small and it closes the only way the one allowed delete could take something other than the scratch task.
