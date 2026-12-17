pick: advice-4-a.md; runner-up: none; reason: only passing answer
## Task 2: Read the moved paths and the new sources at pin 2 and write the evidence for the gap tasks
Acceptance criteria:
T2.AC1: `./artifacts/evidence-moved.md` has a hunk list and a `git blame` map for every row of `moved-cited-paths.md`, a record for each source named above, #774's four answers quoted, and the gap-by-sub-claim table covering every line of the draft that cites a moved path, by its full path, by its bare file name or by its register ID (MC-03, N1).
T2.AC2: The register has a row for every new source (from `S-255`), none has two rows, every edited row's read-time column covers the read times the evidence states.
T2.AC3: Every section the gap-by-sub-claim table names for a changed row is either in the Writes of a task from 3 to 8, or is named in a `queue` record `unowned: <section>` for Task 10 (MC-01).
T2.AC4: Every section other than `register` is byte-equal to its `D1` hash.
Steps:
1. Revert the feed from line 723 and the D2 line. Check that the draft matches D1. `cp` retries/T2/artifacts-3/evidence-moved.md back.
2. Build ./artifacts/blame-credit.tsv: `git blame --porcelain <pin2>` over every hunk line of the 25 paths, with columns path, line, commit and PR. Map each commit with `git merge-base --is-ancestor <c> <pin1>` (pre-pin1) or `gh api repos/IronbellyOrg/IronClaude/commits/<c>/pulls`.
3. Make the only allowed credit form `PR #N (<full path>:<a>[-<b>], ...)`: the full repo path, with lines, and no bare `:333`. Group credits ("the handoff verbs", "the duty") must list their lines.
4. Write ./artifacts/credit-lint.sh in awk/grep. Over evidence-moved.md (excluding the quoted titles and bodies of the source records) and register rows S-255 to S-265, it flags any pull-request mention that is not in the fixed form. It also flags `PRs #`, `#a/#b`, `#a and #b`, `#a, #b` and "all of it" (except in the source-record header lines), and any listed line whose TSV pull request differs or is pre-pin1, including inside a range.
5. Rerun step 2 for the Part 1 blame maps and compare SHAs. Keep the matching blocks, the source records and the #774 quote.
6. Rewrite every flagged clause from the TSV with a generator (awk, grouping consecutive same-PR lines), including the Later-task and Correct cells that Tasks 3 to 5 copy. Fix the "18 lines of Handoff duty" wording by hand (review-3.md:11).
7. Re-insert register rows S-255 to S-265 from attempt-3.diff:121-131. Reword :131 as "pull request rows S-255 to S-264", with no verb. Fix the flagged credits in :122-:129 from the TSV.
8. Run the read-time cover script from brief 3, then credit-lint.sh, until failures=0. Save the output to ./artifacts/credit-lint.txt.
9. Run defect checks (c), (e) and (f). Rebuild the feed's change, queue and no-change records from the final table and the start-copy diff. Check AC3 against Tasks 3 to 8's Writes lists.
10. Remove the scratch folder, rerun both linters and the section hashes (all sections except register equal D1), then append D2 once.
differs-by: credits are generated, not written: every pull-request credit in the evidence and the new register rows takes one fixed form produced from a git-blame table, and a linter fails on any other form, any mismatch or any clause naming two pull requests.
