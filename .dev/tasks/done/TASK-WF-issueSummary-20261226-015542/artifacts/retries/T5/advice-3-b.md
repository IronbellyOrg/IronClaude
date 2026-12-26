model: claude-opus-5-6 family: claude rung: top launch: opus
family-fallback: GPT spawn path: none verified, launched on opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | Not missed (review-2.md:7). The order was wrong, though. Attempt 2 promised "gain high first" (attempt-2.diff:16) but left P-23 at rank 76 (attempt-2.diff:130). Its gain line only points to P-21, so its high level was not applied (review-2.md:12). | Use the fixed order in step 3. It has 131 ids and is sorted by a gain level that is worked out by hand and shown in the table. |
| T5.AC2 | Not missed on form (review-2.md:8), but the reasons failed twice. Attempt 1 used P-54, whose skill forbids picking a side (review-1.md:7, src/superclaude/skills/sc-crash-recovery/SKILL.md:129). Attempt 2 swapped in P-65 (attempt-2.diff:193), but the report template already sorts those commands (src/superclaude/skills/sc-crash-recovery/refs/report-template.md:98, review-2.md:11). | Use P-11, P-68, P-50, P-7 and P-33, with the reasons in step 5. Each was checked against its source for a recommendation that already exists and for a rule against one. |
| T5.AC3 | Not missed (review-2.md:9). The rule and the "approves nothing" sentence are at attempt-2.diff:14 and attempt-2.diff:16. | Keep the rule paragraph and that sentence. Replace the text on groups and order (step 2). |
| T5.AC4 | Not missed (review-2.md:10). | Edit only `docs/designs/decide-call-sites.md`, then run the status command of this criterion. |

differs-by: The gain level of every entry is worked out by hand, printed as its own table column and used as the only sort key inside a group. The five are the high-gain, basic-setting places left after checking each source file for a recommendation that already exists or is forbidden. Earlier attempts relied on the wording of the entries for both.

steps:

1. **Correct one entry line.** Finding F2.1 names it (review-2.md:11). In entry P-65, replace the Gain line with the line below. Change no other entry line.

   `- Gain: small. The report template already asks for the commands in a recommended order (`src/superclaude/skills/sc-crash-recovery/refs/report-template.md`, line 98), so a call could only test that order or add reasons for it.`

2. **Write the opening of `## Ranking`,** after `## Decide today` and before `## Coverage: command files`.
   - Copy the rule paragraph from attempt-2.diff:14 unchanged.
   - Replace the paragraph at attempt-2.diff:16 with this text:

   > The rule was applied in seven groups, and the table names the group and the gain of each place. The gain is `high`, `small` or `none` where the entry says so ("little" counts as small), `some` where the entry names a gain without saying how large it is, and `taken` where Decide already runs. Where an entry says "as for" another entry, it has the gain of that entry.
   >
   > Group 1 is the five places named under the table. Group 2 holds the other places that need only the basic setting (the single-model setting that runs today) and have a high gain or some gain. Group 3 holds such places with a small gain. Group 4 holds places whose answer only the owner may settle and that need only the basic setting, so a call could only be advice. Group 5 holds places that need a setting that does not run today: the deeper runs of issue 1720, or the quick mode of issue 1140 (a request for a quick Decide mode, still open). Group 6 holds stops that exist only as a message of a script and have a small gain. Group 7 holds every place whose gain is none or already taken, whatever its setting.
   >
   > In groups 2 to 6 a high gain comes first, then some, then small; places with the same gain, and all of group 7, stand in the order of their ids, which is not an order of value. P-54 has a high gain and needs only the basic setting, but it is not among the five: its skill says "Do not pick a side", which forbids the recommendation itself, so that rule would have to change first.
   >
   > The table gives the kind of answer and the setting in short form; the full wording is in each entry. The ranking is a judgement made from the entries. It approves nothing and decides nothing: no place below has a Decide call because of this list, and none gets one until the owner answers the question at the end of this file.

   - Copy the explanations of names from attempt-2.diff:18-51, with three changes:
     - In the lead sentence, replace "each in the words of its entry further down" with "each in a few words".
     - Describe `/sc:validate-tests` as "which checks that tasks are sorted into the right level of checking".
     - After the sentence on monitor level 1, add "Level 3 is the default."

3. **Write the table from this fixed list.** Do not compute the order by searching the entries for words. The columns are Rank, Entry, Command or skill, The place in a few words, Kind of answer, Decide setting it needs, Gain, Group.

   | Ranks | Group | Entries in order, with gain |
   |---|---|---|
   | 1-5 | 1 | high: P-11, P-68, P-50, P-7, P-33 |
   | 6-42 | 2 | high: P-54. some: P-4, P-6, P-9, P-16, P-19, P-20, P-22, P-25, P-29, P-39, P-41, P-42, P-44, P-61, P-64, P-66, P-72, P-76, P-80, P-85, P-88, P-90, P-91, P-95, P-99, P-104, P-106, P-108, P-109, P-113, P-118, P-119, P-124, P-125, P-128, P-131 |
   | 43-46 | 3 | small: P-38, P-65, P-82, P-97 |
   | 47-66 | 4 | some: P-10, P-12, P-14, P-30, P-46, P-48, P-57, P-59, P-78, P-83, P-96, P-107, P-115, P-116, P-117, P-123, P-126, P-129. small: P-47, P-77 |
   | 67-100 | 5 | high: P-21, P-23, P-27, P-111. some: P-1, P-3, P-18, P-37, P-45, P-60, P-62, P-74, P-87, P-92, P-94, P-100. small: P-2, P-5, P-13, P-17, P-26, P-34, P-51, P-71, P-84, P-101, P-102, P-103, P-110, P-112, P-114, P-120, P-127, P-130 |
   | 101-102 | 6 | small: P-63, P-69 |
   | 103-131 | 7 | none, except P-49, which is taken: P-8, P-15, P-24, P-28, P-31, P-32, P-35, P-36, P-40, P-43, P-49, P-52, P-53, P-55, P-56, P-58, P-67, P-70, P-73, P-75, P-79, P-81, P-86, P-89, P-93, P-98, P-105, P-121, P-122 |

4. **Fill the other cells** by entry id from the rows at attempt-2.diff:55-185, with these corrections:
   - P-27 setting: "quick mode (issue 1140), or deeper runs (issue 1720)".
   - P-3 kind: "a matter of fact, or a choice between options".
   - P-5 kind: "a choice between options, and matters of fact".
   - P-25 kind: "a choice between options, or a matter of fact".

5. **Write `### The five to do first`** with these five reasons:
   - P-11 (the one question before a new issue is filed), in `src/superclaude/commands/issue.md`. The stop comes up when the draft contradicts the person's own description, or when an existing issue duplicates or overlaps the new one, and a call can check those facts. For an overlap the question already states a recommendation, so there a call could only test it; for a contradiction or a duplicate the skill asks for none.
   - P-68 (the decisions an issue summary leaves open), in `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`. When a summary leaves decisions open, it has one line for each that says what every answer would do, and the template asks for no recommendation there. One beside each line would reach the person as they read it and changes nothing by itself; the cost is one run per open decision.
   - P-50 (the showing of the outstanding decisions), in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. The list shows each open question with its options and no recommendation, so one beside each could let the person answer faster. A question that already had a run when it was relayed needs no second one. The watch file makes a newly relayed question the trigger of a run and never this list, so that rule would have to change first.
   - P-7 (approve the removal of code that may still be used), in `src/superclaude/commands/cleanup.md`. Whether code is still used can be checked in the repository, so a recommendation can bring evidence, and the command file does not ask for a recommendation with this question. A wrong one that is followed deletes code that is in use, so the yes stays with the person.
   - P-33 ("fix these?" after the reviews of a pull request), in `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`. The findings are already verified when the question is put, so a recommendation can carry that evidence. The question comes up only at monitor level 1, which a person has to choose because level 3 is the default. At level 1 the run makes no edit and no push, so nothing later in the run catches a wrong answer.

   The sources for these reasons are:
   - P-11: src/superclaude/skills/sc-issue-protocol/refs/create.md:129
   - P-68: src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md:17
   - P-50: src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:10, src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:35 and src/superclaude/cli/asks/decision_view.py:545-557
   - P-7: src/superclaude/commands/cleanup.md:133-144
   - P-33: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:359, src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md:78 and src/superclaude/commands/pr-submit.md:25

6. **Check the result before handing it over.**
   - The ids in the table and the ids in the `### P-<n>:` headings are the same set of 131, each once, with ranks 1 to 131 and no gap.
   - Read the Gain line of all 131 entries beside the Gain column, following each "as for" to its target: P-22 to P-19, P-23 to P-21, P-89 to P-28, P-90 and P-108 to P-39, P-91 and P-109 to P-41. If a line disagrees with step 3, correct the row and its position, not the entry.
   - In groups 2 to 6 no row stands above a row of the same group with a higher gain, and rows with equal gain are in id order. Group 7 is in id order.
   - Each of the five reasons has at most three sentences and names its id and file.
   - The new text holds no em dash and no en dash.
   - `git status --short -- src/superclaude plugins .claude` prints nothing. The diff of the delivery file shows only the new section and the one Gain line of P-65.
