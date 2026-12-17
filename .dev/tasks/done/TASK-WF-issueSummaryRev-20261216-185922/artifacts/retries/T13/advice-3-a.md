model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T13.AC1 | Attempt 2 met this: all 48 rows are there, each note once, and the header holds (/home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/retries/T13/review-2.md:2). The earlier finding that the row overstated its claim is resolved (review-2.md:5). The risk is that fixing the path problem undoes that fix. The row has to keep the split the reviewer accepted: the ledger marks the untracked issue 1384 files "local-only" in three places (/home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md:3, :41, :42), and two plain mentions of the builder's progress notes carry no such mark (findings-ledger-snapshot.md:24, :28). | Reuse the attempt-2 file. Change only the wording of the row about the untracked review, accuracy-check and progress files. Keep its two halves: closed by Task 8 for the three marked places, not closed for the two unmarked mentions in rows R-11 and R-15. Keep the evidence as "release-testing ledger lines 3, 41 and 42 (marked); lines 24 and 28 (not marked)". |
| T13.AC2 | The repair for the earlier finding wrote the issue 1384 folder path and the bare progress file name inside backticks. The path check then listed both as not tracked (review-2.md:6). Every other cited path passed (review-2.md:3). The repair was graded only on the claim it fixed, and the path check was not rerun on the result. | In that row, write "the untracked issue 1384 record files" and "the builder's progress notes" in plain words: no backticks, no slash-separated path, no file name ending in .md. Then regenerate the path log and refuse to hand off while it shows a not-tracked line for either of them. |
| T13.AC3 | Attempt 2 met this (review-2.md:4). The seven appended "Reader check 2026-12-16 (issue 1416)" sentences are at /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/retries/T13/attempt-2.diff:10, :14, :17, :20, :23, :33 and :34. Each one ends "Status stays FIXED" or "Status stays OWNER-GATED", and the status column is unchanged. Nothing was missed here. The only risk is losing these lines in the revert. | Re-apply attempt-2.diff byte for byte, then confirm only the seven rows changed. |

differs-by: The untracked issue 1384 record files and the builder's progress notes are named only in plain words, with no path form or file name at all. The split between marked and unmarked mentions is still pinned by citing line numbers of the tracked release-testing ledger only. Hand-off is also gated on a search of the whole file for those strings, not only on the backticked list the path check reads.

steps:
1. Check that the release-prep ledger is back at its task-start state: `git diff --quiet -- .dev/tasks/done/TASK-WF-fixEveryFindingO-20261215-055052/artifacts/findings-ledger.md` must exit 0. Then run `git apply --check` followed by `git apply` on ./artifacts/retries/T13/attempt-2.diff.
2. Confirm the ledger edit:
   - `git diff --stat` on that ledger shows 1 file, 7 insertions, 7 deletions.
   - `git diff -U0` on it shows only rows R-01, R-04, R-06, R-08, R-10, N-06 and N-07.
   - `git ls-files --error-unmatch` on it succeeds.
3. Copy ./artifacts/retries/T13/artifacts-2/dispositions.md to ./artifacts/dispositions.md. Keep header lines 3 and 5 as they are (they hold the date, the base commit, the nothing-owner-gated statement and the read-only GitHub reads sentence from the first fix).
4. Read the copy with the Read tool. Replace the release-testing row whose Note is "Review, accuracy-check and progress files named in the ledger are untracked" (line 35 in the attempt-2 file) with exactly this:
   `| release-testing | Review, accuracy-check and progress files named in the ledger are untracked | Closed by Task 8 for the three places that name one of the untracked issue 1384 record files by its full path: each is marked "local-only, not on integration". Not closed: two plain mentions of the builder's progress notes ("Answered by the builder") in the rows R-11 and R-15 carry no marker and were left as they are | release-testing ledger lines 3, 41 and 42 (marked); lines 24 and 28 (not marked) |`
5. Search ./artifacts/dispositions.md with Grep. Each of these must return zero hits:
   - `\.dev/issues/1384`
   - `progress\.md`
   - `review\.md`
   - `accuracy-check\.md`
   - `\.dev/issues/1387`
   
   Fix any hit by rewording it in plain words.
6. Re-check the rest of the file:
   - There are still 48 table rows: 15 release-testing, 10 release, 7 post-release, 7 release-prep, 4 frozen-head, as the task lists them. Each note appears exactly once.
   - The rows still cite the seven release-prep ledger rows.
   - No other row changed compared with the artifacts-2 copy (`diff` the two files: only one line differs).
7. Regenerate ./artifacts/t13-paths.log by running the same path-check script attempt 2 used, sending its output to that log.
8. Search the new log with Grep:
   - Zero lines may match `NOT-TRACKED \.dev/issues` or `NOT-TRACKED progress\.md`.
   - Zero lines may match `MISSING`.
   - The only remaining not-tracked lines may be the Task 6 owner-step file and the bare names (SKILL.md, release.sh, promote.sh, the branch name) that attempt 2 already explained and the reviewer accepted.
9. Append section 7 "notes on the lines above" to the log again, explaining each remaining not-tracked line as attempt 2 did:
   - The owner-step file was created by Task 6 of this package.
   - The bare names are prose names, not paths a reader must open.
   
   Add one line saying that the issue 1384 record files and the progress notes are now named in plain words only.
10. Stage the package work under the rule that `.dev/tasks/` is always staged: `git add .dev/tasks`. Do not commit.

I did not run the path check or `git apply --check` (I can only read files). I also did not compare the other 47 rows against their ledgers again, because the attempt-2 review graded them as met. One risk: the unmarked-mentions half of the row has to survive the rewording, or the earlier finding that the row overstated its claim comes back.
