model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | The criterion was met (`review-2.md:7`), but the order broke the file's own rule. The rule puts gain-high entries first (`attempt-2.diff:16`). P-23, whose gain is "as for P-21", still sat at rank 76 (`attempt-2.diff:130`, `review-2.md:12`). Matching the literal word "high" cannot see a gain given by reference. | Write the order out as the fixed id list in step 4, with every "as for" gain already resolved. P-23 becomes rank 68. |
| T5.AC2 | The criterion was met in form (`review-2.md:8`), but one reason failed each time. Attempt 1 chose P-54, whose step forbids picking a side (`review-1.md:7`, `src/superclaude/skills/sc-crash-recovery/SKILL.md:129`). Attempt 2 swapped in P-65 and offered a recommended order as new help (`attempt-2.diff:193`), which the report template already gives (`src/superclaude/skills/sc-crash-recovery/refs/report-template.md:98`). Both trusted the entry's Gain line. | Use P-11, P-68, P-7, P-33, P-50, in that order. Each reason says what the step already gives and what a call would add (step 5). Correct the Gain line of entry P-65 (step 1). |
| T5.AC3 | Not missed (`review-2.md:9`). | Keep the rule paragraph and the "approves nothing" sentences. Add how a place that fits two groups is placed (step 3). |
| T5.AC4 | Not missed (`review-2.md:10`). | Edit only the delivery file. Run the check in step 6. |

differs-by: The five, their order and their reasons come from reading what each source step already gives the person, and the whole rank order is a fixed list. Neither is computed from the wording of the entries' Gain lines.

steps:

1. In entry P-65, replace only the Gain line. Finding F2.1 names this line (`review-2.md:11`). Change no other entry. New line:

   `- Gain: small. The report already sorts the commands in a recommended order ("diagnose-then-act, lowest-risk-first", `src/superclaude/skills/sc-crash-recovery/refs/report-template.md`, line 98); a call could add only a reason for each place in that order.`

2. Insert `## Ranking` after `## Decide today` and before `## Coverage: command files`. Reuse the rule paragraph at `attempt-2.diff:14`, the command list at `attempt-2.diff:18-49` and the names paragraph at `attempt-2.diff:51`, without the leading `+`. Make these two changes:
   - The `/sc:validate-tests` bullet becomes: "which checks, against written test cases, that tasks are sorted into the right level of checking."
   - Add to the names paragraph: "The classifier is the step of `/sc:task` that picks the level of checking. Origin is the copy of the repository on GitHub that a checkout pushes to."

3. Between the rule paragraph and the command list, write this group paragraph in place of `attempt-2.diff:16`:

   "The rule was applied in seven groups, and the last column of the table names the group of each place. Group 1 is the five places named under the table; for these the source step was read again to see what help it already gives. Group 2 holds places that need only the basic setting (the single-model setting that runs today) and where the entry sees a clear gain; group 3 holds such places with a small gain. Group 4 holds places whose answer only the owner may settle, where a call could only be advice. Group 5 holds places that need a setting that does not run today: the deeper runs of issue 1720 (the work to switch Decide's multi-model settings back on), or the quick mode of issue 1140 (a request for a quick Decide mode, still open). Group 6 holds prompts and messages of scripts where the entry sees some gain. Group 7 holds places where the entry sees no gain worth a call, where the gain is already taken, where only the person can know the answer, or where no setting is suitable. Outside group 1, a place that fits two groups is in the later one. Inside groups 2 to 7, places whose entry calls the gain high come first, then the others by entry id; an entry that says "as for" another entry counts as that entry. The order by id is not an order of value. P-54 (conflicting signals after a crash) has a high gain but is not among the five: its skill lists it as an edge case and says "Do not pick a side", so that rule would have to change first. The table gives the kind of answer and the setting in short form; the full wording is in each entry. The ranking is a judgement. It approves nothing and decides nothing: no place below has a Decide call because of this list, and none gets one until the owner answers the question at the end of this file."

4. Write the table with the header at `attempt-2.diff:53-54`. For each id, copy its row from `attempt-2.diff:55-185` and change only Rank and Group. Use exactly this order:
   - Group 1, ranks 1-5: P-11, P-68, P-7, P-33, P-50.
   - Group 2, ranks 6-42: P-54, P-4, P-6, P-9, P-16, P-19, P-20, P-22, P-25, P-29, P-39, P-41, P-42, P-44, P-61, P-64, P-66, P-72, P-76, P-80, P-85, P-88, P-90, P-91, P-95, P-99, P-104, P-106, P-108, P-109, P-113, P-118, P-119, P-124, P-125, P-128, P-131.
   - Group 3, ranks 43-46: P-38, P-65, P-82, P-97.
   - Group 4, ranks 47-66: P-10, P-12, P-14, P-30, P-46, P-47, P-48, P-57, P-59, P-77, P-78, P-83, P-96, P-107, P-115, P-116, P-117, P-123, P-126, P-129.
   - Group 5, ranks 67-99: P-21, P-23, P-27, P-111, P-1, P-3, P-5, P-13, P-17, P-18, P-26, P-34, P-37, P-45, P-51, P-60, P-62, P-71, P-74, P-84, P-87, P-92, P-94, P-100, P-101, P-102, P-103, P-110, P-112, P-114, P-120, P-127, P-130.
   - Group 6, ranks 100-101: P-63, P-69.
   - Group 7, ranks 102-131: P-2, P-8, P-15, P-24, P-28, P-31, P-32, P-35, P-36, P-40, P-43, P-49, P-52, P-53, P-55, P-56, P-58, P-67, P-70, P-73, P-75, P-79, P-81, P-86, P-89, P-93, P-98, P-105, P-121, P-122.

5. Under the table write `### The five to do first` with these five bullets. The sources to re-read first are named after each one; do not copy those notes into the file.
   - "P-11 (the one question before a new issue is filed), in `src/superclaude/commands/issue.md`. The run has already judged how the new issue relates to existing ones, and when it only overlaps some of them the question already states a recommendation; for a contradiction of the person's own words or a duplicate it only lists the choices, so a recommended answer there would be new help. A call would have to work from those judgements, because the question may not repeat the words of an existing issue. A wrong recommendation costs little, because the person still answers and an issue or a comment can be changed afterwards."
     Source: `src/superclaude/skills/sc-issue-protocol/refs/create.md:129`.
   - "P-68 (the decisions an issue summary leaves open), in `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`. The template asks for one line per open decision, saying what each answer would do, and asks for no recommendation, so one beside each line would be new help. It can be written together with the summary, and it changes nothing by itself."
     Source: `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md:17`.
   - "P-7 (approve the removal of code that may still be used), in `src/superclaude/commands/cleanup.md`. The command must ask whenever code has any usage path, affects a public interface or leaves the session unsure, and its file asks for no recommendation with the question. Whether code is still used can be checked in the repository, so a call could name the places that use it and recommend keep or remove. A wrong "remove" that is followed deletes code in use, so the answer stays with the person."
     Source: `src/superclaude/commands/cleanup.md:133-144`.
   - "P-33 ("fix these?" after the reviews of a pull request), in `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`. The findings are already verified and diagnosed when the run asks, but the step words only a yes or no question, so a recommended answer would be new help. The question comes up only when a person chooses monitor level 1; the default is level 3, which does not ask it, so this place ranks below the three above. At level 1 the run makes no edit and no push, so nothing later in the run catches a wrong answer, and the yes or no stays with the person."
     Sources: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:359`, `src/superclaude/commands/pr-submit.md:25`.
   - "P-50 (the showing of the outstanding decisions), in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. A person sees the open decisions together here, so a recommendation beside each one that has none would help. A worker's question can already get a Decide draft when it is relayed, so a call adds help only for listed decisions that had no run. The watch file also says that a newly relayed question, never this list, starts a run; that rule would have to change first, which is why this place is last of the five."
     Sources: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:10-28` and `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:38`.

6. Check the result before handing it over:
   - The set of `### P-<n>:` headings equals the set of ids in the table: 131 each, no duplicates, ranks 1 to 131 with no gap.
   - Entries whose gain is high, directly or through "as for", are exactly P-7, P-11, P-21, P-23, P-27, P-33, P-50, P-54, P-68 and P-111. Each is in group 1 or at the head of its group.
   - Each row's kind of answer and setting match its entry.
   - The new text holds no em dash and no en dash.
   - `git status --short -- src/superclaude plugins .claude` prints nothing.

Not checked: I ran no script. I counted the 131 ids and their groups by hand from the entries, so the first check in step 6 is needed. The remaining risk is P-50: its gain is real but narrower than its entry's "high" suggests, and the reason now says so.
