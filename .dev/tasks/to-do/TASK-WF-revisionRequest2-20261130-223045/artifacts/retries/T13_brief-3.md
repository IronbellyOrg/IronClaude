pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 13: Screen gaps 1, 4, 5, 6, 7 and 14 against the changed files and the new sources
Acceptance criteria:
T13.AC1: Each of gaps 1, 4, 5, 6, 7 and 14 has either a correction with a post-baseline citation or a `no change` feed record naming the changed files it was checked against.
T13.AC2: Gap 14's `not at all` is re-supported by a search record with command, limit, count and total, none truncated or denied.
T13.AC3: Any entry that changed has a roll-up equal to the mechanical roll-up of its claim rows.
T13.AC4: The rows of gaps 1 and 7 in the `simplification` section agree with the `simplification` fields of those entries and the gap 7 summary line states its row counts correctly; the rows of gaps 2 and 3 are byte-equal to before.
T13.AC5: Every section other than the six gap sections, `simplification` and `register` is byte-equal to its previous hash line.
Steps:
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
differs-by: the change feed is not written while editing and is never fixed by hand. It is generated in one pass, after the last draft edit, from a `diff` of a copy of the draft taken at the start of the task against the final draft. If the draft changes again, every T13 record is thrown away and generated again; no repair record is added.
