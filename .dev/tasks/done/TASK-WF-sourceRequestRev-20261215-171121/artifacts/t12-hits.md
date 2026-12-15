# Task 12 hits

Page: `docs/designs/sc-iteration-plan.md` (patched in place from the I-2b and I-2c hunks for this file, which applied cleanly; then the DV15 paragraph and row were replaced, the I-2c mentions removed and the layout comment corrected).

## Size grep

`grep -n -i -E "127|at most 100|at most 60|60 lines|router of|size ceiling|size cap|size limit" docs/designs/sc-iteration-plan.md` finds 2 lines:

| Line | Hit | Reason it stays |
|---|---|---|
| 76 | DV14: "The requirements file's line limits for the command and for `SKILL.md` (`merged-requirements.md:35-36` ...) are void" | states that no limit applies; names the withdrawn limit only to void it |
| 96 | the DV14 row of the table of changes to the requirements | the same, in the table that lists what DV14 changes |

No hit states a size limit for a file of this skill. Also read for the words `ceiling`, `budget`, `line limit`, `line count`:

| Line | Hit | Reason |
|---|---|---|
| 43 | D13: "No line limit applies to any of these files" | says there is no limit |
| 486 | "a turn budget (`maxTurns` ...)" of the worker agent | a real rule of the agent file, not a size limit; allowed |
| 864 | "no line count" in the test list | says no test counts lines |
| 995, 1108 | "counts" of a ruling and "story-file line counts" in a Pipeline rule | different quantities |
| 1070 | Q12: "The ceiling this question once carried was the length of one existing skill, misread from a release brief as a limit" | records the withdrawn 127 as a mistake; allowed |

Line 225 (`light_profile`: "`max_share_percent` (a ceiling)") is the config field row of the light profile: a real rule about the share of stories a light person may hold, not a size limit for a file; allowed and left as it is (the grep above with the whole word `ceiling` on a short line is easy to miss, so it is listed here by hand). The earlier DV15 text that named the light ceiling was replaced.

## Old code total and deleted refs

`./artifacts/t12-counts.log` holds the grep. 7 lines match, none states the old total of codes for the skill or names a deleted ref:

| Line | Fragment | Reason |
|---|---|---|
| 9 | "135 of 137 points unanimous" | a different quantity (debate points) |
| 486 | "so the count is 37, and 38 with `E-ITER-USAGE` (section 12)" | an intermediate count in a sentence that ends at 38 |
| 702 | "lines 371 to 375 and 395 to 396" | line numbers of another file |
| 894 | "`_POST_REFRESH_ADDITIONS`, line 37" | a line number of a test file |
| 898 | "still name two added codes (37 in all)" | says what the unshipped design-time check script and its data file name; the same line says 38 in all for section 12 and now says the files were not changed by this work |
| 1100 | "`predicates.py` lines 282 to 298, 371 to 398" | line numbers of another file |
| 1106 | "37 were `Full Submit`" | a count of Project items in a research note |

`refs/errors.md` and `refs/files.md` are named nowhere on the page.

## D13 citations

D13 is cited at line 421 ("No shell scripts ... cannot recur (D13)": the row still says one Python driver), line 834 (rule R9: the placement rule of D13), line 1072 (Q12 recommendation: one skill, the driver and the folder layout) and in the D13 row itself (line 43). Each row says what it cites.

## DV15

`./artifacts/t12-dv15.log` shows the two DV15 lines (the paragraph at line 77 and the table row at line 97). The paragraph names no path under `.dev/brainstorms/20261209-iteration-planning-skill/`, no `drift-sweep-i2c.md`, no I-2b or I-2c. It holds the items of `./artifacts/t7-reads.md` and `./artifacts/t8-reads.md` (Requirements versus code) with their task, and the four departures with their task (3, 1, 2, 4). The additions of Task 16 are added when that task has read the `SKILL.md` statements.

## Items for later tasks

- Section 14 of the page (lines 863 and 864) names the checks of the test files that Tasks 17 and 18 write (`check_loop_pointers`, `check_terms_defined`, `check_copied_values`, `check_ref_phrases`, `check_wave_table`, `check_waits`, `check_result_block`, `check_skill_md`, `check_templates_*`, `check_qa_checks`). Task 17 must make the test file match that list or edit the page to what it built; Task 19 compares them.
- Line 147 says the 16 selection rules and the 26 map checks are each tied to the code by a test, and that the closed word lists are compared with the data lists in both directions: Task 17.

## Numbers that are measured repo limits (added after review 1, finding F1.2)

Line 834 (rule R9): "warning above 200, error above 500" is the repo-wide threshold of `make lint-architecture` for a command file (`Makefile:440-444`; the 5 warnings in `./artifacts/t11-arch.log` are commands above 200 lines). It is a measured fact of the repo's own check, not a limit of this skill; allowed.
