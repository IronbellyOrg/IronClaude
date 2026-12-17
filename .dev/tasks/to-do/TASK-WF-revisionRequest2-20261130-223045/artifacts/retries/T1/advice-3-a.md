model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Attempt 2 got the T0 line and the final T1 line right, but its repair pass added a second T1 line with `>>` and left the old one in place. The file ended up with two T1 lines, and the first one was out of date (review-2.md:4, review-2.md:8). The cause is that the hash file was written before the draft was final, and the repair appended a line instead of replacing one. | Make every draft edit and run every draft check before the T1 line exists. Then write the T1 line exactly once, as the last action. Write T0 with `>`, so a rerun replaces the file instead of adding to it. If the draft has to change after the T1 line is written, rebuild the file as the unchanged line 1 plus a newly computed T1 line. Never append a second T1 line. Finish with a check: the file has exactly 2 lines, one `^T0 ` and one `^T1 `. |
| T1.AC2 | Attempt 2 passed this (review-2.md:5), so nothing was missed. The one risk is that the row format went beyond the instructed `path<TAB>commits<TAB>citing sections and rows`. A stricter reviewer could object to that. | Write exactly three tab-separated fields per row, with no header row and no fourth column. That way, every row is one path of the intersection. Column 3 lists the gap-N sections and the `S-nn` IDs of the register rows that cite the full path. |
| T1.AC3 | Attempt 1 changed the instructed line (F1.1: an added clause and added backticks), and attempt 2 corrected it (review-2.md:3, review-2.md:6). The correct bytes are at attempt-2.diff:9, inserted right after the `baseline IronClaude:` line at attempt-2.diff:8. | Copy the line byte for byte from the plan's Task 1 text. Put nothing about the fetch result (tip moved or not) in the draft; that goes only in the feed. Check the result with `grep -cFx` and with a `diff` against a pre-edit copy of the draft. |
| T1.AC4 | Attempt 2 passed this (review-2.md:7). Its draft change was one inserted line and nothing else (attempt-2.diff:5-12). | Before writing T1, confirm that this insertion is the only draft change (`diff` shows exactly `9a10`). Also confirm that only the `whole=` and `section:header=` fields differ between the T0 output and the current script output. |

differs-by: The draft change and all of its checks are finished and passed before the T1 hash line is written. That line is then written exactly once, as the task's last action. Any later draft repair rebuilds the file as "T0 line + new T1 line" and never appends. A final count check (2 lines, one T0, one T1) runs before the task reports done.

steps:
1. Paths: D = `.dev/issues/761/gap-coverage-761.draft.md`, A = `.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts`, the pin = `02076ed80ce47ac078d15bfacec47827b6722953`. Only write to D, `A/section-hashes.sh`, `A/draft-hashes.txt`, `A/changed-cited-files.tsv` and `A/change-feed.md`. Put any scratch file under a `mktemp -d` directory in /tmp and delete it at the end. Write nothing else in the repository, and never stage D or `.dev/issues/`.
2. Write `A/section-hashes.sh`. It takes the draft path as `$1` and prints one line: `whole=<sha256sum of the file>`, then ` section:<id>=<hash>` for the ids in this order: `header register summary gap-1 … gap-18 simplification conflicts story-lines search-scope end`. Each section hash comes from `awk -v o="<!-- section:$id -->" -v c="<!-- /section:$id -->" '$0==o{f=1;next} $0==c{f=0} f' "$f" | head -c -1 | sha256sum | cut -d' ' -f1`.
3. Run `bash A/section-hashes.sh D`. Check that `whole=` is `b3c0bbadc44118a78c2c7be57d0ac9811704a8c5d638ba9f44cf06fc07e1f19c`, that `section:header=` is `c69f833d915eecd37ca4080621e1aedb080dd1d6760c390d79f825e6c24a2ea8`, and that there are 26 `section:` fields. If any of these is wrong, stop for Clay. Otherwise write the T0 line by overwriting the file: `printf 'T0 %s\n' "<that output>" > A/draft-hashes.txt`. From here until step 10, do not touch this file.
4. Copy the original draft to the /tmp scratch directory. This copy is the reference for step 8.
5. Run `git fetch origin` and `git rev-parse origin/integration`. If the tip equals the pin, go on. If not, run `git log --oneline <pin>..origin/integration` and `git diff --name-only <pin> origin/integration`. If any path cited in the draft (the path set from step 6) is in that list, stop for Clay and give the list. If none is, keep the pin and note the newer commit for the feed. Put nothing about this in the draft.
6. Build `A/changed-cited-files.tsv`:
   - Get the paths: `grep -o` the backticked repo-relative paths in D, strip the backticks and any trailing `:<line>` or `:<line>-<line>`, and remove duplicates. Record the count; the plan states 225.
   - Intersect that set with `git diff --name-only 44e877319 <pin>` (`grep -Fxf`).
   - For each path in the intersection, write one row with exactly three tab-separated fields: the path; the comma-separated short SHAs from `git log --format=%h 44e877319..<pin> -- <path>`; and the citing places. Find the citing places with `grep -nF '<path>' D`, map each line number to its section using the opening-marker line numbers from `grep -n '^<!-- section:' D`, and list the distinct `gap-N` ids plus the `S-nn` id of every register-section line that matches. If neither kind exists, write `none (cited only in <section ids>)`.
   - Do not add a header row or a fourth column.
   - Check that the file has rows for `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_pipeline/stage_predicates.py` and `src/superclaude/core/WORKER-CONTRACT.md`, and that each of those rows lists at least one `gap-N`.
7. Edit D with the Edit tool. Set old_string to the full line that starts `baseline IronClaude:` (currently ``baseline IronClaude: `integration` at `44e877319` ``). Set new_string to that same line, a newline, and exactly this line, with no backticks and nothing added: `post-baseline reads: IronClaude origin/integration at 02076ed80ce47ac078d15bfacec47827b6722953 (fetched 2026-11-30T21:15Z, 40 commits after 44e877319; read with git show and git grep; line numbers elsewhere in this document stay at 44e877319)`. Make no other change to D. Leave the status line and the scope line alone.
8. Check the draft before any hash line is written:
   - `diff /tmp/<copy> D` must print exactly `9a10` plus that one `>` line.
   - `grep -cFx '<the instructed line>' D` must print 1.
   - Run `bash A/section-hashes.sh D` and compare its fields with T0, one token at a time. Only `whole=` and `section:header=` may differ, and the other 25 section hashes must be equal.
   
   If any check fails, fix D and run step 8 again. The hash file stays untouched while you do this.
9. Write `A/change-feed.md`: a heading, the format line (`<type> | <task> | <source> | <what> | <entries and sections edited> | <read time UTC>`; the types are `change`, `no change`, `queue` and `fast-forward`), and then these records:
   - one `change | T1 | …` record for the header line, giving the sections edited (`header`) and the read time from `date -u`;
   - if step 5 found a newer tip, one record naming that commit;
   - one `queue | T1 | changed-cited-files.tsv | …` record with the row count and the path count from step 6, saying that Tasks 7 to 14 read the map.
10. Last action: run `printf 'T1 %s\n' "$(bash A/section-hashes.sh D)" >> A/draft-hashes.txt` once. Then check all of the following:
    - `wc -l A/draft-hashes.txt` is 2.
    - `grep -c '^T0 ' A/draft-hashes.txt` is 1.
    - `grep -c '^T1 ' A/draft-hashes.txt` is 1.
    - Line 1 is unchanged from step 3.
    - Line 2 equals `T1 ` followed by the script's current output on D.
    
    If any check fails, or if D has to change for any reason after this point, rebuild the file as line 1 plus a newly computed T1 line, then run these checks again. Never append another T1 line.
11. Delete the /tmp scratch directory. Run `git status --porcelain`. Besides `.dev/tasks/...` paths, the only changed path may be D. Run `git add .dev/tasks` only, and do not commit.

The key file is `/home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/retries/T1/review-2.md`. I confirmed that F2.1 is true by reading the current `draft-hashes.txt`, which has two T1 lines, so I raise no dispute. I did not re-count the 225 backticked paths or check the `grep -o` pattern against the draft, so step 6 records the count instead of treating it as a stop condition.
