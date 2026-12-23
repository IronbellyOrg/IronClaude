model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT spawn path verified

outcome: ready

Both blocking findings hold up. The attempted code turns a missing found count into 0, and it labels any arm without a comparable total "not finished", including one whose records all finished but one reply was invalid.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T10.AC1 | The reviewer marked it met (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/review-2.md:8). The failure sits in the same case: the "Jev has no records" test checks only the blocker sentence (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:598-606). The recommendation reads `found or 0` (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:210-217), prints it (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:184) and can call an unmeasured arm closest (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:185-191). | Build every sentence and cell from one tally of how each pair ended (steps 2 to 6). Check the whole report, not only the blocker line, when Jev has no records (step 8). |
| T10.AC2 | Met (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/review-2.md:9), but the test uses only a complete run (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:649-653). The found count was therefore never checked with invalid or absent records. | Keep the "retrieval, not a count of correct classifications" sentence. Run the same assertion over every mix in step 8. |
| T10.AC3 | Met (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/review-2.md:10). `verify` compares the report with a fresh rendering by the same function (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:461), so a false sentence always agrees with itself. The mixes must be tested on the renderer. | Keep the attempted `verify` and its fault tests. Key scanned files by relative path, not bare name (step 7). |
| T10.AC4 | Met and never a cause of failure (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/review-2.md:11). `verify` takes its id from the freeze file (.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:448). | No change in behaviour. Register both commands without any id argument or environment lookup. |

differs-by: One tally built from each pair's own status (ok, invalid, unfinished, missing, plus the blocked list) is the only thing that decides what the report may say was measured. Earlier attempts let each sentence infer that from summed fields such as `found`, `finished`, `calls` and `totals`.

steps:

1. **`score.py`, three small edits.**
   - `retention()` lists each lost entry as `{"new", "target"}`.
   - `pair_row()` gains `"kept"`, that pair's own union outcome from the last attempt, or None.
   - `found` in `measured_row()` is None when no final attempt has status `ok`. Today a set whose replies were all invalid gives 0.

2. **`run.py`, shared helpers.** Add the titles, `_num`, `_table` and these:
   - `tally(rows)` reads only `per_pair`. It returns `pairs`, `ok`, `invalid`, `missing`, `unfinished` (infra plus unavailable), `found` (over ok pairs only) and `input` (sum over ok and invalid pairs, None when there are none).
   - `gap_words(t)` lists the non-zero gaps, for example "invalid reply 1, unfinished 2, missing 3".
   - `lost(results, arm, sets)` gives the pairs the current check found and this arm has an ok record for but did not find.
   - `found_words(t, blocked)`:
     - no pairs: "no pairs"
     - no ok pair: "not measured (blocked by its probe)" or "not measured (<gap words>)"
     - all ok: "found X of N"
     - otherwise: "found X of the K pairs with a result (<gap words>)"
   - `cost_words(t, total, base_total)`:
     - all ok: tokens, plus "about P% of the current check" when the baseline total exists and is not 0
     - all finished, some invalid: tokens, "including pairs that ended in an invalid reply", no percentage
     - some finished: tokens "over the K finished records, not comparable"
     - none finished: "input tokens not measured"

3. **Blockers**, over the three deciding sets, checked in this order:
   - In `blocked`: "was blocked by its probe".
   - In `not_run`: "did not run".
   - Any unfinished or missing pair: name each set with its gap words.
   - Invalid replies alone are not a blocker. They appear in the tables and the recommendation.
   - Keep the ending "so the four-arm comparison is not complete."

4. **Set tables.**
   - Define the terms once: a pair has a result when its record is ok; an invalid reply is finished but is neither found nor missed.
   - Outcome table: `found_words`, a "Pairs without a result" column, missed pairs, and the verdict with its reason ("missed a target the current check found", "pairs without a result", or both).
   - Ruling kinds: head the table "pairs with a result". Print "not measured" when no pair is ok, and "not judged" for word ranking and Jev at 10,000.
   - Tokens and time: add a "Finished records" column. Print "not measured" when none finished. Print "no model call" only for finished word-ranking rows at 10,000.
   - Failures: print "not measured" for retries and attempts when the arm has no record on the set. For failed attempts, sum fresh, cache-write, cache-read and Jev input, headed "input tokens reported, cache included".
   - Per pair: use fixed words for each status, "blocked" for a blocked arm, and `kept` for word ranking at 10,000.

5. **Rest of the report.** Keep the attempted section order and the neutral background sentence, with these changes:
   - Headline: "<arm> ranks first among the arms that passed". Add "but did not use fewer input tokens than the current check" when that is so. Without a winner: "No arm is shown to replace the current check."
   - Retention: "not measured" when `measured` is 0, otherwise "K of M pairs measured".
   - Panel seats: head the count "Pairs with a result". Print one "not measured" sentence instead of an empty table.
   - Projection: print the panel sentence only when panel rows exist, and label flagged and judges "per seat".
   - Limitations: take pair counts from `results["pairs"]`. Say "The runner asks panel seats one after another".

6. **Recommendation**, one shape for every outcome: the answer, one line per arm (current check first) from `found_words`, `cost_words` and the `lost` count, the next experiment, then "Deploy nothing on this result".
   - **A set is unusable:** say no arm can be chosen yet and give each set's real reason.
     - No pairs: label more, then make a new freeze.
     - Unfinished or missing: rerun `measure`.
     - Invalid: a rerun does not ask again, so a new freeze is needed.
     - All ok but nothing found: that set cannot judge anything.
   - **Winner:** give found counts, tokens and time against the current check. If it did not use fewer tokens, say it is no saving and keep the current check.
   - **No winner:** keep the current check. Choose the closest only among arms whose every deciding pair is ok, by fewest `lost`, then tokens, then time, and say that is the order.
   - **No such arm:** say none can be named closest. Point to Blockers if there are any (a blocked arm needs a passing probe and a new freeze). Otherwise the next step is finding out why the replies were refused.

7. **`verify`.** Keep the attempted checks: freeze hashes without the installed copies, rescore and compare, re-render and compare, missing and unfinished records (blocked arms excused), measured and projected kept apart, the secret scan, and the ten-word issue-text scan over all files including code. Use the path relative to `research/` as the key and in messages. Print names only, never matched text.

8. **Tests.** Bring back the attempted tests, adjusted to the new wording. Then add:
   - A parametrized test that puts Jev in each state: no records, blocked, all infra, all invalid, one invalid, one unavailable, one missing. For each, assert:
     - Jev's recommendation line has the hand-counted figures.
     - "found 0" never appears when nothing was measured.
     - "unfinished" is absent from that line for the invalid cases.
     - "did not run" appears only for no records.
     - Jev is never named closest while it has a gap.
     - The T10.AC2 assertion holds.
   - Only the current check has records: all three candidates read "not measured" and none is named closest.
   - One test per unusable reason in step 6, including an empty hold-out.
   - An arm that finds more in total but loses more of the current check's targets is not named closest.
   - A winner that uses more tokens than the current check is not called a saving.
   - Two files with one name in different folders, with issue text in the first: `verify` names it.

9. **Checks.** Run the test file, then `ruff check` and `ruff format --check` on the three files. Also call `body_copies` once on the real research folder. It is offline and returns file names only, and it should return none.

**Other sentences and cells in the attempt that can be false**

- "did not run" for an arm that ran but has only infra or unavailable records: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:156-157 (step 3).
- "X of 14" counts invalid, unfinished and missing pairs as if they were misses, and gives "0 of 14" when every reply was invalid: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:69-71 (steps 1, 4).
- "none recorded" under Missed for an arm with no results: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:73-74 (step 4).
- A bare "fail" for an arm that was blocked or never ran: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:75-77 (step 4).
- Ruling kinds shown as 0 when nothing was judged: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:87 (step 4).
- "no model call" for an arm that is simply missing: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:36-37 and .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:98-99 (step 4).
- Failed-attempt "input tokens" shows fresh input only and leaves out cache and Jev input: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:120-129 (step 4).
- "came closest" ranks by total found, not by the current check's targets that were lost: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:185-191 (step 6).
- "Finish those runs" when the hold-out is empty, the current check found nothing, or its reply was invalid: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:202-208 (step 6).
- "cheapest arm that passed" on a token tie decided by time, or when it costs more than the current check: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:270-274 (step 5).
- Retention "0 of 0" with "none" lost when nothing was measured: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:316-318 (step 5).
- Seat "Finished records" leaves out invalid ones, and the table is empty when no pair has a result: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:325-334 (step 5).
- "Panel seats ran one after another" when the panel never ran: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:259-260 (step 5).
- "The panel row is" when there are no panel rows, and a judge count that is per seat beside tokens for all seats: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:341-350 (step 5).
- The quoted panel command leaves out `--env gateway`, which `probe` passes: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:375-376 (add it in step 5).
- The issue-text scan keys files by bare name, so one of two same-named files is never checked: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:432-435 (step 7).

I read the code and evidence only; I ran no tests and did not run the issue-text scan on the real data. The main risk is the `found` edit in `score.py`, which changes Task 9's output for sets whose replies were all invalid, so rerun the Task 9 tests with it.
