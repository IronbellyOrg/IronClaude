pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 13: Write the disposition index that maps every reader note to a change or a reasoned no-change
Acceptance criteria:
- Every note named above has exactly one row with a disposition and an evidence path or task number, and no row says closed for work a task did not do; `./artifacts/dispositions.md` states at the top the date, the base commit and that nothing owner-gated was performed.
- The file cites no path that is not tracked on `origin/integration` or created by this package, checked with `git ls-files` and listed in `./artifacts/t13-paths.log`.
- The seven release-prep rows (R-01, R-04, R-06, R-08, R-10, N-06, N-07) of the ledger file named in the ledger step each carry their "Reader check 2026-12-16 (issue 1416)" line with every status and count unchanged, and `git ls-files --error-unmatch` on that ledger file succeeds (F1).


Steps:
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

differs-by: The untracked issue 1384 record files and the builder's progress notes are named only in plain words, with no path form or file name at all. The split between marked and unmarked mentions is still pinned by citing line numbers of the tracked release-testing ledger only. Hand-off is also gated on a search of the whole file for those strings, not only on the backticked list the path check reads.
