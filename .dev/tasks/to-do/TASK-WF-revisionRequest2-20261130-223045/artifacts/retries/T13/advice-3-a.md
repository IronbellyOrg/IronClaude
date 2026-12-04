model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T13.AC1 | Both reviewers passed this criterion (review-1.md:3, review-2.md:5), but each run failed on a feed record that named the wrong fields. In attempt 1, the Task 18 queue record left out gap 1's simplification field (review-1.md:11). In attempt 2, a repair record written by hand named gap 7's premise and remaining fields, but the fix had changed state, owner decision S7 and re-check when (review-2.md:10). The same record also mixed four line changes, a queue edit and review IDs into one record (review-2.md:12). The gap 7 lines the fix changed are attempt-2.diff:284, :298, :301 and :306. | Write no feed record until the last draft edit is done. Then build every T13 `change` record from a line diff of the draft before and after the task: one record per changed line or register row. Take the field name from the `**field**:` label above the changed line, and quote the text from the diff. The `no change` records list the eleven fields minus the fields that changed, plus the changed files checked. |
| T13.AC2 | Both reviewers passed it (review-1.md:4, review-2.md:6). The re-run record at attempt-2.diff:314 gives command, limit, count and total for every read, plus the `orgs/IronbellyGroup` counts. | Keep that form and do the reads again at the new read time. Do not shorten the record. Its feed record comes from the diff like every other record. |
| T13.AC3 | Both reviewers passed it (review-1.md:5, review-2.md:7), but the `built` sentences next to the roll-ups were incomplete. Attempt 1 said gap 7 was built with no merge SHA or merge date (review-1.md:8). In attempt 2, gap 1 still says it with no SHA and no merge date (attempt-2.diff:122, attempt-2.diff:140). Gap 7's recommendation and re-check line have no path:line (attempt-2.diff:301, attempt-2.diff:306). Plan line 20 requires the merged pull request's number, merge SHA and date, plus a path and line at a commit that was read. | Recompute the roll-up from the claim rows of every changed entry. Then run a token check, using grep over the diff's added lines, on every sentence that says something is `built` or given and built. It needs a PR number, a 40-character merge SHA, the merge date (2026-11-29T14:05:22Z, not #698's close time 14:05:24Z) and a path:line in backticks at the pin. |
| T13.AC4 | Both reviewers passed it (review-1.md:6, review-2.md:8). Attempt 2 changed gap 1's simplification field (attempt-2.diff:131) and left the section rows alone. The diff has no hunk in the `simplification` section (the last hunk is attempt-2.diff:310, in gap 14). | Keep this. After the final edit, confirm that rows 1a to 1d and 7a to 7j match the field outcomes, and that the gap 7 summary line still says "Five rows conflict … five are `compatible on a condition`". If no row changed, write a `no change` record for it. |
| T13.AC5 | Both reviewers passed it (review-1.md:7, review-2.md:9). Attempt 2's fix pass changed the draft again after the T13 hash line existed (the fix lines attempt-2.diff:284, :298, :301, :306), so the line had to be rebuilt. | Write the hash line only once: after the feed has been regenerated and checked. If the draft changes after that, rebuild the file as the T0 to T12 lines plus one new T13 line. |

differs-by: the change feed is not written while editing and is never fixed by hand. It is generated in one pass, after the last draft edit, from a `diff` of a copy of the draft taken at the start of the task against the final draft. If the draft changes again, every T13 record is thrown away and generated again; no repair record is added.

steps:
1. Follow /tmp/impl761/exec-preamble.md: read the plan's lines 18 to 29 and 208 to 224, and artifacts/owner-addition-mc05.md, then run the start check against the T12 hash line. Before any edit, run `umask 077`, `mktemp -d /tmp/t13-scratch.XXXXXXXX` and `cp` the draft into that directory as `start.md`. This scratch folder is outside the repo; it is removed in step 10 and named in your report.
2. Do the reads and draft edits the task text asks for: gaps 1, 4, 5, 6, 7 and 14, the register rows, and the routing of #698's closing into gap 1 (draft lines 365, 381, 387, 406, 422) and gap 7 (932, 968). Do not append any feed record yet. For each edit, write one line in a notes file in the scratch folder: the sources read and the read time from `date -u`. That note is the only thing taken from memory.
3. Read PR #938 again with `gh api repos/IronbellyOrg/IronClaude/pulls/938` (GET) and take its `merge_commit_sha` and `merged_at`. Read `git show 02076ed80ce47ac078d15bfacec47827b6722953:src/superclaude/cli/issue_pipeline/stage_predicates.py` at lines 131 to 139. Every sentence you write that says the #698 answers are given or built carries all of these: PR #938, the full SHA, the `merged_at` value and `` `stage_predicates.py:131` to `:139` `` with S-241 and S-253. That covers gap 1's cover items, remaining, simplification field and re-check when, and gap 7's state, S7 option (b), recommendation and re-check when.
4. When the draft text is final, run `diff <scratch>/start.md .dev/issues/761/gap-coverage-761.draft.md`. For each changed line, record:
   - the old and new line numbers, from the hunk header;
   - the section, from the nearest `<!-- section:ID -->` line above it in the final draft;
   - the field: in a gap section, the nearest `**<field>**:` label above the line (with `slot: S<n>` for owner decision); in `register`, the S-id in the row's first cell.
   Write this to the scratch folder as `changes.tsv`.
5. Built gate. Run `grep -n -w built` over the lines the diff added. For each line that says something is built (skip denials such as "Nothing is built" and "No cover item is `built`"), check with `grep -E` that it has `#[0-9]+`, `[0-9a-f]{40}`, a timestamp equal to the PR's `merged_at`, and a backticked `path:line`. If any check fails, fix the draft and go back to step 4.
6. Append the feed records in this order:
   - One `change` record per row of `changes.tsv`. The fifth column is `gap-N (<field>)` or `register (row S-nn)`, copied from the tsv. The `<what>` column quotes the old text from the diff's `<` line and the new text from its `>` line. The source and read time come from the step 2 notes. No review IDs and no word "repair".
   - One `no change` record per gap. List the eleven fields minus that gap's fields in `changes.tsv`, and name the changed files from artifacts/changed-cited-files.tsv that the gap was checked against. Gaps 4 and 6 list all fields.
   - The queue records. In the Task 18 record, the list of fields that "now say #698 is closed and built" is every `changes.tsv` field whose `>` line matches `grep -F '#698'`, and nothing else.
7. Check the feed against the tsv:
   - The number of T13 `change` records equals the number of rows in `changes.tsv`, and every record's line number and field pair appears there.
   - Every string the records quote as new text is found in the draft with `grep -F`.
   - Every edited register row's read-time column holds each read time the T13 records give for that row.
   If any check fails, or the draft must change, rebuild the feed: keep every line before the first T13 record byte for byte, then redo steps 4 to 7.
8. Gap 14: run again the `gh search issues` reads, `gh repo list IronbellyGroup --limit 1000`, `gh api orgs/IronbellyGroup --jq '{public_repos, total_private_repos, owned_private_repos}'` and the 18 `repos/IronbellyGroup/<repo>/issues` reads. Write limit, count and total for each read, and say that none was cut off or refused. Confirm `git diff 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 -- src/superclaude/cli/issue_watch/defaults.py` is empty.
9. Recompute the roll-up from the claim rows of every changed entry, and confirm the rows of gaps 1 and 7 and the gap 7 summary line in the `simplification` section, as said for T13.AC4. Run the section-hash script and compare every section outside `gap-1`, `gap-4`, `gap-5`, `gap-6`, `gap-7`, `gap-14`, `simplification` and `register` with the T12 line.
10. Remove the scratch folder with `rm -r`. As the very last write, append the one `T13` hash line, then check there is exactly one such line and that it matches a fresh run of the script.

The main finding of the last review holds up. The draft lines it names say what it says: gap 7's remaining field (lines 956 to 961) does not mention PR #938, and lines 954, 990, 992 and 996 were the ones that changed. So I am not disputing it.

The same review missed two lines in gap 1 with the problem the first review found in gap 7: the #698 answers are called built with no merge SHA and no merge date (live draft lines 403 and 438, attempt-2.diff:122 and :140). Step 5's check catches these.

Some feed records also quote gap 7 text from before the fix, for example live `change-feed.md:677` against draft line 990. Generating the feed from the diff fixes those as well.

Things to know:
- **Scratch copy.** The steps keep a copy of the draft in `/tmp`, but plan line 19 says a task writes only under `./artifacts/`. The copy is never staged and is deleted in step 10, but a strict reviewer could still flag it.
- **Skipped minors.** I did not include the minor findings F1.2, F1.3, F1.5, F2.2 or F2.3. Step 6 already fixes F2.3 (it writes no repair or review-ID record).

Files used: `/home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/retries/T13/review-2.md`, `.../retries/T13/review-1.md`, `.../retries/T13/attempt-2.diff`, `/tmp/impl761/exec-preamble.md`.

| DONE | NEXT |
|---|---|
| Checked the blocking finding against its own citations (it holds) and wrote one new approach with ten executor steps | Revert Task 13 and give the executor these steps; decide whether the `/tmp` copy is acceptable under plan line 19 |
