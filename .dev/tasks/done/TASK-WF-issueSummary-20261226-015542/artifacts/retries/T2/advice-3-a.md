model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed. The last review found 46 files expected, 46 answered and 0 incomplete (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-2.md:7`). | None. Keep the read records and start no helper again. |
| T2.AC2 | Not missed (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-2.md:8`). Two rows must follow the entry changes below. | Set four rows through a new dispositions file (step 2). The `explain.md` row becomes ruled out, and the `pr-submit.md` row becomes P-33. |
| T2.AC3 | Not missed (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-2.md:9`). The table's introduction says every listed entry is written in the command file itself (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-2.diff:12`). That becomes false once an entry cites another file. | Reword the introduction. Set the `explain.md` row to "never asks the user anything" and the `pr-submit.md` row to P-33. |
| T2.AC4 | Attempt 2 kept every citation inside the command file, even where that file only refuses a flag (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-2.diff:374`, `/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-2.diff:394`). The line refusing the explain format shows no question (`/home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/explain.md:104`). The research stops are visible in another file (`/home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/core/RESEARCH_CONFIG.md:19-20`). | Cite the line where the question can be read, in whichever file holds it. Remove the explain entry, because no such line was found for it. |
| T2.AC5 | Not missed in attempt 2 (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-2.md:11`). Attempt 1 missed it in P-14 (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-1.md:10`). | Keep attempt 2's P-14 kind of answer. The rewritten P-31 to P-33 carry all fields, and the ids run from P-1 to P-33 with no gap. |
| T2.AC6 | Not missed (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-2.md:12`). | None. Edit only the delivery file and files under the package's artifacts folder. |

differs-by: Each entry's "File and step" cites the line where the question itself can be read, even when that line is in a core or skill file. A stop with no such line gets no entry, and no shared note explains the citations.

steps:
1. After the revert, restore attempt 2's text as the base. From the repository root run `git apply .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-2.diff`, then make the edits below. This keeps the accepted fixes to P-10, P-14 and P-22. If the patch does not apply, copy its added lines without the leading `+`.

2. Write `/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r2.tsv` with four tab-separated rows (file, line, disposition):
   - `src/superclaude/commands/research.md`, `124`, `P-31`
   - `src/superclaude/commands/business-panel.md`, `67`, `P-32`
   - `src/superclaude/commands/explain.md`, `104`, `ruled out: the rule for runs with no person present; it refuses the interactive format there, and no line of the file shows a question or a set of decisions`
   - `src/superclaude/commands/pr-submit.md`, `58`, `P-33`

   Run `uv run python <artifacts dir>/set-dispositions.py <artifacts dir> <that file>`. Leave the row for line 359 of the pull request skill empty: Task 4 gives it the id P-33.

3. In `## Coverage: command files`, replace the sentence that starts `"Asks itself" lists the entries` with: `"Asks itself" lists the entries of the next section that belong to the command. Each entry names the file and line where the question can be read; for some entries that is a core file or a skill file, not the command file.`

4. In the table, set the `explain.md` row to `never asks the user anything` and the `pr-submit.md` row to `P-33`. Keep `research.md` at P-31 and `business-panel.md` at P-32. Under the table add: `/sc:explain has an interactive format (line 22 of its file), but no line of that file shows a question or a choice put to the person, so it has no entry.`

5. In P-14, extend "File and step" with `; the wait on a blocking review finding is in src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md, "Wave 9: The plan review", line 11`. In its kind of answer, change `The two waits the skill's reference files name are` to `Two waits that the skill's reference files name are`.

6. Delete the whole note that starts `The next four entries were added after an independent review`. Put no replacement there.

7. Delete the explain entry (old P-33). Replace P-31, P-32 and old P-34 with these entries, putting code marks around paths and flags as in the other entries:

   **P-31: clarifying questions and plan confirmation of a research run**
   - Command: `/sc:research`, a web research run.
   - File and step: `src/superclaude/core/RESEARCH_CONFIG.md`, "Default Settings", lines 19 and 20 (the planning strategies). The command file is `src/superclaude/commands/research.md`; its line 124 says only `--strategy planning` runs without clarification.
   - What is asked: line 19 (`intent_planning`) allows up to 3 clarifying questions, and the run starts after the answers. Line 20 (`unified`) shows the plan and starts after a confirmation; clarifying questions are optional there. Line 7 names `unified` as the default strategy.
   - Kind of answer: for the questions, a matter of fact that only the person knows (what they want to learn); for the plan, a choice between stated options (confirm it or not).
   - Gain: small. The questions collect the person's intent; for the plan, a check that it covers the question could help.
   - Cost: a guessed intent sends a long research run after the wrong question.
   - Decide setting: the quick mode of issue 1140, for the plan confirmation only.

   **P-32: the question-driven mode of the business panel**
   - Command: `/sc:business-panel`, a discussion of a business document by a panel of expert roles.
   - File and step: `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md`, "Example 4: Strategic Learning Session", lines 38 and 39. The command file is `src/superclaude/commands/business-panel.md`, where line 67 lists the mode.
   - What is asked: with `--mode socratic` the panel puts "strategic questions from multiple frameworks" to the person and goes on with "progressive questioning based on user responses".
   - Kind of answer: a matter of fact that only the person knows (their own thinking about the business).
   - Gain: none. The mode exists to make the person think.
   - Cost: a model would answer teaching questions in the person's place.
   - Decide setting: none is suitable; the quick mode of issue 1140 at most.

   **P-33: "fix these?" after the reviews of a pull request**
   - Command: `/sc:pr-submit`, which opens a pull request and handles the automatic reviewers' findings.
   - File and step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, "Wave / Phase Structure", step "Wave 4", line 359. The command file is `src/superclaude/commands/pr-submit.md`, where line 58 quotes the same question.
   - What is asked: at `--monitor 1`, when findings were verified, the run proposes the fixes with "fix these? y/n" and makes no edits. With `--frozen-head` a report replaces the question.
   - Kind of answer: a choice between stated options (yes or no).
   - Gain: the findings are already verified and diagnosed, so a recommendation can carry that evidence.
   - Cost: a yes is a go for code changes. The stop is limited to runs at level 1, and the default level is 3.
   - Decide setting: the basic setting.

8. Check before handing over:
   - Read the first cited line of every entry, P-1 to P-33. Each must show the question or the decisions its entry describes. If one does not, cite the line that does or rule the place out.
   - Confirm that each quoted phrase stands word for word in the cited line.
   - Confirm that `P-34` appears in neither the delivery file nor the ledger, that the table has 46 rows, and that each row's ids match the ledger.
   - Confirm that the file holds no em dash and no en dash.
   - Run `git status --short -- src/superclaude plugins .claude`; it must print nothing.

9. Limits of this advice: nothing was run, including the patch and the script. For P-1 to P-30, most cited lines were checked only by text search, so the reading in step 8 is needed.
