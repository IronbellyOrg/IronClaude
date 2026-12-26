pick: advice-4-b.md; runner-up: advice-4-a.md; reason: 0 vs 1 review findings cited
## Task 4: Read the other 19 skill folders, then add their coverage rows and entries
AC ids, in bullet order: T4.AC1, T4.AC2, T4.AC3, T4.AC4, T4.AC5, T4.AC6
Acceptance criteria:
- `./artifacts/t4-read-*.md` name every tracked file of the 19 folders at least once (compare with `git ls-files src/superclaude/skills/<folder>`), and each file's latest answer is complete, with ranges from line 1 to the line count that `wc -l` prints and no gap (byte ranges from byte 1 to `wc -c`).
- Every ledger row for a file in these 19 folders has a disposition, and every place listed in `./artifacts/t4-read-*.md` has a ledger row. The ledger holds rows for `src/superclaude/skills/sc-release-split-protocol/SKILL.md` lines 177, 228 and 374, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` line 359, `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md` line 77 and `src/superclaude/skills/sc-task-protocol/SKILL.md` lines 235 to 236, each with an entry id.
- The skill coverage table holds 38 rows in all, one for each folder named in Task 3 and in this task, each with its full path in the first column; a row says "never asks the user anything" only when no ledger row for that folder carries an entry id.
- Every new entry names a file and a step with a line number, and a Read of that line shows the question or the set of decisions the entry describes.
- Every new entry has all the fields listed in Constraints, and no id is used twice in the file.
- `git status --short -- src/superclaude plugins .claude` prints nothing.
Steps:
1. **Restore attempt 3.** Run `git apply --check`, then `git apply`, on `attempt-3.diff`. Keep ids P-73 to P-125.

2. **Build the inventory before editing.** Create `t4-messages.tsv` in the artifacts folder with these columns: entry, file, line, message number, exact words, ways on (0, 1, 2 or more), used in the entry (quoted, pointed to, or left out with a reason).
   - Find the statements to test. Search entries P-73 onward, and the paragraph and table above them, for: `one|two|three|four|both|each|neither|none of|only|other|same|one more|also line|lines [0-9]`.
   - For each hit, open every cited line with Read and copy out **every** message on it. Do not use search output, because it cuts long lines.
   - Then search the same file and its error table for the same halt reason or wording, to find lines the entry leaves out.
   - The inventory for P-119, in `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`:

   | Line | Message | Ways on |
   |---|---|---|
   | 361 | the fix touched files with the operator's own changes | 1 |
   | 361 | the fix commit failed | 2 |
   | 361 | the pull request head moved, with the added sentence on the local commit | 2 |
   | 361 | the fix commit sits on other local commits | 2 |
   | 362 | the pull request is not open, with the added sentence on the local commit | 2 |

3. **Correct these entries.** I found each fault by reading the source.
   - **P-119** (attempt-3.diff:676).
     - Replace "three messages to the operator name two ways on:" with "these messages to the operator each name two ways on:".
     - Keep the three quotes and add: "Publish those commits yourself if you want them on the PR, otherwise drop them" (line 361).
     - Add to "File and step": "The error table of the same file covers these halts in lines 444 to 447."
     - Change the cost to: "a wrong drop loses the fix or the other local commits, so the act stays with the person."
   - **P-118** (attempt-3.diff:665-666). It says the error table "has one of them in line 440", but `SKILL.md:442` names the message of line 53 too, and `SKILL.md:443` covers the other conflict halts. It also lists where that message is reused and omits `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:321`.
     - Write: "The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` covers these halts in lines 440, 442 and 443."
     - Write: "lines 306 and 321 point to this message, and line 91 uses it again for the halt of the lock check."
   - **P-88** (attempt-3.diff:366). "What two calling skills do with that flag" reads as a full count, but `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1006` names a third skill that reads it. Write: "Lines 1001 and 1002 of `SKILL.md` say that the repair chain of `/sc:troubleshoot` and the end-of-task step of `/sc:task` show it to the user; the same table lists the other readers of the flag."
   - **P-87** (attempt-3.diff:355).
     - `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md:131` states the choice as well. Add: "and the prompt of entry P-16 repeats it in line 131".
     - `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1178` has a third way. Add: "Line 1178 adds a third way, to consolidate, for a new symbol that duplicates an existing one."
   - **P-98** (attempt-3.diff:466-468). Both cases name two ways on, not one. Add: "For the other case it says: "the owner runs again with the matching option or with none"" (`src/superclaude/skills/sc-release-testing-protocol/SKILL.md:138`). Change the gain to "none worth a call. The ways on are stated."
   - **P-110** (attempt-3.diff:585-586). Its list omits `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:219`. Add: "After the third round of added logging the report says to "escalate to structural change (a different repro harness, a different test scope, or a redesign of the failing component's observability)" (line 219)." Change "(also line 119)" to "(also lines 119 and 219)".
   - **P-100** (attempt-3.diff:485). Add "The error table of `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` says the same in line 157."
   - **P-97** (attempt-3.diff:455). Add "(also line 134)".
   - **P-106** (attempt-3.diff:545). Add "`src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, line 104, offers the resume as well."

   I checked these counts and they hold, so leave them: P-74 (two forms), P-92, P-102 (a third question and three more), P-112, P-113, P-114, P-117 (I read all nine legs), P-120, P-121, P-122, P-124 (three steps, two places) and P-125.

4. **Add three entries after P-125**, with all seven field lines. They pass the test the list already uses: the text names two ways on, or leaves a named decision to a person.
   - **P-126: a commit that the evidence check of a pull request run refuses.**
     - Command: `/sc:pr-submit` (see entry P-33).
     - File and step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, "Error Handling", line 439 (also line 348).
     - Asked: "a refusal from an earlier commit of the branch is the repository owner's to decide" (line 439). Line 348 gives the reason: "this skill never rewrites history, so stop for the repository owner". The text puts no question.
     - Kind: something only the owner may settle.
     - Gain: Decide could say what the refused file holds.
     - Cost: the way out can mean rewriting history, so the act stays with the owner.
     - Setting: the basic setting, as advice only.
   - **P-127: a release preparation that is not ready when testing starts.**
     - Command: `/sc:release-testing` (see entry P-18).
     - File and step: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Waves", line 80 (also line 128).
     - Asked: for the refusal `prep`, "the owner merges the prep pull request, or fixes the leg its line names in a fix pull request into the development branch" (line 80; a leg is one part of the check). The text puts no question.
     - Kind: a choice between stated options.
     - Gain: small. The refusal line already names what is missing.
     - Cost: one model run on a stop that ends the run.
     - Setting: the quick mode of issue 1140, if any.
   - **P-128: the decisions a diagnosis report leaves to a person.**
     - Command: `/sc:troubleshoot` (see entry P-29).
     - File and step: `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md`, "In plain words", line 35.
     - Asked: the report is to hold "one line per decision the report leaves to a person, saying what each answer would do" (line 35). P-88 enters the same line of the reflect report. Do not quote the rest of line 35: it holds the phrase the plan bans (plan file, line 142).
     - Kind: a choice between stated options.
     - Gain and cost: as for P-88.
     - Setting: the basic setting.
   - Coverage rows: add P-126 to `sc-pr-submit-protocol`, P-127 to `sc-release-testing-protocol` and P-128 to `sc-troubleshoot-protocol`. I found none of these three stops in a command file, so the command table stays as it is.

5. **Add the ledger rows** through a new file `t4-dispositions-r4.tsv` (file, line, disposition, `full read, attempt 4`), applied with `set-dispositions.py`.

   | File under `src/superclaude/skills/` | Lines | Disposition |
   |---|---|---|
   | `sc-pr-submit-protocol/SKILL.md` | 442, 443 | P-118 |
   | `sc-pr-submit-protocol/SKILL.md` | 444, 445, 446, 447 | P-119 |
   | `sc-pr-submit-protocol/SKILL.md` | 348, 439 | P-126 |
   | `sc-pr-submit-protocol/SKILL.md` | 455 | `ruled out: the row names the status the run ends with and says that nothing is changed automatically; it puts no question and names no way on` |
   | `sc-pr-submit-protocol/SKILL.md` | 347 | `ruled out: the plan check refuses and the run halts, naming each refused package and key; the line puts no question and names no way on` |
   | `sc-pr-submit-protocol/refs/conflict-mechanical.md` | 321 | P-118 |
   | `sc-release-testing-protocol/SKILL.md` | 80, 128 | P-127 |
   | `sc-release-testing-protocol/SKILL.md` | 134 | P-97 |
   | `sc-release-testing-protocol/SKILL.md` | 157 | P-100 |
   | `sc-swarm-wizard-protocol/refs/run-monitor-summarize.md` | 104 | P-106 |
   | `sc-troubleshoot-protocol/refs/report-template.md` | 35 | P-128 |
   | `sc-troubleshoot-protocol/refs/report-template.md` | 219 | P-110 |

6. **Update `t4-claims.md`.** Replace the rows of every sentence changed in step 3, add rows for P-126 to P-128, and change its title to "P-73 to P-128".

7. **Check before the review, and fix any failure.**
   - Every inventory row with two or more ways on is quoted or pointed to in its entry.
   - Search the entries again with the pattern of step 2. Each remaining count or list of lines has inventory rows that add up to it.
   - `grep -n "three messages\|has one of them\|two calling skills" docs/designs/decide-call-sites.md` prints nothing.
   - Every quotation is found in its cited file at its cited line.
   - There are 128 ids, none repeated, each with seven field lines. The ids in each coverage row equal the ids on that folder's ledger rows.
   - The file holds no em dash, no en dash and not the banned phrase.
   - `git status --short -- src/superclaude plugins .claude` prints nothing.

**Smaller option:** skip P-126 to P-128 and their rows. The blocker does not need them, but the list would then leave out stops of the same form as P-116, P-120 and P-88.

**Not checked:** I ran no commands, so `git apply` is untested. I read in full the main files behind the grouped entries. For a few single-quote entries (P-14, P-75, P-81, P-84 and P-85) I saw only search output or parts of the source. One borderline line is left without a row: `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:121`, a halt that names an option and also prints a command. A strict reviewer could ask for a disposition there.
differs-by: Every entry that groups or counts messages is rebuilt from a written inventory of all messages on its cited lines (source to text), and the text then gives no total. Earlier attempts wrote the entry first and checked only that each quote exists in the source (text to source), which cannot show a missing message.
