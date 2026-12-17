pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 1: Set up the hash tooling, the second-baseline header line and the map of changed cited files
Acceptance criteria:
T1.AC1: `./artifacts/draft-hashes.txt` holds a `T0` line whose `whole=` equals the original hash and a `T1` line equal to the script's output on the draft as it now stands.
T1.AC2: `./artifacts/changed-cited-files.tsv` lists every path of the intersection with its commits and citing sections; it names at least `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_pipeline/stage_predicates.py` and `src/superclaude/core/WORKER-CONTRACT.md`, each with its gap sections.
T1.AC3: The `header` section holds the post-baseline line with the pin and its status line is byte-equal to the original.
T1.AC4: Only the `header` section differs from the original draft (the other 25 of the 26 section hashes of `T1` equal those of `T0`).
Steps:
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
differs-by: The draft change and all of its checks are finished and passed before the T1 hash line is written. That line is then written exactly once, as the task's last action. Any later draft repair rebuilds the file as "T0 line + new T1 line" and never appends. A final count check (2 lines, one T0, one T1) runs before the task reports done.
