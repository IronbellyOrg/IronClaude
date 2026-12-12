model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified spawn path for a GPT T1 model on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T3.AC1 | The A2 guard `if [ -s "$ids" ]` (attempt-2.diff:23) treats an empty listing as a failed one (comment at attempt-2.diff:19-20; implementer's claim at approach-2.md:4 and :7). So a projects folder that can be read but holds no transcript keeps the old dead tab file (review-2.md:4). The listing also ends in `\|\| true` and pipes into sed (attempt-2.diff:21-22), which throws away find's exit status. That is why A2 had nothing but emptiness to judge failure by. | Decide "cannot tell" from two things: whether the projects folder can be read (`[ -d ] && [ -r ] && [ -x ]` on `$PROJECTS_DIR`) and find's own exit status. Never decide it from whether the id list is empty. If the folder reads fine and holds no transcript, the id list is empty and every old tab file other than the own one is removed. A missing folder or a failed find removes nothing. |
| T3.AC2 | The review found it met (review-2.md:2). The stamp check and touch are at attempt-2.diff:16-17. | Keep them exactly: the `find "$stamp" -mmin -10` test, then `: > "$stamp"`, both before the projects-folder check. A throttled run, and a run that cannot tell, both still leave `.pruned` in place. |
| T3.AC3 | The review found it met from reading the code (review-2.md:2). The process count is fixed at attempt-2.diff:21-31. | Same count, one fewer process: find writes straight into `$ids` and sed goes away. The awk that already runs strips the path and the `.jsonl` suffix in its BEGIN block. That leaves one find, one find -exec awk, one awk and one rm. No bash associative arrays. |

differs-by: The "cannot tell" safety comes from whether the projects folder can be read and from find's exit status (find runs without a pipe, so its status survives). No earlier attempt did this. Both earlier attempts inferred failure from an empty or non-empty listing (`[ -s "$ids" ]`).

steps:
1. Start from the T3 start tree. Add `orca_tab_prune <own file>` next to `orca_tab_session` in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/ccsession`. Declare `local own="$1" stamp="$ORCA_TABS_DIR/.pruned" ids line dead=()` as at attempt-2.diff:15.
2. Throttle exactly as attempt-2.diff:16-17: `[ -z "$(find "$stamp" -mmin -10 2>/dev/null)" ] || return 0`, then `: > "$stamp" || return 0`.
3. Add the new safety check: `[ -d "$PROJECTS_DIR" ] && [ -r "$PROJECTS_DIR" ] && [ -x "$PROJECTS_DIR" ] || return 0`. Comment it in one line: a missing or unreadable projects folder means "cannot tell", so nothing is removed.
4. Create the temp file as at attempt-2.diff:18: `ids=$(mktemp "$ORCA_TABS_DIR/.ccsession-tab.XXXXXX") || return 0`.
5. Run the listing as an `if` condition with no pipe, so `set -e` does not stop the script and find's status is kept:
   `if find -L "$PROJECTS_DIR" -mindepth 2 -maxdepth 2 -name '*.jsonl' -print > "$ids" 2>/dev/null; then ... fi`.
   A non-zero exit (for example an unreadable project subfolder or a symlink loop) skips the removal. Inside the `then`, an empty `$ids` means "no transcripts". Do not put a `-s` test there.
6. Inside the `then`, keep the A2 collection pipeline (attempt-2.diff:24-29) with one change: the BEGIN block strips each listed path before storing it.
   `BEGIN { while ((getline line < ids) > 0) { sub(/.*\//, "", line); sub(/\.jsonl$/, "", line); seen[line] = 1 } }`
   Keep the filter as `$1 != own && !($2 in seen) { print $1 }`. Keep the tab-file find as `-maxdepth 1 -type f ! -name '.*' -mmin +10 -exec awk 'FNR == 1 { print FILENAME "\t" $0 }' {} +`.
7. After the pipeline, run one rm: `[ "${#dead[@]}" -eq 0 ] || rm -f -- "${dead[@]}"` (the A1 fix, attempt-2.diff:31). After the `fi`, run `rm -f "$ids"`.
8. In `orca_tab_session`, call `orca_tab_prune "$file"` right after Task 2's removal and before `exec 9>&-`, as at attempt-2.diff:56. Keep Task 2's removal in its single-rm array form (attempt-2.diff:53-55). If the start tree still has the per-file `while ... rm` loop, convert it, because the constraint bans one process per file.
9. In `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/unit/test_ccsession_tag.py`, add or extend tests. Use `os.utime` to make files 11 minutes old, and delete `.pruned` between runs that must both scan.
   - AC1, old file: a tab file 11 minutes old whose id has no transcript is removed. Run this once with an empty but existing projects folder, and once with a folder that has only an unrelated project subfolder.
   - AC1, young file: the same file left fresh is kept.
   - AC1, own file: the own file survives.
   - AC2: run twice. Add a dead, old entry after the first run; it is still there after the second run, and `.pruned` exists.
   - AC3: 1500 tab entries and 700 project folders; the run takes under 1 second (assert well under 5) and the own file exists.
   - Safety: with no projects folder at all, an old dead tab file is kept. This one is not required by an AC, but it pins the "cannot tell" path.
10. Run `uv run pytest tests/unit/test_ccsession_tag.py -k orca -q`. The only expected failure is `test_orca_two_tabs_never_reopen_the_same_session` (extras-2.log:16-24), which belongs to Task 4.

I did not check whether the T3 tests already exist in the start tree: attempt-2.diff touches only the ccsession script. One risk: if any project subfolder cannot be read, find exits non-zero and the whole prune is skipped until that folder can be read again. This is the safe direction, but it is still a gap.
