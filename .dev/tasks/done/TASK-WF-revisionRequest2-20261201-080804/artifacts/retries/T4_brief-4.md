pick: advice-4-a.md; runner-up: advice-4-b.md; reason: 1 vs 1 review findings cited, tie, -a
## Task 4: Correct gaps 3, 9 and 10 for the claim, brief and launch text that changed
Acceptance criteria:
T4.AC1: Each change in the three gaps cites a read at pin 2 with path and line or a register row; no criterion of #891 is called `built` unless `./artifacts/evidence-891.md` marks it so and the entry carries the pull request number, merge SHA and date.
T4.AC2: The states of #891, #442, #825, #957 and #772 agree between the claim tables, the cover items and `state` of each gap.
T4.AC3: The roll-ups equal the mechanical roll-up of the claim rows and the slots state what is left for the owner.
T4.AC4: Rows 3a to 3c of the `simplification` section agree with the `simplification` field of gap 3, and the rows of gaps 1, 2 and 7 are byte-equal to before.
T4.AC5: Every section other than `gap-2`, `gap-3`, `gap-9`, `gap-10`, `simplification` and `register` is byte-equal to its previous hash line.
Steps:
1. **Start check.** Check that `HEAD` is pin 2 `6cc2e8291258e25d6fce531a72137ee8a7b0002e` (R/q0-head:1).
   - Run `bash P/artifacts/section-hashes.sh .dev/issues/761/gap-coverage-761.draft.md` and compare it with the last line of `P/artifacts/draft-hashes.txt`, which must be `D3`. Stop on any difference outside the Writes sections.
   - Make the scratch folder with `d=$(mktemp -d /tmp/t4.XXXXXXXX)`, guarded so `$d` is non-empty and starts with `/tmp/t4.`. Copy the draft to `$d/start.md` (the start copy).
2. **Restore the text that met the AC.** Take the draft from tree `a306810f779dc8511bdc2585990d9a4c860e97b2` (R/review-3.md:1, R/repair-3-1.md:4) with `git show a306810f779dc8511bdc2585990d9a4c860e97b2:.dev/issues/761/gap-coverage-761.draft.md` and write it to the draft. Attempt 3 did the same with tree a2 (R/approach-3.md:3).
   - Re-run the hash script. Only `gap-2`, `gap-3`, `gap-9`, `gap-10`, `simplification` and `register` may differ from D3.
   - Rows S-199, S-207 and S-253 must be byte-equal to the start copy; they belong to Task 7 (R/probe-1-2.md:5).
   - If the tree object is missing, redo the edits from Q0 by hand, using `P/artifacts/review-inputs/T4-diff-3-2.txt` (the full start-to-a306810f diff) only as a guide. Write with the Edit tool and run steps 3 to 9 the same way.
3. **Build the census.** This is mechanical, from the diff, not from a word list.
   - Take the added lines from `diff $d/start.md <draft>` (lines starting with `>`).
   - Use awk to split each added line into fragments at `. `, `; `, ` and `, `: ` and unescaped ` | ` cell bars. Do not split inside parentheses or backtick spans: track the bracket depth and the backtick parity.
   - Load `$d/start.md` as one string. Drop every fragment that is a substring of it (`index(start, frag) > 0`); that text is carried, not added.
   - Write `$d/census.tsv` with these columns: id, draft line, section id (from the nearest preceding `section:` marker), the fragment, and the sentence it belongs to (the split at `. ` and cell bars only). Every added fragment gets a row.
4. **Label every row.** The executor reads every row and labels it `S` or `N <reason>`.
   - `S` means the fragment states the result of a search, a count, an "only" or "prints/holds/finds nothing" result, or any other negative statement (plan line 27(b): P/TASK-WF-revisionRequest2-20261201-080804.md:27).
   - `N` reasons are `citation`, `date`, `pr-credit`, `state-word`, `source-quote`, or `other: <words>`.
   - Tripwire: strip backtick spans, UTC times, `S-nn`, `#nnn`, `GN.cM` and `:nnn` from the fragment. If what is left still holds a digit, a number word up to twenty, or `no`, `none`, `nothing`, `not`, `never`, `only`, `unchanged` or `without`, the fragment cannot take an empty or `other` label without a written reason.
   - The gate fails if any row has no label.
5. **Field gate.** Test each `S` fragment by itself, not its sentence. It must hold all of these:
   - a command: a backtick span starting with `git `, `grep `, `gh ` or `awk `, or a named `GET`;
   - the kind: `whole[- ]word|substring`;
   - the limit: `limit (none|[0-9]+)`;
   - the count: `count [0-9]+`;
   - the total: `total [0-9]+`.

   The sentence of an `S` fragment must also hold a scope (a path, folder or "body") and a read time: a UTC time, or an `S-nn` whose read-time column holds the time of the re-run in step 6.

   Print every failing id. The three F3.2 spots must appear here: the "nine `closed` hits" (gap 3), the `stage` count over PR #952's added lines (S-249), and the guard's "prints only `:456`" (gap 10). The S-242 sibling must appear too, or the census is wrong.
6. **Re-run every `S` search at pin 2 over its stated scope.**
   - Use `git grep -n [-i] [-w] -e … 6cc2e8291258e25d6fce531a72137ee8a7b0002e -- <path>`, or the GitHub GET for PR #952's files.
   - Log the command, the output line count and the `date -u` time in `$d/searches.tsv`.
   - Write the fields into a bracket attached to that fragment, for example "(`git grep -n -i closed <pin 2> -- src/superclaude/core/WORKER-CONTRACT.md`, substring, case-insensitive, limit none, count 9, total 9)". Inside table cells, write multi-pattern commands with `-e` or `\|`.
   - Add the re-run time range to the read-time column of S-265, and of S-249 for the GitHub read. Keep the old note text (plan line 25).
   - If a count differs from the text, correct the text and handle the roll-up and slot as the AC3 row says.
7. **Loop.** Rebuild the census (steps 3 to 5) on the edited draft. The new brackets are new fragments, so they are checked too. Repeat until steps 4 and 5 report 0 unlabelled rows and 0 failing ids.
   - In the same pass, run the cell-count awk on every register row and every claim-table row that differs from the start copy. Count the `|` left after removing `\|`; it must equal the row's own header (10 for the register, R/review-2.md:9).
8. **Regression probes after the last edit.**
   - F1.1: the sentence check of R/probe-1-1.md:8 must find no Full Submit sentence without the by-hand launch.
   - F1.2: `grep -n -E 'baseline (line )?`?:?(314|324)([^0-9]|$)'` on the draft must print nothing (R/probe-1-1.md:12).
   - Defect checks (a), (c), (d) and (e) of plan line 27 on the census fragments.
   - The state agreement of the AC2 row and the simplification diff of the AC4 row.
   - If any of these leads to an edit, go back to step 7.
9. **Close out.** Only when steps 7 and 8 both report zero:
   - Generate the feed records from `diff $d/start.md <draft>` as plan line 26 says: one `change` record per changed block, quoting the final text, plus `no change` records.
   - Remove the scratch folder with the guarded `rm -r -- "$d"`.
   - Append `D4` once.
   - If the draft changes after that, rewrite D4 and regenerate the feed records for the blocks that changed.
differs-by: The check for defect (b) becomes a complete census of the text this task added, checked one clause at a time. Every clause the start-copy diff shows as new is listed and labelled by a person (the executor). A field gate checks each search clause separately, not each sentence. The loop runs until it reports zero failures after the last draft edit.
