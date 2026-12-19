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
