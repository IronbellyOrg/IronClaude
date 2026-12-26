model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T6.AC1 | Not missed: both reviews mark it met (`review-1.md:2`, `review-2.md:3`). The accepted block is at `attempt-2.diff:679-690`. | Append the same block again, word for word. |
| T6.AC2 | Both attempts let the script work out which file a line number belongs to. Attempt 1's rule never looked at 18 of the 627 numbers (`review-1.md:6`). Attempt 2 kept a rule: the last file named, plus special cases (`attempt-2.diff:522-531`). That rule only recognises a file by a backticked path or short name, or the words "skill file" (`attempt-2.diff:553-561`). Phrases such as "the guide", "the watch file", "the coordinator's file" and "the command file" are not recognised, so the previous file stayed in force. At least 15 numbers were therefore compared with the wrong file (`review-2.md:7-17`). The count "627 of 627" (`attempt-2.diff:590-593`) cannot show this, because it counts numbers and not correct files. | Remove the rule. Record the meant file of every cited number in a table filled by reading each sentence. The script only checks that the table covers every number, in order, and that each number fits its recorded file. |
| T6.AC3 | Not missed: `review-1.md:4`, `review-2.md:5`. | No change to the text. Keep the file-text check (`attempt-2.diff:664-667`). |
| T6.AC4 | Not missed: `review-1.md:5`, `review-2.md:6`. | Put the new table in the package's `artifacts/` folder, and any scratch file in a temp folder outside the repository. |

differs-by: The file each cited line number belongs to is recorded as data, by a reader, for all 627 numbers; the script contains no rule that guesses it.

steps:
1. Append the section "The question for the owner" with its ask block to the end of `docs/designs/decide-call-sites.md`, copied exactly from `attempt-2.diff:679-690` without the leading `+`. Change nothing above it. Do this first, so the line numbers used in the table are final.

2. Make a worksheet in a temp folder outside the repository. For each delivery-file line that matches the number pattern at `attempt-2.diff:590` (any letter case), print the delivery-file line number, its entry id, the cited numbers in order and the full sentence. Do not print a guessed file.

3. Read the worksheet and write `artifacts/t6-line-files.tsv`, with three tab-separated columns: delivery-file line, cited numbers in order (separated by spaces), and full repo-relative path of the meant file.
   - One row covers consecutive numbers on one line that belong to the same file. Start a new row when the file changes, also when it changes back.
   - Fill the path from the meaning of the sentence. Do not generate it with attempt 2's rule and then patch it.

4. Check these places against the table. I read all the lines that cite numbers, and these are the ones where the last file named is the wrong answer or a short description is used:

   | Entry and field | Numbers and meant file |
   |---|---|
   | P-36, What is asked | 2299: `ccsession-tag/ccsession`. 433, 435, 461, 473, 445, 651: `ccsession-tag/README.md` |
   | P-39, What is asked | 476: `sc-auggie-review-protocol/SKILL.md`. 98, 99: its `refs/remediation-handoff.md` |
   | P-46, What is asked | 35, 37: `sc-issue-protocol/templates/launch-prompt.md`. 8, 3: `sc-coordinator-protocol/refs/plan-approval.md` |
   | P-46, Cost, and P-60, Cost | 34: `sc-coordinator-protocol/refs/watch.md` |
   | P-48, What is asked | 17: `sc-coordinator-protocol/templates/handoff.md`. 5, 3: its `refs/closeout.md` |
   | P-48, Gain | 13: `sc-coordinator-protocol/templates/handoff.md` |
   | P-62, What is asked | 48, 54: `launch-prompt.md`. 347, 353: `sc-pr-submit-protocol/SKILL.md` |
   | P-87, What is asked | 1092: `sc-reflect-protocol/SKILL.md`. 177, 131: its `refs/remediation-handoff.md`. 1178: `SKILL.md` again |
   | P-88, What is asked | 49: `sc-reflect-protocol/refs/report-template.md`. All later numbers: that skill's `SKILL.md` |
   | P-113, What is asked | First 91: `sc-release-protocol/SKILL.md`. 642: its `scripts/release.sh`. Last 91: `SKILL.md` again |
   | P-114, What is asked | 94: `sc-release-prep-protocol/SKILL.md` |
   | P-118, What is asked | 14: `sc-pr-submit-protocol/refs/conflict-intent.md`. Every other number, including the last 91: its `refs/conflict-mechanical.md` |
   | P-123, Cost | 61: `sc-sweep-protocol/SKILL.md` |
   | P-125, What is asked | 109: `conflict-mechanical.md`. 81: `src/superclaude/commands/pr-submit.md` |
   | "Two limits that apply to every entry", items 1 and 2 | 32, 15, 28: `sc-decide-protocol/SKILL.md` |

5. Confirm the table by content. In the temp folder, print each cited number with its sentence and the text of that line in the recorded file, then read them side by side. Where the text does not fit the sentence, correct the table's file. If no file fits, stop and report it, because the entries belong to completed tasks.

6. Compare the table once with attempt 2's rule (`attempt-2.diff:532-585`), run from the temp folder. The expected differences are the 15 numbers at `review-2.md:10-17`. Reread the sentence for any other difference, and for any of the 15 that does not differ. This comparison does not go into the final script.

7. Write `artifacts/t6-checks.py` again from `attempt-2.diff:455-669`. Keep the other checks as they are, because no blocking finding touches them. In check 3, keep the test that cited paths exist, and replace the whole file-guessing part (`attempt-2.diff:522-585`) with one function that takes the delivery text and the table text. It reports a failure when:
   - a delivery-file line that cites numbers has no table row, or a table row points to a line that cites none;
   - the numbers in a line's rows, joined in order, differ from the numbers found in that line;
   - a recorded file does not exist;
   - a number is below 1 or above the line count of its recorded file.

8. Have the script run that function on two altered in-memory copies and log both results. Use the first README number of P-36 (433), changed to 1105, one past the end of that file (1104 lines, `review-2.md:10`).
   - Changed in both the delivery text and the table: it must report out of range.
   - Changed only in the delivery text: it must report a mismatch with the table.
   - The script fails if either change goes unreported.

9. Make the result line say exactly what was done: how many numbers are cited, how many have a recorded file in `t6-line-files.tsv` (filled by reading), how many were checked, how many are out of range, and the two altered-copy results. Also print every table row to the log, so a reviewer can check the files without running anything.

10. Keep the plain `git status --short` replacement and its explanation in the log (`attempt-2.diff:652-662`). Run the script from the repository root with `uv run --no-project python`, and save the output and exit code to `artifacts/t6-checks.log`. Expect 627 cited, 627 recorded, 627 checked, 0 out of range, and `ALL CHECKS PASS`. If the count is not 627, find out why before going on.

Not checked: I had no way to run anything, so the steps are untested. I judged the meant files by reading the sentences and opened only some of the source files, so step 5 is still needed. The remaining risk is a wrong path typed into the table, which steps 4 to 6 are there to catch.
