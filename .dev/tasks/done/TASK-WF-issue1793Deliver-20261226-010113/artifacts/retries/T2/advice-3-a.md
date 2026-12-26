model: claude-opus-5-6 family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | The last review marks it met (PKG/artifacts/retries/T2/review-2.md:20). The record is removed at the revert, though, and the estimate has to come before the run it belongs to (PKG/TASK-WF-issue1793Deliver-20261226-010113.md:85, PKG/TASK-WF-issue1793Deliver-20261226-010113.md:92). | Write a new estimate before a new run. Fill in the rest from the new run's files only. |
| T2.AC2 | The run did steps late or out of place, and the record then said its list named every such place (PKG/artifacts/retries/T2/review-2.md:27). The texts fix those places: the log opens in the first stage (ROOT/.claude/skills/sc-auggie-review-protocol/SKILL.md:135), one chunk is saved before the next is read (ROOT/.claude/skills/sc-auggie-review-protocol/SKILL.md:244), file content comes from numbered copies only (ROOT/.claude/skills/sc-auggie-review-protocol/SKILL.md:242), and every cited line is read again (ROOT/.claude/skills/sc-auggie-review-protocol/SKILL.md:281). The rule is that the run follows those texts only (PKG/TASK-WF-issue1793Deliver-20261226-010113.md:30). A better list cannot change the order of a finished run. | Run the review again in new folders, with the matching part of the project skill opened just before each stage. Compare the session log with the text before writing the result. Make no claim that a list is complete. |
| T2.AC3 | Not missed in the last review (PKG/artifacts/retries/T2/review-2.md:22). That evidence belongs to the old run. | Start every second reviewer, including any repeat, with `model: sonnet`. Read the served model from the new saved conversations. |
| T2.AC4 | Not missed in the last review (PKG/artifacts/retries/T2/review-2.md:23). That evidence belongs to the old run. | Run no posting command. Copy the new run's returned output contract into the record, with its empty `pr_review_url`. |

differs-by: The old run is dropped as evidence and the review is run again from the start, stage by stage with the project text open. Both earlier attempts kept the first run and changed only its record, its log and one late step.

steps:
1. **Leave the old output alone.** Do not open, search or reuse these during the run: `.dev/reviews/pr-1723-20261225130930/`, `.dev/reviews/pr-1723-20261226015603/`, the evidence folder of the second one, or anything under `PKG/artifacts/retries/`. Do not run a folder-wide search over `.dev/reviews/` or `.dev/evidence/`.

2. **Create a new `PKG/artifacts/t2-before-run.md` before the run.** It holds:
   - the time and the estimate from plan line 85, with the note on the reviewer model;
   - the output of `git status --short -- src tests`;
   - the four sha256 values, compared with `PKG/artifacts/t1-frozen-behaviours.md`;
   - the two marker lines, copied from the live project files with their line numbers.

3. **Start the review.**
   - Use the exact command of plan line 87 and make the Skill call that the command file requires at its lines 72-73.
   - Then Read both project copies in full. Take no step that only the installed copy has.
   - Before each wave, Read that wave's section of the project skill again. Do the same after any context compaction, before the next action.
   - Load each `refs/` file from the project copy, at the wave that names it.

4. **Use only permitted shell commands during the run.** They are the ones on the skill's `allowed-tools` line (line 4).
   - For times use `printf '%(%Y%m%d%H%M%S)T\n' -1`, and `printf '%(%s)T\n' -1` for the duration, not `date`.
   - For the hashes of the diff and the manifest use `git hash-object --stdin-paths`, not `sha256sum`.
   - Write every lead-written file with the Write tool. To add to `audit.log`, write the whole file again.

5. **Wave 0, in the order of the text.**
   - Check `--revagent` before the two environment checks.
   - Note the start time and create both folders.
   - Write `audit.log` with the TARGET block and the evidence path now, before any collection. Then print the "Wave 0 complete" line.

6. **Wave 1, steps 1 to 9 in order, all before any review reading.**
   - Write the commits, both file counts and the codegraph state to `audit.log` as they are found.
   - Make the numbered copies and the name search.
   - Run `sc:impact-protocol` with the arguments of skill line 203. Copy its `degraded` value as it stands, then record that its dependents are ignored if `checkout_is_reviewed` is `no`.
   - Save `inputs/files.txt` and `inputs/metadata.json` before leaving the wave.

7. **Wave 2, first chunk.**
   - Read only this chunk's part of `diff.patch` and its own numbered copies. If the chunks come out as before, do not Read or Grep the copies of `tests/estimate/test_record_time.py` and `tests/skills/test_worker_contract.py` yet. Questions about test coverage wait for the second chunk.
   - Search one named copy at a time, never the evidence folder.
   - For a file outside the diff, append its numbered copy first and then read that copy. Never read it from the checkout or directly from the commit.
   - Write `findings-01.json`. Only then open the second chunk, and write `findings-02.json` after it.
   - Log each search call on its own `SEARCH` line with its query, branch and result count.

8. **Wave 2, second reviewer.**
   - After both lead files exist, start one `auggie-reviewer` per chunk with `model: sonnet`.
   - Pass every input listed at skill lines 245-257, with `format_path` set to the project copy. Pass no lead finding and no mention of earlier runs.
   - Save each reply with the Write tool. Apply the rules for requested copies, invalid replies and questions as written.
   - Take the reviewers' search queries for the `SEARCH` lines from their saved conversations.

9. **Wave 3.**
   - Read the severity rubric, then all the findings files.
   - For every finding from either source, make a new Read of the cited lines in the numbered copy, then record its `GROUND` result. Earlier reads do not count.
   - Merge only findings that share a file and line. Put observations without a line under the architectural section, so that raw findings minus merges and drops equals the reported number.
   - Write `REVIEW.md`, then the full `audit.log`, then do the secrets check with Grep in file-names-only mode, giving `audit.log` by its own path.
   - Update the manifest hash in `metadata.json` if copies were appended.
   - End `audit.log` with the SUMMARY block in the exact shape of skill lines 432-440, including `review_passes` and `duration_sec`.

10. **Wave 4.** Read `refs/remediation-handoff.md`, because the wave requires it. Post nothing and make no offer. Show the counts and the report path, and return all nine output contract fields.

11. **Check the run against the session log before writing the result.**
    - Look up the times of these events: log opened, impact step, inputs saved, first read of the second chunk against the save of `findings-01.json`, each appended copy against its first read, reviewer starts against the save of `findings-02.json`, and one Read per `GROUND` line. Also check every shell command against skill line 4.
    - If a step was missed or done out of place, do not repair it afterwards. Drop that run, start again from step 2 in new folders, and name the dropped folder in the record.

12. **Finish the record from the new files.**
    - Add the command, folder, status, header lines word for word, counts, dropped number, the Critical and High list (or "none"), the cited-line result, the served model with both conversation paths, and the returned contract.
    - Add a short table of the order checks from step 11 with their times. Say that it shows what was checked and does not prove there is no other difference.
    - Do not write "every departure" or "followed in full".
    - Say plainly that the same session led the 2026-12-25 review and the dropped 2026-12-26 run and had seen their findings, so this lead pass is not independent. Only the second reviewers were fresh.

13. **Before handing over,** compare each number and quoted line in the record with its file once more, and confirm that `git status --short -- src tests` still prints nothing.
