model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path: none verified, launched on opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed: `review-2.md:7`. | None. Keep the three read records as they are. |
| T2.AC2 | Not missed: `review-2.md:8`. Two dispositions become wrong once the explain entry goes and the pull request entry is renumbered (`attempt-2.diff:391`, `attempt-2.diff:401`). | Apply a new dispositions file (step 1). |
| T2.AC3 | Not missed: `review-2.md:9`. The explain row (`attempt-2.diff:30`) and the pull request row (`attempt-2.diff:43`) must follow the new dispositions. | Explain goes back to "never asks the user anything". Pull request becomes P-33. |
| T2.AC4 | Attempt 2 cited lines that refuse a flag, not lines that ask: P-33 at `attempt-2.diff:394` and P-31 at `attempt-2.diff:374` (`review-2.md:13`). P-32 has the same weakness. It cites a flag description and admits the file does not say it waits (`attempt-2.diff:384-385`). | Cite the line where the question is put: `src/superclaude/core/RESEARCH_CONFIG.md:19-20`, `src/superclaude/modes/MODE_Business_Panel.md:99`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:359`. Remove the explain entry. |
| T2.AC5 | Attempt 1 left P-14 without a kind of answer (`review-1.md:10`). Attempt 2 fixed it (`review-2.md:11`, `attempt-2.diff:204`). | Keep the fixed P-14. Give P-31 to P-33 every field. Use ids P-1 to P-33 with no gap. |
| T2.AC6 | Not missed: `review-2.md:12`. | None. Edit only the delivery file and the package's artifacts folder. |

differs-by: An entry exists only if some line puts the question to the person, and it cites that line even when it is in a shared file or skill file. A line that only names or refuses a flag never supports an entry, so explain is ruled out and the shared note above the last entries is dropped.

steps:

1. Create `/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r2.tsv`. Separate the columns with tabs (shown here as `<TAB>`). Leave the older dispositions files unchanged.
   ```
   src/superclaude/commands/explain.md<TAB>104<TAB>ruled out: a rule that refuses the interactive format when no person is present; neither this line nor any other line of the file shows a question or a set of decisions
   src/superclaude/commands/pr-submit.md<TAB>58<TAB>P-33
   src/superclaude/core/RESEARCH_CONFIG.md<TAB>19<TAB>P-31<TAB>review of Task 2
   src/superclaude/core/RESEARCH_CONFIG.md<TAB>20<TAB>P-31<TAB>review of Task 2
   src/superclaude/modes/MODE_Business_Panel.md<TAB>99<TAB>P-32<TAB>review of Task 2
   src/superclaude/commands/cleanup.md<TAB>22<TAB>ruled out: the usage line that only lists the flag; what the flag adds is described in entry P-7
   src/superclaude/commands/cleanup.md<TAB>86<TAB>ruled out: a usage example that only shows the flag; what the flag adds is described in entry P-7
   ```
   The two cleanup rows replace a reason saying the file does not say what the flag asks. `src/superclaude/commands/cleanup.md:87` does describe it: "user guidance for complex decisions".

2. From the repository root, run `uv run python <artifacts>/set-dispositions.py <artifacts> <artifacts>/t2-dispositions-r2.tsv`, where `<artifacts>` is the folder in step 1. Leave the ledger row for line 359 of the pull request skill file to Task 4, which owns that folder.

3. Restore the two sections in the delivery file from the added lines of `attempt-2.diff:10-367`, without the leading `+`. Entries P-1 to P-30 stay word for word, except for the P-7 addition in step 5. Do not restore `attempt-2.diff:369`, the false shared note. Put no replacement sentence there that gives one reason for several entries.

4. Make these changes in the coverage section:
   - Set the explain row to "never asks the user anything" and the pull request row to P-33. Keep research at P-31 and business panel at P-32.
   - In the intro (`attempt-2.diff:12`), replace the sentence about "Asks itself" with: `"Asks itself" lists the entries of the next section that belong to the command; each entry names the file and line where its question is written.` The old sentence says the asking place is in the command file itself, which is not true of P-31 and P-32.
   - Under the table, add: `/sc:explain has an interactive format (src/superclaude/commands/explain.md, line 22), and the worker rules list it among the flags that "exist to involve a person" (src/superclaude/core/WORKER-CONTRACT.md, line 14). It has no entry because no line of the command file shows a question or a set of decisions.`

5. In P-7, add to "What is asked": `With the flag --interactive the command also "asks before complex changes" (src/superclaude/core/HOW-WE-WORK.md, line 163).`

6. Write P-31, "clarifying questions and plan confirmation of a research run":
   - Command: as in `attempt-2.diff:373`.
   - File and step: `src/superclaude/core/RESEARCH_CONFIG.md`, "Default Settings", lines 19 and 20. The command lists the `--strategy` flag at `src/superclaude/commands/research.md`, line 25.
   - What is asked: with the intent strategy, up to 3 clarifying questions before the run starts (line 19: `clarification: true, max_questions: 3, execution: after_clarification`). With the unified strategy, the plan is shown and the run starts after a confirmation (line 20: `plan_presentation: true, execution: after_confirmation`). The configuration file names unified as the default (line 7). The command file says the strategy is selected by complexity (line 40).
   - Kind of answer, gain, cost and setting: as in `attempt-2.diff:376-379`.

7. Write P-32, "the question-driven mode of the business panel":
   - Command: as in `attempt-2.diff:383`.
   - File and step: `src/superclaude/modes/MODE_Business_Panel.md`, "Phase 3: SOCRATIC INQUIRY (Question-Driven Exploration)", line 99 (also lines 106 to 110 and 309). The command lists the mode at `src/superclaude/commands/business-panel.md`, line 67.
   - What is asked: the panel must "Present questions for user reflection and response" (line 99). An example is "what job is it hired to do?" (line 107). The output template then holds "[Await user responses]" (line 309).
   - Kind of answer, gain, cost and setting: as in `attempt-2.diff:386-389`.
   - Drop the attempt 2 sentence saying the command file does not say it waits.

8. Write P-33, "'fix these?' after the reviews of a pull request":
   - Command: as in `attempt-2.diff:403`.
   - File and step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, "Wave / Phase Structure (refs are LAZY-loaded per wave, never pre-loaded)", the Wave 4 bullet, line 359. The command file names the same question at `src/superclaude/commands/pr-submit.md`, line 58, where it says a frozen-head run replaces it.
   - What is asked: at `--monitor 1`, once findings are verified, the run must `PROPOSE "fix these? y/n" and apply NO edits`.
   - Kind of answer and setting: as in `attempt-2.diff:406` and `attempt-2.diff:409`.
   - Gain: high. The findings are already verified, so a recommendation can carry that evidence.
   - Cost: one model run per such stop. The levels above 1 apply fixes without this question, so the gain is limited to runs a person chose to keep in hand.
   - Do not reuse "the stop comes on every such run" (`attempt-2.diff:407`). A run with no verified finding only reports (`src/superclaude/pr_submit/fsm.py:1344-1346`).

9. Check before review:
   - Read the first cited line of all 33 entries. Each must show the question or decisions its entry describes. If one does not, fix the citation, not the wording around it.
   - Confirm 46 table rows, ids P-1 to P-33 each used once as a heading, and every field present in every entry.
   - Confirm `P-34` appears in neither the delivery file nor the ledger, and that the ledger ids for each command file match its coverage row.
   - Confirm the delivery file has no em dash or en dash.
   - Confirm `git status --short -- src/superclaude plugins .claude` prints nothing.

I ran no commands, because I have read-only tools. I did not re-read the cited line of every entry from P-1 to P-30, so step 9 matters for those too. The main remaining risk is that a reviewer still wants an entry for the explain command's interactive format. The sentence added in step 4 states openly why it has none.
