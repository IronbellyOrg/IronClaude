pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 3: Add a throttled one-pass prune of tab files whose session has no transcript
Acceptance criteria:
- With a tab file older than 10 minutes whose session has no transcript under the projects folder, a run removes that tab file; with the same file younger than 10 minutes it is kept.
- A second run within 10 minutes does not scan again: a dead entry added after the first run is still there after the second run, and the stamp file exists in the tabs folder.
- With a tab map of 1500 entries and 700 project folders, ccsession --orca-tab-session finishes in well under the 5 second hook limit (the target on the test machine is under 1 second) and the own tab file exists.
Steps:
1. Start from the T3 start tree. Add `orca_tab_prune` right after `orca_tab_file` and before `orca_tab_session`, where A2 put it (attempt-2.diff:9). It takes one argument, the own tab file. Locals: `own="$1" stamp="$ORCA_TABS_DIR/.pruned" ids line dead=()`. No associative arrays.
2. Throttle exactly as in attempt-2.diff:16-17: return 0 if `find "$stamp" -mmin -10 2>/dev/null` prints anything, then `: > "$stamp" || return 0`.
3. Add the safety guard: `[ -d "$PROJECTS_DIR" ] || return 0`. A missing projects folder means "cannot tell", and the review's fix allows this guard (review-2.md:4).
4. Create the temp file as in attempt-2.diff:18: `ids=$(mktemp "$ORCA_TABS_DIR/.ccsession-tab.XXXXXX") || return 0`. Its name starts with a dot, so the tab glob and the `! -name '.*'` filter skip it.
5. Run the listing with no pipe, inside an `if` so the script's `set -e` cannot abort the hook: `if find -L "$PROJECTS_DIR" -mindepth 2 -maxdepth 2 -name '*.jsonl' -print > "$ids" 2>/dev/null; then ... fi`. A nonzero status (an unreadable folder, a read error) skips the prune. Comment it in one line: `# a failed listing means "cannot tell"; an empty successful one means no transcripts`. Do not test `-s "$ids"` anywhere.
6. Inside the `then` branch, collect dead files with the A2 pipeline (attempt-2.diff:24-29), changing only the BEGIN block of the comparing awk so it strips the paths itself: `BEGIN { while ((getline line < ids) > 0) { sub(/.*\//, "", line); sub(/\.jsonl$/, "", line); seen[line] = 1 } }`. Keep `find "$ORCA_TABS_DIR" -maxdepth 1 -type f ! -name '.*' -mmin +10 -exec awk 'FNR == 1 { print FILENAME "\t" $0 }' {} +` and the test `$1 != own && !($2 in seen) { print $1 }`. When `seen` is empty, every old non-own file is printed, which is what T3.AC1 requires.
7. Remove the dead files with one `[ "${#dead[@]}" -eq 0 ] || rm -f -- "${dead[@]}"` (attempt-2.diff:31). After the `if`, always run `rm -f "$ids"`.
8. In `orca_tab_session`, keep Task 2's array-plus-one-rm duplicate removal and call `orca_tab_prune "$file"` right after it, still under the lock, before `exec 9>&-` (attempt-2.diff:53-58).
9. Add tests to `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/unit/test_ccsession_tag.py`, all with HOME in a temp folder:
   - T3.AC1, with a readable but empty `$HOME/.claude/projects`: a dead tab file whose time is set back 11 minutes is removed, and the same file at the current time is kept.
   - Variant with one project folder holding `<live>.jsonl`: the old live tab is kept and the old dead tab is removed.
   - Safety: with no projects folder at all, an old dead tab is kept.
   - T3.AC2: after a first run, add an old dead tab and run again; the dead tab is still there and `.pruned` exists.
   - T3.AC3: 1500 tab files and 700 project folders; the run finishes well under 5 seconds (target under 1) and the own tab file exists.
10. Leave `test_orca_two_tabs_never_reopen_the_same_session` alone. Its failure is expected until Task 4 (extras-2.log:19-25).
differs-by: The "cannot tell" decision comes from whether `find` succeeded on an existing projects folder (its exit status, with no pipe in between), not from whether the id list is empty. So "no transcripts" means "everything old is dead", and "listing failed or folder missing" means "skip".
