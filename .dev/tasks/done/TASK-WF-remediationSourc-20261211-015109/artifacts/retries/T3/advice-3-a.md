model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T3.AC1 | A2 passed the projects listing through a pipe ending in `|| true` (attempt-2.diff:21-22). That threw away the exit status of `find`, so the only "cannot tell" signal left was whether the id list was empty, and the prune ran only when `[ -s "$ids" ]` held (attempt-2.diff:23). A readable projects folder with no transcripts therefore looked the same as a failed listing, and the old dead tab file was kept (review-2.md:4; the implementer admits this gap in approach-2.md:7). | Decide "cannot tell" from the exit status of `find` and from `[ -d "$PROJECTS_DIR" ]`, never from whether the list is empty. When the listing succeeds but finds no transcripts, every old non-own tab file is dead and is removed. When the folder is missing or `find` fails, nothing is pruned. |
| T3.AC2 | A2 met this (review-2.md:2). The stamp check and touch are at attempt-2.diff:16-17. | Keep them unchanged: `.pruned` in the tabs folder, checked with `find "$stamp" -mmin -10` and created with `: >` before the scan. |
| T3.AC3 | A2 met this from reading the code (review-2.md:2), using one process per scan (attempt-2.diff:21-31). F1.1 is fixed: the per-file rm loop (review-1.md:3) became one rm over an array (attempt-2.diff:31). The timing in approach-2.md:6 is only a claim. | Keep the one-process-per-scan shape and the single `rm -f -- "${dead[@]}"`. Drop `sed`: `find` writes full paths straight to the ids file, and the comparing awk turns each path into an id in its BEGIN block. That leaves one process fewer and lets the status of `find` be checked directly. |

differs-by: The "cannot tell" decision comes from whether `find` succeeded on an existing projects folder (its exit status, with no pipe in between), not from whether the id list is empty. So "no transcripts" means "everything old is dead", and "listing failed or folder missing" means "skip".

steps:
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

Skipped and risks:
- I did not run any code. The plan rests on the evidence files and on a grep of the current ccsession source, which showed `set -e` and the `PROJECTS_DIR` definition. That source has changed since the task started, so it is not cited above.
- With `-L`, a broken symlink or a symlink loop under the projects folder makes `find` return nonzero, and that skips the prune for that run. This errs on the safe side, but it may leave dead tabs in place until the folder is cleaned up.
