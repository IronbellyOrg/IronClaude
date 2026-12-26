model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

Bare file names below are in `/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/`. Paths starting `src/` are under `/home/coder/workspaces/worktrees/IronClaude/issue-919/`.

The blocking finding is supported. P-14 names "the approval wait of P-13" as one of its two waits (`attempt-3.diff:208`), while P-13 is already that stop (`attempt-3.diff:193-201`). The plan asks for one entry per stop.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed: `review-3.md:10` | None. Keep the read records. |
| T2.AC2 | Not missed: `review-3.md:11`. One row needs a new id because P-31 holds two stops (`attempt-3.diff:377`). | Move the ledger row for `src/superclaude/core/RESEARCH_CONFIG.md` line 20 from P-31 to P-34. |
| T2.AC3 | Not missed: `review-3.md:12`. The research row lists one id (`attempt-3.diff:53`). | Set that row to `P-31, P-34`. Keep the other 45 rows. |
| T2.AC4 | Marked met (`review-3.md:13`), but P-14 cites only general lines about every wait (`attempt-3.diff:206`), so its specific question sits in another field (`attempt-3.diff:208`). | Cite `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md:11` as P-14's step. |
| T2.AC5 | Marked met (`review-3.md:14`). The blocking fault is in the same entries: one stop is entered twice (`review-3.md:16`, `attempt-3.diff:203-211`). | Give P-14 one stop. Split P-31 into P-31 and P-34. Remove the overlap between P-24 and P-25. Every entry keeps all fields. |
| T2.AC6 | Marked met, but the reviewer could not run the check: `review-3.md:15` | Change nothing under the three folders, and run the check. |

differs-by: Entry boundaries are set by the stop itself (one question at one moment), not by the command-file line that mentions it. An entry that holds two stops is split or narrowed, and a stop held by two entries is left in one.

steps:
1. Create `/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r3.tsv` with this one tab-separated row (`<TAB>` stands for a tab):
   ```
   src/superclaude/core/RESEARCH_CONFIG.md<TAB>20<TAB>P-34
   ```
   From the repository root, run `uv run python <artifacts>/set-dispositions.py <artifacts> <artifacts>/t2-dispositions-r3.tsv`, where `<artifacts>` is that file's folder. Leave these rows alone:
   - Lines 50 and 57 of `src/superclaude/commands/iteration-plan.md` stay P-14, and lines 14 and 58 stay P-13.
   - All rows under `src/superclaude/skills/` stay empty for Task 4.

2. Restore the added lines `attempt-3.diff:12-401` into `docs/designs/decide-call-sites.md` word for word, without the leading `+`. Then make only the changes in steps 3 to 7.

3. In the coverage table, change the research row (`attempt-3.diff:53`) from `P-31` to `P-31, P-34`.

4. In P-13, replace the "What is asked" line (`attempt-3.diff:197`) with:
   ```
   - What is asked: the run "ends with an approval brief for the person", which shows the plan for approval, and then waits for the approver's exact approval line (`src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md`, line 8).
   ```

5. Replace the whole of P-14 (`attempt-3.diff:203-211`) with:
   ```
   ### P-14: a blocking finding still open after the second review of an iteration plan

   - Command: `/sc:iteration-plan`.
   - File and step: `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md`, "Wave 9: The plan review", line 11. The command file gives only the general form of a wait, one line that starts `DECISION NEEDED:` (`src/superclaude/commands/iteration-plan.md`, lines 50 and 57).
   - What is asked: when the one repeat review still leaves a blocking finding, the run refuses to go on and says "only the approver decides". The printed line gives the two ways on: change the plan, which starts a new review, or leave it unapproved (`src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py`, lines 25 to 27).
   - Kind of answer: something only the owner (here the approver) may settle.
   - Gain: the finding comes with a quote and evidence, so Decide could weigh whether it justifies changing the plan.
   - Cost: one model run at a stop that comes only after two reviews, for an answer that stays the approver's.
   - Decide setting: the basic setting, as advice only.
   ```

6. Remove the overlap on a missing target. P-24 and P-25 both claim it today (`attempt-3.diff:307`, `attempt-3.diff:317`).
   - In P-24, end the "File and step" line (`attempt-3.diff:306`) with `lines 28 and 29 (also line 31, for a missing target).`
   - In P-25, replace the "What is asked" line (`attempt-3.diff:317`) with:
   ```
   - What is asked: the wizard must stop "and ask (do not guess)" when the goal fits two kinds of review, the target that was given is too small, or a real run was asked for without its connection settings. The same line also names a missing target; that question belongs to P-24.
   ```

7. Split the research entry, which holds two different questions with two kinds of answer (`attempt-3.diff:377-378`). Replace P-31 (`attempt-3.diff:373-381`) with the first block. Add the second block after P-33, as the last entry.
   ```
   ### P-31: clarifying questions before a research run

   - Command: `/sc:research`, a web research run.
   - File and step: `src/superclaude/core/RESEARCH_CONFIG.md`, "Default Settings", line 19. The command lists the flag `--strategy` at `src/superclaude/commands/research.md`, line 25.
   - What is asked: with the intent strategy the run puts up to 3 clarifying questions to the person before it starts (`clarification: true, max_questions: 3, execution: after_clarification`).
   - Kind of answer: a matter of fact that only the person knows (what they want to learn).
   - Gain: none worth the call. The questions exist to collect the person's intent.
   - Cost: a guessed intent sends a long research run after the wrong question.
   - Decide setting: none is suitable; the quick mode of issue 1140 at most.
   ```
   ```
   ### P-34: confirm the plan of a research run

   - Command: `/sc:research`.
   - File and step: `src/superclaude/core/RESEARCH_CONFIG.md`, "Default Settings", line 20. The command lists the flag `--strategy` at `src/superclaude/commands/research.md`, line 25.
   - What is asked: with the unified strategy the run shows its plan and starts only after a confirmation (`plan_presentation: true, execution: after_confirmation`). The settings name unified as the default (line 7: `planning_strategy: unified`); the command file says the strategy is selected by complexity (`src/superclaude/commands/research.md`, line 40).
   - Kind of answer: a choice between stated options (go or change).
   - Gain: small. A check that the plan covers the question could help.
   - Cost: one model run before each confirmation, on a plan the person reads anyway.
   - Decide setting: the quick mode of issue 1140.
   ```

8. Check before review:
   - Read the first cited line of all 34 entries, and lines 25 to 27 of the `qa.py` file cited in P-14. Each must show what its entry describes.
   - Compare the entries of each command with each other. No question may be claimed by two entries, and no entry may hold two different questions.
   - Confirm that "the approval wait of P-13" no longer appears in the file.
   - Confirm 46 table rows, headings P-1 to P-34 each used once, and all fields in every entry.
   - Confirm that each command file's coverage ids match its ledger rows, and that `src/superclaude/core/RESEARCH_CONFIG.md` line 19 is P-31 and line 20 is P-34.
   - Confirm the file has no em dash and no en dash.
   - Confirm `git status --short -- src/superclaude plugins .claude` prints nothing.

9. Record for Task 4, in the approach notes and not in the ledger: `refs/review.md` line 11 of the iteration plan skill is the same stop as P-14, and `refs/approve.md` line 8 is the same stop as P-13. Task 3 continues the numbering at P-35.

Not checked: I ran no commands and did not re-read the source line of every unchanged entry, so step 8 matters.

Remaining risk: P-7 (`attempt-3.diff:137`) also mentions that `--interactive` asks before complex changes. I left it alone because no line of the command file states that as a separate question. A strict reviewer could still call it a second stop.

The smaller option is steps 4 and 5 alone, which fixes only the reported finding. Steps 6 and 7 remove the same kind of fault where the review did not flag it.
