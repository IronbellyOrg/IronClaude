model: claude-opus-5-6 family: claude rung: top launch: opus
family-fallback: GPT spawn path: none verified, launched on opus
outcome: ready

Both reviews marked all six criteria met. The blockers were false statements in the delivered text and the ledger. Citations to `review-1.md`, `review-2.md` and `attempt-2.diff` mean the T4 retry folder. Paths starting `src/` are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-919/`.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Not missed (`review-2.md:5`). | None. Keep the read records and do not run the helpers again. |
| T4.AC2 | Met in wording (`review-2.md:6`), but line 91 got a reason copied from its neighbours (`review-2.md:11`). That line gives the owner two ways on (`src/superclaude/skills/sc-release-protocol/SKILL.md:91`). | Give each line its own disposition (step 3). Line 91 becomes P-119. |
| T4.AC3 | Met in wording (`review-2.md:7`), but the release-prep row is false in substance (`attempt-2.diff:128`, `review-2.md:13`). The stop prints two ways on (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:94`). The sweep and validate-tests rows have the same weakness (`attempt-2.diff:134`, `attempt-2.diff:137`), against `src/superclaude/skills/sc-sweep-protocol/SKILL.md:66` and `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:437`. | Replace five folder rows and two command rows (step 4). No folder of this task then says "never asks". |
| T4.AC4 | Not missed (`review-2.md:8`). | Add P-113 to P-122, each quoting its cited line (steps 5 and 6). |
| T4.AC5 | Not missed (`review-2.md:9`). | Every new entry has all fields. The ids continue after P-112 (`attempt-2.diff:561`). |
| T4.AC6 | Not missed (`review-2.md:10`). | None. Edit only the delivery file and the evidence files. |

differs-by: One written test is applied to every line of the five folders that were marked, or nearly marked, as never asking, and a doubtful line becomes an entry. Earlier attempts started from the helpers' "none" or a search hit, and then defended "never asks" with a general sentence.

steps:

1. **Restore attempt 2.** After the revert, run `git apply --check` and then `git apply` on `attempt-2.diff` from the repository root. If the check fails, copy its added lines by hand. This keeps the three fixes that `review-2.md:2-4` marks resolved. Keep P-73 to P-112 as they are.

2. **Delete the paragraph at `attempt-2.diff:140`** ("In the three release skills ..."), both sentences, and put nothing in its place. The definition near the top of the list already leaves out "a notice that only reports waiting". Never write a sentence in the list that says what the ledger covers.

3. **Correct the ledger through `t4-dispositions.tsv`.**
   - The test: a line is an asking place when it puts a question, says that the person decides, or names two or more ways on for the person. In doubt, make it an entry.
   - I applied the test to the text of the three release skills, the sweep skill and the validate-tests skill. Open each line below yourself before you write its row.
   - Edit the existing rows in place, so the false reason does not survive there. Add new rows with a fourth column `executor read 3`. Then run `uv run python <artifacts>/set-dispositions.py <artifacts> <artifacts>/t4-dispositions.tsv`.

   | File | Line | Disposition |
   |---|---|---|
   | `src/superclaude/commands/release-prep.md` | 52 | P-114 |
   | `src/superclaude/commands/release-prep.md` | 68 | P-113 |
   | `src/superclaude/commands/sweep.md` | 20 | P-115 |
   | `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` | 54, 114 | P-113 |
   | same file | 64, 94 | P-114 |
   | same file | 68 | P-116 |
   | same file | 67 | ruled out: says that the owner merges the one pull request by hand; one act, no choice |
   | same file | 92 | ruled out: one way on, fix what the report names and run again |
   | same file | 93 | ruled out: one way on, discard the change and run again; the bracket only says how for a changed and for a new file |
   | same file | 107 | ruled out: a line of the Will Do list that repeats the hand merge of row 67 |
   | `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md` | 37, 57 | P-117 |
   | same file | 69 | P-118 |
   | `src/superclaude/skills/sc-release-protocol/SKILL.md` | 30 | ruled out: a notice that only reports waiting (the release pull request waits for an approval or a merge) |
   | same file | 32 | ruled out: a notice that only reports waiting (the merge-back waits for an approval or a merge) |
   | same file | 45 | P-112 (unchanged) |
   | same file | 47 | ruled out: says only that the pull request waits, and starts the wait of row 30 or 32 |
   | same file | 50 | ruled out: names one repair, a revert pull request |
   | same file | 91 | P-119 |
   | same file | 93 | ruled out: after a refused merge it reports that the pull request waits for the owner's merge by hand; one way on |
   | same file | 110 | ruled out: a line of the Will Do list that repeats the waits of rows 30 and 32 |
   | `src/superclaude/skills/sc-release-protocol/scripts/release.sh` | 642 | P-120 |
   | `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md` | 50 | ruled out: passes on the refusal words of release prep; the stops of that skill are the rows of its own folder |
   | same file | 52 | ruled out: a background wait for the merge of the prep pull request; it forwards one line and asks nothing |
   | same file | 60 | P-121 (was P-18; row 79 keeps P-18) |
   | same file | 73 | ruled out: tells the person to get one named request merged and waits; one way on |
   | same file | 79 | P-18 (unchanged) |
   | `src/superclaude/skills/sc-sweep-protocol/SKILL.md` | 66 | P-115 |
   | `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md` | 437, 456 | P-122 |

4. **Replace these table rows.**
   - `## Coverage: skill folders`:
     - `sc-release-pipeline-protocol`: P-18, P-121
     - `sc-release-prep-protocol`: P-113, P-114, P-116, P-117, P-118
     - `sc-release-protocol`: P-112, P-119, P-120
     - `sc-sweep-protocol`: P-115
     - `sc-validate-tests-protocol`: P-122
   - `## Coverage: command files`, second column only:
     - `release-prep.md`: P-113, P-114
     - `sweep.md`: P-115
   - The two command rows must change because those files hold the same stops (`src/superclaude/commands/release-prep.md:52`, `src/superclaude/commands/sweep.md:20`).

5. **Add these three entries at the end of `## Asking places in command files`, after P-34.** They go there because that section enters a stop shared by a command and its skill.

   ```
   ### P-113: which version to prepare

   - Command: `/sc:release-prep`, which prepares a release.
   - File and step: `src/superclaude/commands/release-prep.md`, "Boundaries", line 68. The skill holds the same stop at `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, line 54.
   - What is asked: for a run with no version, the skill is to "say which version the script picked and why, in the script's words, and say that running this command again with that version starts prep (the owner may type a different version above the newest release tag)" (skill line 54). It puts no question.
   - Kind of answer: a choice between stated options (the proposed version or another one).
   - Gain: small. The script already gives its reasons for the version.
   - Cost: one model run on a choice that a fixed rule has already made.
   - Decide setting: the quick mode of issue 1140, if any.

   ### P-114: repair the documentation commit by hand or run release prep again

   - Command: `/sc:release-prep`.
   - File and step: `src/superclaude/commands/release-prep.md`, "Outputs", line 52. The skill holds the same stop at `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, line 94.
   - What is asked: on the stop `E-DOCS-COMMIT` (the commit of the updated documents failed) the printed next step is: "fix what the hook names and commit them with the title `docs(release): sync the docs of X.Y.Z`, or run `/sc:release-prep X.Y.Z` again" (line 52). It puts no question.
   - Kind of answer: a choice between stated options.
   - Gain: small. Decide could read what the hook (a check that runs before a commit) printed.
   - Cost: one model run on a stop that names its own two ways on.
   - Decide setting: the quick mode of issue 1140, if any.

   ### P-115: what to close or remove after a sweep

   - Command: `/sc:sweep`, a read-only report on running sessions and working copies.
   - File and step: `src/superclaude/commands/sweep.md`, the opening section (its heading starts "/sc:sweep"), line 20. The skill holds the same stop at `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, line 66.
   - What is asked: "The report also states, as facts to review, `Safe to close`, `Removable` and `Next inspection` (what to read next); these are observations, not advice, and the coordinator or person decides." (line 20). The skill's own reply holds only the counts and the path of the report (skill line 57).
   - Kind of answer: something only the owner may settle.
   - Gain: Decide could weigh the listed facts for each session.
   - Cost: the skill adds no advice by rule (skill line 61), so a call here needs that rule changed.
   - Decide setting: the basic setting, as advice only.
   ```

   Add three rows to the shared-stop table of `## Asking places in skills`:
   - P-113: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, "Waves", line 54 (also line 114).
   - P-114: the same file, "Error handling", line 94 (also line 64).
   - P-115: `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, "Boundaries", line 66.

6. **Add these seven entries after P-112.**

   ```
   ### P-116: when to make a held draft pull request ready

   - Command: `/sc:release-prep` (see entry P-113).
   - File and step: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, "Waves", line 68.
   - What is asked: for a pull request that is still a held draft the skill is to say: "the owner decides when to make it ready for review and merges it by hand" (line 68). The conditions are in line 68 and are not repeated here.
   - Kind of answer: something only the owner may settle.
   - Gain: Decide could read why the draft is held.
   - Cost: making it ready is an outward action that stays with the person.
   - Decide setting: the basic setting, as advice only.

   ### P-117: another version when the chosen one cannot be used

   - Command: `/sc:release-prep`.
   - File and step: `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, "`tag_absent`", line 57 (also "`version_format`", line 37).
   - What is asked: when the check of the release tag fails, "The next sentence tells the owner to type the next version, or to fix the remote and run again." (line 57). When the check of the version number fails, it "tells the owner to type a higher version" (line 37).
   - Kind of answer: a choice between stated options.
   - Gain: small. The failed check says what is wrong.
   - Cost: one model run on a stop that names its own ways on.
   - Decide setting: the quick mode of issue 1140, if any.

   ### P-118: a staged file that does not belong to the release preparation

   - Command: `/sc:release-prep`.
   - File and step: `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, "`scope`", line 69.
   - What is asked: the run stops "naming the path; the owner decides what to do with it" (line 69). Which paths are allowed is in the same line and is not repeated here.
   - Kind of answer: something only the owner may settle.
   - Gain: Decide could say where the file comes from.
   - Cost: the file may be the person's own work, so the answer can only be advice.
   - Decide setting: the basic setting, as advice only.

   ### P-119: another working copy holds the branch that the release needs

   - Command: `/sc:release` (see entry P-112).
   - File and step: `src/superclaude/skills/sc-release-protocol/SKILL.md`, "Failed reads", line 91.
   - What is asked: on `branch_checked_out_elsewhere` "the owner moves it off the branch (switch the project folder to another branch, or remove a checkout someone else made)" (line 91). It puts no question.
   - Kind of answer: a choice between stated options.
   - Gain: Decide could look at what the other working copy holds.
   - Cost: removing a working copy can lose work, so the act stays with the person.
   - Decide setting: the basic setting, as advice only.

   ### P-120: local commits that the published branch lacks

   - Command: `/sc:release`.
   - File and step: `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, function `cmd_open`, line 642.
   - What is asked: this is a message printed by a script. It says that the local branch holds commits the published one lacks, and: "push or move them by hand, this script never resets it" (line 642). It puts no question.
   - Kind of answer: a choice between stated options (push or move).
   - Gain: Decide could read the commits and say where they belong.
   - Cost: a push is an outward action that stays with the person.
   - Decide setting: the basic setting, as advice only.

   ### P-121: the test mode asked for differs from the mode of the open candidate

   - Command: `/sc:release-pipeline`, which runs release prep, testing and release in one session.
   - File and step: `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`, "Testing and release", line 60.
   - What is asked: when the two modes differ, the run is to "stop before testing, name both modes and the reason, and never run the other mode" (line 60). How each mode is found is in the same line and is not repeated here. It puts no question.
   - Kind of answer: a choice between stated options (fast or full).
   - Gain: small. The message already gives the reason.
   - Cost: one model run before the tests start.
   - Decide setting: the quick mode of issue 1140, if any.

   ### P-122: what to change after failed classification tests

   - Command: `/sc:validate-tests`, which checks how `/sc:task` picks its level of checking.
   - File and step: `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, "Integration with /sc:task", line 437 (also lines 436, 438 and 456).
   - What is asked: for a run with failures the text names what to do next, among it "Update tier-keywords.yaml or classification logic" (line 437). The skill will not "Update configuration without user approval" (line 456). It puts no question.
   - Kind of answer: a choice between stated options.
   - Gain: Decide could weigh the two places to change against the failed tests.
   - Cost: one model run per failed test run.
   - Decide setting: the basic setting.
   ```

7. **Update `t4-claims.md`** with one row per sentence of P-113 to P-122, and change its title to end at P-122.

8. **Check before review, and fix any failure.**
   - Every quotation in the ten new entries is found in its cited line.
   - No row for the 19 folders of this task holds "never asks the user anything".
   - The list no longer holds the words "The places ledger rules out".
   - For each of the 19 folders and the two command files, the ids in the coverage row equal the ids on its ledger rows. The one exception is an id that the shared-stop table explains.
   - Ids P-1 to P-122 each head exactly one entry, and each new entry has all its fields.
   - The list holds no em dash, no en dash and no "No answer needed".
   - `git status --short -- src/superclaude plugins .claude` prints nothing.

9. **Know the limits.** I ran no commands and did not test `git apply`. I did not look for further two-way stop messages in the other 14 folders. Their rows already name entries, so a missed place there makes no row false, and the list already says it can miss a place. The main risk is that a reviewer finds P-115, P-121 or P-122 too weak to count; each quotes its line and claims nothing beyond it.
