model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT spawn path is verified on this install, so adviser B ran on opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T13.AC1 | The reviewer passed this in the last attempt (/home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/retries/T13/review-2.md:2, :5). The only risk is that a new rewrite of row 35 brings back the overclaim that F2.1 caught. The facts that row must state are already in the snapshot ledger: the issue 1384 files are marked local-only at /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md:3, :41 and :42, and the progress notes are named with no marker at :24 and :28. | Reuse the saved 48-row file and its header. In row 35, change only how the untracked records are named. What the row claims stays the same. |
| T13.AC2 | The path check in attempt 2 only reported. It printed NOT-TRACKED lines into the log but did not fail, and the file was sent to review anyway (review-2.md:3, :6). It also only looked at tokens inside backticks, so an untracked path written as plain text, or a bare file name, would have got through too. The repair for F2.1 wrote the untracked folder path and the bare progress file name inside backticks, which broke this AC (review-2.md:6). | Make the path check a blocking gate. It reads every token in the whole file that looks like a path, inside or outside backticks. It fails on any path that is untracked, missing, or written as a bare file name. It is shown to fail on a seeded copy first. Untracked records are named only in plain words. |
| T13.AC3 | The reviewer passed this. The seven rows each gain one appended "Reader check 2026-12-16 (issue 1416)" sentence and keep their status (attempt-2.diff:10, :14, :17, :20, :23, :33, :34). extras-2.log:1 confirms no test applies. | Re-apply attempt-2.diff exactly as it is. Do not rewrite the ledger. |

differs-by: the path check becomes a blocking gate that scans every path-like token in the whole file (not only backticked ones) and treats bare file names as failures. Its own self-test must catch a seeded untracked path before it is run on the real file, and the file is not sent to review until the gate prints PATHS_OK.

steps:
1. Check that you are starting from the reverted state. `git diff --quiet -- .dev/tasks/done/TASK-WF-fixEveryFindingO-20261215-055052/artifacts/findings-ledger.md` must exit 0. `./artifacts/dispositions.md` and `./artifacts/t13-paths.log` must not exist. `./artifacts/retries/T13/artifacts-2/dispositions.md` must exist.
2. Run `git apply --check .dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/retries/T13/attempt-2.diff`, then `git apply` on the same file. Then confirm three things:
   - `git diff --numstat` on the ledger prints `7 7`.
   - `grep -c 'Reader check 2026-12-16 (issue 1416)'` on the ledger prints 7.
   - `git ls-files --error-unmatch` on the ledger succeeds.
3. Copy `./artifacts/retries/T13/artifacts-2/dispositions.md` to `./artifacts/dispositions.md`. Re-read the header and confirm the date, the base commit and the "nothing owner-gated was performed" sentence still hold. Leave the other 47 rows alone.
4. Rewrite row 35, the release-testing reader's note about the untracked review, accuracy-check and progress files (Task 8). Find it by that note, not by its line number.
   - Remove every token that names the issue 1384 folder, any file inside it, or a bare progress.md.
   - Say instead: "the issue 1384 review, accuracy-check and progress notes, which are kept outside the repository".
   - Keep the meaning that resolved F2.1: the snapshot ledger marks them local-only at lines 3, 41 and 42; rows R-11 and R-15, at lines 24 and 28, name the progress notes without a local-only marker.
   - Cite only the tracked path `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md:3`, then `:24`, `:28`, `:41` and `:42`.
5. Write a new gate script under `/tmp` that takes the file to check as `$1`.
   - Collect two kinds of token: every backticked token, and every unbackticked match of `(\./|\.dev/|src/|tests/|docs/|scripts/|plugins/)[A-Za-z0-9._/@+-]+` or `[A-Za-z0-9_.-]+\.(md|py|sh|log|json|toml|ya?ml)`.
   - Clean each token: strip trailing punctuation, `::…` test-name suffixes, and `:N` or `:N-M` line suffixes. Skip `http*`, `origin/*` and `refs/*`.
   - Keep the existing mapping for package paths: `./artifacts/*` and `.dev/tasks/done/TASK-WF-issueSummaryRev-20261216-185922/*` count as package files and must exist.
   - A token with no slash is BARE-NAME and fails unless `git ls-files --error-unmatch` succeeds on it from the repository root.
   - Any other token must pass `git ls-files --error-unmatch` and `git cat-file -e origin/integration:<path>`. A path tracked only on this branch is reported as TRACKED(branch only), the same way the old check did.
   - Print `PATHS_OK` and exit 0 when nothing fails. Otherwise print `PATHS_FAIL n=<count>` and exit 1.
6. Self-test the gate. Copy `./artifacts/dispositions.md` to a scratch file under `/tmp` and append one line containing three things: a backticked `.dev/issues/1384/progress.md`, a plain-text `.dev/issues/1384/review.md`, and a bare `progress.md`. Run the gate on the copy. It must print `PATHS_FAIL n=3` and name all three. If it does not, fix the gate before going on.
7. Run the gate on `./artifacts/dispositions.md`. Fix every hit with plain words or the full tracked path, never a bare name, and rerun until it prints `PATHS_OK`. Then `grep -c -e '\.dev/issues/1384' -e '\bprogress\.md'` on the file must print 0.
8. Write `./artifacts/t13-paths.log` in this order:
   - the self-test output from step 6, labelled as a seeded copy;
   - the gate output for the real file, ending in `PATHS_OK`;
   - the existing checks for the tracked ledger, the dash count, the seven-row diff, the rows per reader, and the cited-line spot check.

   Apart from the labelled self-test section, the log must have no NOT-TRACKED, MISSING or BARE-NAME line.
9. Do not commit. Send the task for review only after steps 2, 7 and 8 all pass.

Not checked: I did not run git, so I have not confirmed that `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md` is on origin/integration. If the gate reports it as tracked on this branch only, cite the same line numbers through a path that is on origin/integration, or name that ledger in plain words.

Risk: the stricter gate may also flag bare file names elsewhere in the 48 rows that the reviewer let through. Step 7 rewrites those as full paths, which changes more than row 35. The rewrite only changes how paths are written, not what any row claims.
