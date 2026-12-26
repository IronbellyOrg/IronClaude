model: claude-opus-5-6 family: claude rung: top launch: opus
family-fallback: GPT spawn path: none verified, launched on opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T6.AC1 | Not missed. Both reviews mark it met (review-1.md:2, review-2.md:3). The block is at attempt-2.diff:679-690. | Append the same block again, word for word. |
| T6.AC2 | Both attempts let code guess which file a number belongs to. Attempt 1's rule never looked at 18 numbers (review-1.md:6). Attempt 2 replaced it with a longer rule: the file in force is the last one named before the number (attempt-2.diff:522-531, coded at attempt-2.diff:553-585). That rule cannot follow wording such as "guide lines", "the coordinator's file" or "the watch file", so at least 15 numbers were measured against the wrong, mostly longer, file (review-2.md:7-17). Its only completeness test counts numbers looked at (attempt-2.diff:590-593), so a wrong file still passes. | Remove the guessing code. A hand-read table names the file for every citation. The script only compares the table with the document and checks lengths. All other checks stay as they were. |
| T6.AC3 | Not missed (review-1.md:4, review-2.md:5). | None. Keep the text check at attempt-2.diff:664-667. |
| T6.AC4 | Not missed (review-1.md:5, review-2.md:6). | None. The new table goes in the package's `artifacts/` folder, so no new path appears outside `.dev/`. |

differs-by: no code decides which file a cited line number belongs to; a person-readable table, filled in by reading each sentence, records the file for every citation, and the script fails if the table and the document differ in any row.

steps:

1. **Append the ask block.** Copy attempt-2.diff:679-690 without the leading `+` signs to the end of `docs/designs/decide-call-sites.md`, after one blank line. Change nothing above it, so all document line numbers stay valid.

2. **List the citations.** With a throwaway script in a temp folder, print one row per match of `(?i)\blines? \d+(?:(?:, | and | to |-)\d+)*` in the document: document line number, tab, matched words. The numbers in all rows must total 627. This script must not suggest a file.

3. **Write the table `artifacts/t6-cited-lines.tsv`.**
   - It has three tab-separated columns: document line number, matched words exactly as printed, and full path of the file meant. Keep document order and one row per match, repeats included.
   - Start it with a `#` comment saying that column 3 was filled in by reading each sentence.
   - Fill column 3 by reading the sentence, never by a rule or a bulk default.

4. **Use this reading for the places where the file is not obvious.** I read each of these sentences. Confirm each one as you fill the row. "Own file" means the first path on the entry's "File and step" line.

   Before the entries:
   - "How this list was made", both numbered limits (32, 15, 28): `sc-decide-protocol/SKILL.md`.
   - "Decide today": 27 and 12 are `sc-coordinator-protocol/refs/watch.md`; 166 is `core/WORKER-CONTRACT.md`.

   Table "Where the skill holds the same stop":
   - P-12: 747 is `scripts/iterclick.py`.
   - P-13: 1707 is `scripts/iterplan.py`.
   - P-14: 105 is `data/error-codes.json`; 34 and 84 are `scripts/lib/closeout.py`.
   - P-18: 89, 95, 110 and 145 are the release-testing `SKILL.md`; 47 is `refs/run.md`; 434 and 590 are `scripts/record.sh`; 79 and 60 are the release-pipeline `SKILL.md`.

   Entries:
   - P-7: 163 is `core/HOW-WE-WORK.md`.
   - P-14: 50 and 57 are `commands/iteration-plan.md`; 25 to 27 are `scripts/lib/qa.py`.
   - P-29: 14 to 16 and 7 are `sc-issue-protocol/refs/chains.md`; 588 is the troubleshoot `SKILL.md`; 209 (both times) is the command file.
   - P-34: 7 is `core/RESEARCH_CONFIG.md`; 25 and 40 are `commands/research.md`.
   - P-35: 337 to 340 are `ccsession-tag/README.md`; all others are `session_keep.py`.
   - P-36: 2299 (both times) is the script `ccsession`; 433, 433 to 435, 461 to 473, 445 and 651 are `ccsession-tag/README.md`.
   - P-39: 476 is `SKILL.md`; 98 and 99 (both times) are `refs/remediation-handoff.md`.
   - P-40: 477 is `SKILL.md`; 109 to 112 are `refs/remediation-handoff.md`.
   - P-46: 37 and 35 are `sc-issue-protocol/templates/launch-prompt.md`; 8 (both times) and 3 are `sc-coordinator-protocol/refs/plan-approval.md`; 34 on the Cost line is `sc-coordinator-protocol/refs/watch.md`.
   - P-48: 17 (both times) and 13 are `templates/handoff.md`; 5 (both times) and 3 are `refs/closeout.md`.
   - P-56: 88 is `refs/stages.md`; 15 and 22 are the decide `SKILL.md`.
   - P-59: 90 is `scripts/vcs.py`; all others are `refs/commit-step.md`.
   - P-60: 247 and 254 are `sc-implement-protocol/refs/qa.md`; 28 is `launch-prompt.md`; 34 on the Cost line is `sc-coordinator-protocol/refs/watch.md`.
   - P-61: 35 is `sc-crash-recovery/refs/pipelines.md`; 86 is the own file.
   - P-62: 54 and 48 are `launch-prompt.md`; 347 and 353 are the pr-submit `SKILL.md`; 124 is `sc-workflow-protocol/refs/remediation.md`.
   - P-65: 98 is `refs/report-template.md`; all others are `SKILL.md`.
   - P-69: 563 to 566 are `README.md`; all others are `ccsession-orca`.
   - P-70: 2178 to 2190 and 2188 to 2190 are the script `ccsession`; all others are `retention.py`.
   - P-71: 9 is the own file; 71 (both times) is `refs/create.md`.
   - P-74: 39 is `SKILL.md`; 51 and 52 are `scripts/iterclick.py`.
   - P-81: 142 and 148 are `SKILL.md`; 53 and 64 are `refs/surface-enumeration.md`.
   - P-84: 35 is `SKILL.md`; 98 is `refs/delegation-vs-native-heuristics.md`; 97 is `refs/surface-enumeration.md`.
   - P-87: 1092 and 1178 are `SKILL.md`; 70 is `refs/deviation-taxonomy.md`; 69, 177 and 131 are `refs/remediation-handoff.md`.
   - P-88: 49 is `refs/report-template.md`; all others are the reflect `SKILL.md`.
   - P-94: 117 is `refs/adversarial-integration.md`; 228 is `SKILL.md`.
   - P-98: 491 is `scripts/common.sh`; 138 is `SKILL.md`.
   - P-100: 28 and 62 are `refs/promote.md`; 470 and 472 are `scripts/promote.sh`; 157 is `SKILL.md`.
   - P-102: 79, 84, 88 and 52 are `SKILL.md`; 33, 43, 58, 4 and 5 are `refs/interview.md`.
   - P-103: 52 is `SKILL.md`; all others are `refs/interview.md`.
   - P-104: 21, 22, 18 and 19 are `templates/summary.md`; 155 and 164 are `SKILL.md`; 91 is `refs/run-monitor-summarize.md`.
   - P-106: 104 is `refs/run-monitor-summarize.md`; 196 is `SKILL.md`.
   - P-108: 593 is `SKILL.md`; all others are `refs/remediation-handoff.md`.
   - P-110: 664 is `SKILL.md`; all others, including the last 219, are `refs/report-template.md`.
   - P-113: 91 (all three times) is `SKILL.md`; 642 is `scripts/release.sh`.
   - P-114: 52 is `commands/release-prep.md`; 94 and 64 are the release-prep `SKILL.md`.
   - P-118: 440, 442 and 443 are `SKILL.md`; 14 (both times) is `refs/conflict-intent.md`; all others, including both 91s, are `refs/conflict-mechanical.md`.
   - P-123: 20 is `commands/sweep.md`; 66 and 61 are the sweep `SKILL.md`.
   - P-125: 109 and 248 are `refs/conflict-mechanical.md`; 81 (both times) is `commands/pr-submit.md`.
   - P-129: 52 and 83 are `refs/state-machine.md`; 455 is `SKILL.md`.

   In every row not listed here, each number belongs to the path it directly follows or to the entry's only file. Read those too.

5. **Check the table by content before using it.** With a second throwaway script, print for each row the matched words, the file and the text of each cited source line. Read that beside the document's sentence and correct any row whose source text does not fit. This step catches a wrong file even when the number is in range.

6. **Write `artifacts/t6-checks.py`.** Copy attempt-2.diff:455-669 without the `+` signs, then make these changes only:
   - Delete the guessing code: the comment, `own`, `entry_fs`, `events`, `target` and the loop (attempt-2.diff:522-585), and the result lines that follow it (attempt-2.diff:586-593).
   - Keep the check that every cited path exists, as its own loop over all document lines. Keep the length helper (attempt-2.diff:515-519).
   - Add one function, `check_lines(doc_text, table_text)`. It extracts (document line, matched words) in order with the pattern from step 2 and compares that list with the table's first two columns. It returns every difference, every table path that is not a file, and every number below 1 or above its file's length. It never skips a row.
   - The check passes only when no cited path is missing and all three returned lists are empty. Print each problem on its own line.
   - In the result line, print cited paths, missing paths, numbers cited, numbers checked and numbers out of range. Say that the file of each number comes from `t6-cited-lines.tsv`, filled in by reading.
   - Print one line per file with its length and the highest number cited in it. Do not print every row, which keeps the log short.

7. **Add a small self-check to the script and log.** Use altered copies in memory, on the Cost line of entry P-46, where the watch file has 54 lines:
   - Change 34 to 55 in the document copy only. The function must report a difference from the table.
   - Change it in both the document and table copies. The function must report 55 as out of range for `watch.md`.
   - The script fails if either is not reported. This is the test that attempt 2 failed (review-2.md:18).

8. **Keep the "nothing changed" handling** and its printed explanation as at attempt-2.diff:652-662.

9. **Run it from the repository root** with `uv run --no-project python <script>`. Save the command, all output and the exit code to `artifacts/t6-checks.log`. If a number is out of range, first check its table row against the sentence. If the row is right, the document itself is wrong: stop and report it, because those entries belong to completed tasks.

10. **Confirm the end state.** The log ends with all checks passing and exit code 0, 627 numbers are cited and 627 checked, and `git status --short` shows only the delivery file outside `.dev/`.

Not checked: I ran nothing, because I have read-only tools. I read all the document's citations but opened only some of the source files they point to, so step 5 is needed. The remaining risk is a wrong row in the table; unlike a wrong rule, it is visible and can be corrected on its own.
