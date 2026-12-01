model: opus family: claude rung: top launch: opus family-fallback: no GPT T1 model is launchable on this install (GPT spawn path: none verified)
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T12.AC1 | The attempt added the n, source and thin-status text one line at a time, and only to the lines a reviewer had already named. Nothing caught the lines nobody named. The machine check at `attempt-2.diff:1627-1649` only confirms that each number in findings.md also appears in the saved figures file. It never checks that a number carries its n, source and thin status, so unnamed lines passed: `attempt-2.diff:87` (findings:15), `:121` (findings:49), `:203` (findings:131), `:239` (findings:167, "(n 3)" with no source and no thin status), `:265` and `:267` (findings:193 and 195), the UNVERIFIED bullets at `:618-620`, and the coverage table at `:626-631`, which has no thin-status column (`review-2.md:8-10`). The helper `basis(n, source)` at `attempt-2.diff:1050-1051` takes n as a separate argument, so n can come from a different group of records than the figure. At `attempt-2.diff:1223` it is called with `n_est` (19) for a figure that covers only the 8 simple and medium features (`review-2.md:7`). The test list at `attempt-2.diff:1853-2071` has no test of this coverage, and the test log shows the run passing anyway (`extras-2.log:2`). One citation in the review is off: F2.2 points to findings:581-583 and 589-594 (`review-2.md:8`), but in the diff those bullets and that table are findings:546-548 and 554-559 (`attempt-2.diff:618-620`, `:626-631`). findings:581 is the thin-floor list (`attempt-2.diff:653`). The problem it describes is real; only the line numbers are wrong. | Make "every figure carries n, source and thin status" a rule the check enforces. Take n from the same list of items the figure counts, so the two cannot drift apart. |
| T12.AC2 | Not missed; the review marks it met (`review-2.md:3`). The section is at `attempt-2.diff:199-261`. | Keep it. After re-rendering, the new rule must also pass here. Its tables are already covered by the source-and-thin-status line directly above each one (`attempt-2.diff:218`, `:225`, `:232`, `:249`, `:256`). |
| T12.AC3 | Not missed; the review marks it met (`review-2.md:4`). The table at `attempt-2.diff:269-298` already has n, thin-status and source columns. | Keep the table. Only the summary sentences at findings:193 and 195 (`attempt-2.diff:265`, `:267`) get n, source and thin status, which falls under AC1. |
| T12.AC4 | Not missed; the review marks it met (`review-2.md:5`). | Keep it, and re-check it after the re-render. |
| T12.AC5 | Not missed; the review marks it met (`review-2.md:6`). The caveats are at `attempt-2.diff:604-609`. | Keep it, and re-check it after the re-render. |

differs-by: The earlier attempts patched each line a reviewer named. This approach makes the check refuse any figure line or table that lacks n, source and thin status, and computes n from the list of items the figure counts rather than from a separately passed number.

steps:
1. In `.dev/estimation/tools/findings_figures.py`, change `basis()` so it takes the actual list of items the figure counts (records, files, comparison lines or issues) plus the source, and computes n as the length of that list. At each call site, pass the same filtered list the figure was computed from. For the line "Simple or medium features with an estimate over 16 hours", pass only the simple and medium features, so it renders n 8 and thin at 10, 15.
2. Add a coverage rule to `check()`. It applies to every line of findings.md outside fenced blocks that contains a number (as matched by `NUMBER`). Such a line passes only if one of these holds:
   - it contains the full form "n <int>; source <file or table>; thin status at the floors 5, 10 and 15: <status>", once for each group of counts that has its own n;
   - it is a table row in a table that has a "Thin status (floors 5, 10 and 15)" column and either a source column or a "Source:" line directly above the table;
   - it is a table row whose nearest non-blank line above the table already carries the full form.
3. Keep a short, explicit list of exempt sections and lines in the tool, with a one-line reason for each, so a reviewer can read it. Only definitions and policy parameters belong there: the owner-values table, the lines that define the floors and idle thresholds, and the input-integrity yes/no lines. Make sure no count, share or hours figure ends up on that list.
4. Fix every line the new rule reports, in the template or in the figure text. At minimum, give each count its own n, source and thin status in these places:
   - the population sentence (55 and 7);
   - the scout and summary file counts (45, 24, 24, 25, 24);
   - the 19 and 25 counts of the issue-type line;
   - the one-row-per-feature table: give it a source and a thin status;
   - the 82/19/2/42/10/9 sentence and the 55/7/198 sentence: name the comparison table and `dataset.jsonl` or the raw pages as sources;
   - the UNVERIFIED bullets ("5 files", "1 file", "the 7 non-public snapshot records");
   - the time-source coverage table: add a thin-status column (n per row, source `source-survey.md`);
   - the two thin-classes tables: add a thin-status column for the Records count.
5. In `.dev/estimation/tools/test_findings_figures.py`, add tests that:
   - fail on a figure line that has no thin status, and pass with one;
   - check that `basis()` gets its n from the list it is given;
   - check that the committed findings.md renders "n 8" on the simple-or-medium-over-16-hours line.
6. Run `uv run python -I .dev/estimation/tools/findings_figures.py figures`, then `render`, then `check`. The check must report 0 problems, including the new coverage rule. Then run `uv run pytest .dev/estimation/tools -q`.
7. Re-read the sections the review marked met (16-hour table, comparison, "How projected time varies with complexity", "Overhead on top of working time") in the re-rendered file. Confirm that no existing figure, threshold column, cannot-fill statement, identity-check result or UNVERIFIED caveat was dropped, and that every file still ends with exactly one newline and has no trailing spaces.

I did not open the template (diff lines 1678-1821) or the AC4 and AC5 sections line by line; the review marks both met. The risk: the new rule may flag more lines than the four findings list, and each one must be fixed, not added to the exempt list.

Relevant files:
- /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/retries/T12/attempt-2.diff
- /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/retries/T12/review-2.md
- /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/retries/T12/extras-2.log
