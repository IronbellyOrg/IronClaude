model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT spawn path is verified on this install (refs/retry.md, Model ladder)

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Marked met in the last review (PKG/artifacts/retries/T2/review-2.md:20). It must be earned again because the record is moved away at the revert. The plan wants the estimate written first and the run after it (PKG/TASK-WF-issue1793Deliver-20261226-010113.md:85-87), and a new record about the old run cannot show that. | Write a new record with the estimate and the reviewer-model note, then start a new run. Fill in the command, output folder, header lines, counts and the Critical and High list (or "none") from the new run's files. |
| T2.AC2 | The record said its list named every place where the run left the text, and five places were missing (PKG/artifacts/retries/T2/review-2.md:46). The parent confirmed that sentence as a false claim added by the fix pass (PKG/artifacts/retries/T2/review-2.md:57). The run itself also broke the skill's order: findings saved before the next chunk is read (ROOT/.claude/skills/sc-auggie-review-protocol/SKILL.md:244), log opened in Wave 0 (ROOT/.claude/skills/sc-auggie-review-protocol/SKILL.md:135), no content read from the checkout (ROOT/.claude/skills/sc-auggie-review-protocol/SKILL.md:242), every cited line read (ROOT/.claude/skills/sc-auggie-review-protocol/SKILL.md:281). The plan says the session "follows those texts only" (PKG/TASK-WF-issue1793Deliver-20261226-010113.md:30). | Run the review again, wave by wave, with the skill text open and a step table checked before each next wave. Take the empty `git status` output, the four sha256 values and the two marker lines fresh, just before the run. Build the statement about following the texts from the session log, and claim no completeness. |
| T2.AC3 | Marked met in the last review (PKG/artifacts/retries/T2/review-2.md:22). A new run has new reviewer conversations, so the old proof does not carry over. | Pass `model: sonnet` on every reviewer start. Read the served model from each new saved conversation and record it with the path. |
| T2.AC4 | Marked met in the last review (PKG/artifacts/retries/T2/review-2.md:23). The new run needs its own proof. The skill's closing block has no `pr_review_url` field (ROOT/.claude/skills/sc-auggie-review-protocol/SKILL.md:432-440); that field belongs to the output contract (ROOT/.claude/skills/sc-auggie-review-protocol/SKILL.md:61). | Return the nine-field output contract at the end of Wave 4 with `pr_review_url` empty, and copy it word for word into the record. |

differs-by: Attempts 1 and 2 both described the single run of 01:56 after the fact, from memory. This attempt replaces that run with a new one, checked step by step against the open skill text, and takes its record from the session log.

steps:
1. Keep the old output and evidence folders. From here until the record is finished, do not open, search or list anything in an earlier `pr-1723-*` folder under ROOT/.dev/reviews/ or ROOT/.dev/evidence/. Give every search an exact path so that it cannot reach them.
2. Read both project copies in full with the Read tool. Write PKG/artifacts/t2-step-table.md with one row per instruction of Waves 0 to 4 that applies to a pull request at `--depth deep`: skill line, the instruction in a few words, proof (empty), time (empty). Include the exit criteria, the command rules (lines 80-84) and the fixed text forms.
3. Create PKG/artifacts/t2-before-run.md with the estimate and the note that the figure was measured with an Opus reviewer. Then add the output of `git status --short -- src tests` (must be empty), the four sha256 values compared with Task 1, and marker lines 79 and 200 as read from the files now.
4. Start `/sc:auggie-review 1723 --depth deep --revagent sonnet --no-post-pr --no-remediation-offer`. Before each wave, and after any context compaction, read that wave's section of the project skill again. At the end of each wave, fill in the proof column. A missed step is done before the next wave starts, and its lateness is noted in the table at once.
5. Wave 0: get the start time with `printf '%(%s)T\n' -1`, because `duration_sec` needs it. Create both folders. Write `audit.log` with the TARGET block and the evidence folder path before any collection. Each later update of `audit.log` rewrites the whole file with the Write tool (line 83), at the end of each wave and after each pass.
6. Wave 1, in the skill's order:
   - Save the diff, write the three commit ids to `audit.log`, take the file list, and read the pull request head again.
   - Count the size, decide the chunks, make the numbered copies, and run the name search with its one size retry if needed.
   - Do the codegraph check once, then run the impact step in full, even though its result is ignored when the checkout is not the reviewed commit (line 207).
   - Write `inputs/files.txt` and `inputs/metadata.json` now (line 209), not after the report.
7. Wave 2, lead passes:
   - Load `refs/auggie-prompts.md` only now.
   - Find each file's start in `diff.patch` with Grep on `^diff --git`, then Read only the current chunk's line range.
   - Until `findings-01.json` is saved, do not read or search the diff part or numbered copy of any file in a later chunk. Answer questions about those files from `name-search.txt`, or leave them for the later pass.
   - For a file outside the diff, append its numbered copy with the copy block first, then read the copy. Never read it from the checkout and never show it with `git show`.
   - Log each search with its query, branch and result count when it is made.
8. Wave 2, second reviewer: start the reviewer runs only after every lead findings file is saved. Give each brief all the inputs of lines 245-257 and no lead finding. Save each reply with the Write tool.
9. Wave 3:
   - Load `refs/severity-rubric.md` only now, then read every findings file.
   - After all findings files exist, make a new Read of the cited lines in the numbered copy for every finding, the lead's and the reviewer's. Write its `GROUND` line only after that Read; an earlier read does not count.
   - Write the report, then the log lines in the six forms of lines 390-395.
   - Update the manifest hash in `metadata.json` if copies were appended after Wave 1.
   - Run the secrets check on every output file and on `audit.log` by its own path.
   - End `audit.log` with the SUMMARY block in exactly the form of lines 433-439, `review_passes` and `duration_sec` included.
10. Wave 4: load `refs/remediation-handoff.md`, post nothing, make no offer, show the counts and the report path, and return the nine-field output contract.
11. After the run, list the run's tool calls with their times from this session's saved conversation file. Fill the time column of the step table from that list, not from memory. Compare each row with the skill line, checking first the five places of PKG/artifacts/retries/T2/review-2.md:46.
12. Fill in the rest of the record from the files on disk: folder, status, header lines word for word, counts, dropped findings, Critical and High list, cited-line result, reviewer model with conversation paths, and the output contract. Recount every number from the findings files and the `MERGE` lines.
13. In the record, say only this about following the texts: the run took its instructions from the two project copies; the step table shows where and when each step was done; and the departures listed are those the comparison with the session log found, which is not proof that there are no others. List each one with its skill line and time. Do not write "every", "only" or "none" about departures.
14. State in the record that the same session led the 2026-12-25 review and the 01:56 run of this pull request, wrote their findings, and saw the reviews of this task. The lead's passes are therefore not independent of them, although no earlier output was opened during this run. Name the 01:56 folder as a replaced run whose results are not used.
15. Check each acceptance criterion against the finished record, and run `git status --short -- src tests` once more; it must print nothing. If a criterion cannot be met, stop and report to the coordinator (PKG/TASK-WF-issue1793Deliver-20261226-010113.md:37).
