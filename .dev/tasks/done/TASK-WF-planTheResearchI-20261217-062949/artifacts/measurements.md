# Measurements of the twelve renderings (issue 961, Task 9)

## 1 What the plan asks for

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The plan asks for three measures, which are lookup steps, author effort and unnecessary text | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:127` |
| 1.2 | Lookup steps are `the number of section or heading jumps and scrolls a reader needs to answer, from the rendering alone, three questions: what is the scope, which areas changed, and what was verified and what was not run` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:127` |
| 1.3 | Author effort is `the number of fields to fill, placeholder comment lines left or removed, and lines to delete as not applicable` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:127` |
| 1.4 | Unnecessary text is `words and lines in the rendering that carry no fact from the fact sheet` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:127` |

## 2 The counting procedure, written before any count

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | The text counted in a rendering is the file without its first four lines, which are the header, a blank line, a rule and a blank line, and the answer lines are found by the marks [fact N.M] that every filled line of a rendering carries | [JUDGMENT] | `./artifacts/renderings/README.md` rows 2.1 and 2.7 |
| 2.2 | A heading jump is one heading line, meaning a line that starts with a number sign, among the lines from the top of the counted text down to and including the answer line | [JUDGMENT] | the author's choice of procedure |
| 2.3 | A scroll is one screen passed before the answer line, with the screen set at 40 lines, so the scrolls of an answer on line L are the whole number part of (L minus 1) divided by 40 | [JUDGMENT] | the author's choice of procedure, with the screen height as an assumption |
| 2.4 | The answer line of the scope question is the first line that carries a mark of a sheet row of section 2, the answer line of the areas question is the first line that carries a mark of a sheet row of section 3, and the answer line of the verification question is the last line that carries a mark of a sheet row of section 4, because the verified rows and the not-run rows both have to be found | [JUDGMENT] | the author's choice of procedure |
| 2.5 | The lookup steps of one question are its heading jumps plus its scrolls at the answer line, and the lookup steps of a rendering are the sum over the three questions | [JUDGMENT] | the author's choice of procedure |
| 2.6 | The fields to fill are the placeholder lines of the template text of the variant, which are lines that start with an HTML comment marker, lines that are only a dash, table rows made only of bars and spaces, and the lines Closes # and Refs #, counted on the incumbent at the baseline commit or on the variant file after its marker line | [JUDGMENT] | the author's choice of procedure |
| 2.7 | The placeholder comment lines left are the lines that start with an HTML comment marker in the counted text of a rendering, and the placeholder comment lines removed are those of the template text minus those left | [JUDGMENT] | the author's choice of procedure |
| 2.8 | The lines to delete as not applicable are the non-blank lines of the template text that are absent from the counted text as whole lines, with a ticked box read as an unticked box, minus the placeholder lines of row 2.6 | [JUDGMENT] | the author's choice of procedure |
| 2.9 | The author effort of a rendering is its fields to fill plus its lines to delete, and the comment lines left and removed are reported next to it | [JUDGMENT] | the author's choice of procedure |
| 2.10 | The unnecessary lines of a rendering are the non-blank lines of the counted text without a mark [fact N.M], and the unnecessary words are the words of those lines | [JUDGMENT] | the author's choice of procedure |
| 2.11 | The unnecessary lines and words are counted with `tail -n +5 <file> \| grep -v '^[[:space:]]*$' \| grep -vF '[fact ' \| wc -l` and the same command ending in `wc -w`, and every other count is made by `./artifacts/measurements-tools/count.py` | [JUDGMENT] | the author's choice of procedure |

## 3 The raw numbers, one row per sample and variant

| # | Sample | Variant | Lookup scope | Lookup areas | Lookup verification | Lookup steps | Fields to fill | Comments removed | Comments left | Lines to delete | Author effort | Unnecessary lines | Unnecessary words | Tag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | pr951 | incumbent | 2 | 3 | 13 | 18 | 8 | 6 | 0 | 1 | 9 | 38 | 381 | [MEASURED] |
| 3.2 | pr951 | variant-a | 2 | 3 | 13 | 18 | 9 | 6 | 0 | 1 | 10 | 39 | 386 | [MEASURED] |
| 3.3 | pr951 | variant-b | 3 | 4 | 20 | 27 | 16 | 11 | 0 | 1 | 17 | 52 | 453 | [MEASURED] |
| 3.4 | pr951 | variant-c | 2 | 4 | 12 | 18 | 13 | 8 | 0 | 1 | 14 | 45 | 415 | [MEASURED] |
| 3.5 | small | incumbent | 2 | 3 | 13 | 18 | 8 | 6 | 0 | 0 | 8 | 39 | 389 | [MEASURED] |
| 3.6 | small | variant-a | 2 | 3 | 13 | 18 | 9 | 6 | 0 | 0 | 9 | 40 | 394 | [MEASURED] |
| 3.7 | small | variant-b | 3 | 4 | 14 | 21 | 16 | 11 | 0 | 9 | 25 | 42 | 419 | [MEASURED] |
| 3.8 | small | variant-c | 2 | 4 | 9 | 15 | 13 | 8 | 0 | 0 | 13 | 46 | 423 | [MEASURED] |
| 3.9 | large | incumbent | 2 | 3 | 13 | 18 | 8 | 6 | 0 | 1 | 9 | 39 | 389 | [MEASURED] |
| 3.10 | large | variant-a | 2 | 3 | 13 | 18 | 9 | 6 | 0 | 1 | 10 | 40 | 394 | [MEASURED] |
| 3.11 | large | variant-b | 3 | 4 | 20 | 27 | 16 | 11 | 0 | 1 | 17 | 53 | 461 | [MEASURED] |
| 3.12 | large | variant-c | 2 | 4 | 5 | 11 | 13 | 8 | 0 | 1 | 14 | 46 | 423 | [MEASURED] |

## 4 How each column of the table is derived again

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | The three lookup columns and the lookup steps column are derived by the rules of rows 2.2 to 2.5 | [SOURCE] | `uv run python ./artifacts/measurements-tools/count.py` and the counted text of each rendering, which is the file without its first four lines |
| 4.2 | The fields to fill, comments removed, comments left, lines to delete and author effort columns are derived by the rules of rows 2.6 to 2.9 | [SOURCE] | `uv run python ./artifacts/measurements-tools/count.py`, which reads the template text of each variant with `git show acc38359bd2cfb771bddab09a445ef3c9061fb70:.github/PULL_REQUEST_TEMPLATE.md` for the incumbent and the text after the marker line of each variant file |
| 4.3 | The unnecessary lines and unnecessary words columns are derived by the rule of rows 2.10 and 2.11 | [SOURCE] | `tail -n +5 <rendering> \| grep -v '^[[:space:]]*$' \| grep -vF '[fact ' \| wc -l` and the same command ending in `wc -w` |
| 4.4 | The shell rule of row 2.11 and `./artifacts/measurements-tools/count.py` give the same unnecessary lines and the same unnecessary words for all twelve renderings | [MEASURED] | both commands run on 2026-12-17 and their output compared by eye row by row |
| 4.5 | The numbers of the table are written to `./artifacts/measurements-tools/counts.json` by `count.py`, and this file is assembled from that file by `./artifacts/measurements-tools/build_measurements.py` | [SOURCE] | the two scripts under `./artifacts/measurements-tools/` |

## 5 Limits of these counts

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 5.1 | The counts come from one counter, the script `./artifacts/measurements-tools/count.py` following the written procedure of section 2, and not from several independent counters | [SOURCE] | `./artifacts/measurements-tools/count.py` |
| 5.2 | The time a real reviewer needs to answer the three questions on a rendering is not known | [NOT KNOWN] | no human reviewer was timed |
| 5.3 | A lookup step is a count of heading jumps and scrolls and not a number of seconds, and the screen height of the scroll rule is an assumption | [SOURCE] | rows 2.2 and 2.3 |
| 5.4 | To measure real reviewer time one would need several reviewers who did not write the renderings, each timed on the same three questions for every rendering in a counterbalanced order, with the answers checked against the fact sheets | [JUDGMENT] | the author's view of a fair test |
| 5.5 | Whether a reader finds a correct answer at the counted place is not known | [NOT KNOWN] | no reader read a rendering |
| 5.6 | The renderings were filled by one author from three fact sheets, so the counts show the shape of the variants on those three samples and not on any other pull request | [SOURCE] | `./artifacts/renderings/README.md` |

## 6 Judgments

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 6.1 | Variant A changes the reading path of a reviewer very little, because it keeps the incumbent order and a reviewer still passes the whole checklist before the testing text | [JUDGMENT] | the incumbent and variant A rows of the table in section 3 |
| 6.2 | Variant A helps with unfinished work, because it puts a non-closing reference line next to the closing one, so an author of a pull request that did not finish its issue has a ready line to keep instead of rewriting the pre-filled closing line | [JUDGMENT] | `./artifacts/renderings/pr951-variant-a.md` and `./artifacts/renderings/small-variant-a.md` |
| 6.3 | Variant A loses no checklist truth, because every checklist line of the incumbent stays and only prompts are reworded, but its testing prompt still sits after the checklist, so a not-run item is easy to miss | [JUDGMENT] | `./artifacts/variants/variant-a-minimal.md` and the lookup columns of the table in section 3 |
| 6.4 | Variant B helps on a large change, because the change map by area and the verification matrix answer the area and verification questions in tables, but it hurts a reviewer by repeating the verification facts in the matrix and again in the testing text | [JUDGMENT] | `./artifacts/renderings/large-variant-b.md` and the unnecessary text columns of the table in section 3 |
| 6.5 | Variant B costs the author of a small change extra work, because the expanded section has to be deleted by hand, and the rule that counts only lines of difference lets a risky small change skip the risk, rollout and verification-matrix sections | [JUDGMENT] | `./artifacts/renderings/small-variant-b.md` and the lines-to-delete column of the table in section 3 |
| 6.6 | Variant B can lose evidence when the author ticks the wrong path box or deletes the expanded sections, because nothing checks the choice against the real line count | [JUDGMENT] | `./artifacts/variants/variant-b-size-aware.md` |
| 6.7 | Variant C helps a reviewer most on the lookup questions, because the scope, the areas and the verification table sit at the top and a reviewer does not pass the checklist to reach them | [JUDGMENT] | the lookup columns of the table in section 3 |
| 6.8 | Variant C hurts by asking the author to fill two tables and by moving the checklist and the not-available contribution section below the top fields, so a reviewer who relies on the incumbent order must scroll to them | [JUDGMENT] | the fields and effort columns of the table in section 3, and `./artifacts/variants/variant-c-reviewer-first.md` |
| 6.9 | Variant C can lose reasoning that does not fit a one-line scope field, because it drops the Summary heading and leaves only the Changes and Notes sections for such text, although its verification table keeps the unrun items visible | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md` rows 1.4, 1.5 and 1.10 |
| 6.10 | The incumbent handles missing evidence only through free text, and variants A and B on the small path ask for what did not run and why but do not force a row for it, while variant B on the expanded path and variant C make every check a row that needs a result and a reason | [JUDGMENT] | the testing and verification sections of the renderings of the three samples |
| 6.11 | The incumbent offers only a pre-filled closing line, so a pull request that finished no issue needs the author to rewrite it, and variants A, B and C all offer a reference line next to the closing line, so the author keeps one of the two lines and deletes the other | [JUDGMENT] | the Related Issues sections of the three variant files under `./artifacts/variants/` |
| 6.12 | The strongest reader-facing candidate is variant C and the smallest change to roll out is variant A, and variant C already carries the reference-line change of variant A, so choosing variant C gives up none of the gain of variant A | [JUDGMENT] | rows 6.2 and 6.7 of this section and `./artifacts/variants/variant-c-reviewer-first.md` row 1.14 |
| 6.13 | These judgments rest on three samples, one author of the renderings and no reviewer who read them, so they describe tendencies and do not prove that a reviewer finds anything faster | [JUDGMENT] | section 5 |
