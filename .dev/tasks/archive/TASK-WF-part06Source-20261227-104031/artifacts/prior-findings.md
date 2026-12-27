review: 2 of 4

# Re-review of the regenerated part 06 plan (TASK-WF-part06Source-20261227-103600): fail

Saved by the coordinator of the run from the reviewer's answer. Earlier blockers 1, 2, 3, 6, 7, 8, 9, 10: resolved. "Plan" is the plan file of the package.

## R4. Blocking (Safety), Task 4: a link's target bytes can reach the judge's prompt
Links are refused only when a quoted anchor is looked up. Nothing says how a link is shown in the change that goes into the prompt. Fix: the change shows a link only as its target text and never opens it; add a test that a link to an outside file puts none of that file's bytes in the prompt.

## R5. Blocking (Decision), Task 4: an old review record outside EXCLUDE reaches the judge
`sides.EXCLUDE` with `run.PAST` does not cover a `.diff` file directly under `.dev/tasks/*/*/artifacts/` (case TASK-WF-fixC4C5Brief-20261223-070222/T1 has `artifacts/t1-delta.diff`). Fix: for the judge only, also leave out `.dev/tasks/*/*/artifacts/*.diff`, test it with that name, and before the trial list every `.dev/` path left in the 28 changes and check the list.

## N1. Blocking (Decision), Task 3 and Tasks 7 to 10: a finished pack can still depend on the historical solution
The names rule removes a test, not imports at the top of a file, helpers, hand-written checks or names in quoted text (example: tests/review/test_review_handoff_facts.py imports EXTRACTORS at load). Fix: run the names rule over the full text of every file of the finished pack, quoted names included; a case with anything left is invalid; add it as a criterion of Tasks 7 to 10.

## N2. Blocking (Decision), Constraints: the plan passes the limit of its own source
source.md says this part aims at 200 lines and never passes 280. The plan estimates 325 and stops only at 2,450 total. Fix: set the stop at 2,369 unless a recorded ruling of the coordinator raises it, ask for that ruling with the plan's approval, and record it in ./artifacts/line-ruling.md.

## Medium (not blocking)
- M1 Tasks 4 and 5: tests/test_sides.py lines 48-50, 58, 1142-1157 and 1252 will break and are not named.
- M2 Task 4: the stand-in Models cannot serve the judge as it is.
- M3 Tasks 1 to 3: child Python processes of old tests need PYTHONPATH.
- M4 Task 1: HOME must be set in the image.
- M5 Task 6: finished grades are not kept when the judge raises partway.
- M6 Tasks 8 to 10 cite three criteria of Task 7, which has two.
