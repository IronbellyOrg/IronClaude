6c6
< slug: TASK-WF-issueSummary-20261227-073609
---
> slug: TASK-WF-issueSummary-20261227-074446
63c63
< - `outputs --dir <output-dir>`: scans every file in the output folder, changes none and reads no source (M7); exit 0 only when every file was scanned and nothing was found (M2).
---
> - `outputs --dir <output-dir>`: scans every file in the output folder and reads no source (M7); it replaces the whole content of each file with a hit with a short notice that holds no value, and changes no other file (F1); exit 0 only when every file was scanned and nothing was found (M2).
78c78
< - `outputs` changes no file and exits non-zero on a planted value, a scanner failure and a file it cannot scan (M2).
---
> - `outputs` exits non-zero on a planted value, a scanner failure and a file it cannot scan (M2); a file with a hit is left holding only the notice, and no other file changes (F1).
94c94
< - Wave 1: `collect` replaces the diff command and the copy block. Order: diff and copies first; then the lead writes `names.txt` from the masked diff; then `collect` runs the name search.
---
> - Wave 1: `collect` replaces the diff command and the copy block. Order: diff and copies first; then the lead writes `names.txt` from the masked diff; then `collect` runs the name search. `inputs/metadata.json` holds neither the pull request title nor body (F1).
100c100
< - Before the report is final or posted, run `outputs` over the output folder, including `inputs/` metadata and every inline comment file. Unless it exits 0, post nothing and set the run `partial` (M2).
---
> - Before the report is final or posted, run `outputs` over the output folder, including `inputs/` metadata and every inline comment file. Unless it exits 0, post nothing and set the run `partial` (M2). Under `--unattended`, `SKILL.md` and `auggie-review.md` say the coordinator does not post after a non-zero exit (F1).
108c108
< - Tests read the skill text and check: the collection order, that `collect` makes later copies, that scan hits skip the excerpt match, that `outputs` runs before posting, that searches go through `collect` (M5), that nothing is posted unless it exits 0 (M2), that every mode reads only copies (M1), the four header forms and their status rules, and that review continues without the scanner.
---
> - Tests read the skill text and check: the collection order, that `collect` makes later copies, that scan hits skip the excerpt match, that `outputs` runs before posting, that searches go through `collect` (M5), that nothing is posted unless it exits 0 (M2), that the coordinator does not post after a non-zero exit and that saved metadata has no title or body (F1), that every mode reads only copies (M1), the four header forms and their status rules, and that review continues without the scanner.
110c110
< - An end-to-end test runs `collect`, interrupted and not, and finds no planted value in the evidence folder; a report made to quote one makes `outputs` exit non-zero (M7).
---
> - An end-to-end test runs `collect`, interrupted and not, and finds no planted value in the evidence folder; a report made to quote one makes `outputs` exit non-zero (M7), after which the value is nowhere in the output folder (F1).
