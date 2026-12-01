pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 9: Survey the other possible time sources

Acceptance criteria:
- T9.AC1: `.dev/estimation/evidence/source-survey.md` has one section per source with the fields reachable, history depth, issue coverage count, identifies an issue (yes or no), and the exact commands run; no section is empty.
- T9.AC2: The file lists every source it could not read under a heading `UNVERIFIED sources` with the reason, and names the snapshot identifier its coverage counts were taken from.

Steps:
1. Start from the script in attempt-3.diff:7-111 and keep its form: `c '<cmd>'` prints `CMD:` and then runs the same text (attempt-3.diff:20). Add only the commands needed for figures you decide to keep:
   - the main-checkout count of column 6 of `dispatch.tsv` (needed for the split at attempt-3.diff:144);
   - the task count per run id (a loop over run ids that prints `<id> <count>`);
   - the union `sort -u $W/orca-issues.txt $W/task-issues.txt | comm -12 - $W/pub.txt | wc -l`;
   - the null-heartbeat count, `awk -F"\t" "\$5 == \"none\"" $W/dispatch.tsv | wc -l`;
   - the main-checkout monitor-file count, `grep -c "^/home/coder/workspaces/IronClaude/" $W/prmon.txt`;
   - if you want a folder figure, `sed "s|/[^/]*\$||" $W/prmon.txt | grep -E "/worktrees/IronClaude/issue-[0-9]+" | sort -u | wc -l`.

   Cut the hand-grouped stamp-shape breakdown (17, 7, 8, 5) unless one command prints each of those numbers.
2. Run the script once from the repository root, as attempt-3.diff:9 shows, with trailing spaces removed. Save the output as `./artifacts/t9-survey-commands.out` in the plan package. Do not run it again after writing the prose. The watcher and monitor files keep growing, so a second run gives different numbers.
3. Write `.dev/estimation/evidence/source-survey.md` with the same sections, the same table and the same `UNVERIFIED sources` section as attempt 3. Take every number, date and list from the saved output, under the `CMD:` line of the command that printed it. Count `prmon.txt` and `stamps.txt` lines as "files". In the watcher section, use the decision, cycle and reason counts from this run (attempt 3 had the problem at attempt-3.diff:182), or remove those counts. The task does not need them.
4. Rebuild each command block with its `# source-survey-commands.sh:<n>` comments from the edited script, for example with `grep -n` on the script. The new commands move the line numbers, and the old references at attempt-3.diff:127-130, attempt-3.diff:149-175, attempt-3.diff:187-205, attempt-3.diff:217-239 and attempt-3.diff:251-256 will no longer be right.
5. Check the result before handing it back. Take every number outside fenced blocks in the survey, except the snapshot id and the `sh:<n>` references, and confirm each one appears in the saved `.out` file under the matching command. Confirm that every quoted `CMD` text appears in the script. Confirm that both files end with exactly one newline and have no trailing spaces.
6. F2.5 is still listed as open (review-3.md:6), but its text is not in the evidence I was allowed to read. The parent should give the executor the wording of F2.5 before this attempt, so it can be fixed in the same pass.

Not checked: I could not see the saved `.out` file, so the reviewer's figures (7,374, 12,757, 12,633 and "19 distinct folders") are not confirmed. The new run will print different numbers anyway. A risk: the reviewer suggested the wording "(19 distinct folders)". Use it only if a command in the script prints that count.

differs-by: The prose gets its numbers only from the single final saved run. Every figure must appear word for word as the result of one `CMD:` block in that output. Any figure that needs hand arithmetic, a split or a union either gets its own command in the script before that run, or is removed. Attempt 3 typed figures by hand, took some from an earlier run and worked some out by hand.
