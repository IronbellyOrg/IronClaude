6c6
< slug: TASK-WF-issueSummary-20261227-074446
---
> slug: TASK-WF-issueSummary-20261227-080434
63c63
< - `outputs --dir <output-dir>`: scans every file in the output folder and reads no source (M7); it replaces the whole content of each file with a hit with a short notice that holds no value, and changes no other file (F1); exit 0 only when every file was scanned and nothing was found (M2).
---
> - `outputs --dir <output-dir> --wrote <file>` (`--wrote` repeats, F5): scans every file in the output folder and reads no source (M7); it replaces the whole content of each file with a hit that `--wrote` names (F5) with a short notice that holds no value, and changes no other file (F1); a hit in any other file is reported by path (F5); exit 0 only when every file was scanned and nothing was found (M2).
78c78
< - `outputs` exits non-zero on a planted value, a scanner failure and a file it cannot scan (M2); a file with a hit is left holding only the notice, and no other file changes (F1).
---
> - `outputs` exits non-zero on a planted value, a scanner failure and a file it cannot scan (M2); a file named by `--wrote` (F5) with a hit is left holding only the notice, and no other file changes (F1); an existing file with a planted value, not named, stays unchanged and the exit is non-zero (F5).
100c100
< - Before the report is final or posted, run `outputs` over the output folder, including `inputs/` metadata and every inline comment file. Unless it exits 0, post nothing and set the run `partial` (M2). Under `--unattended`, `SKILL.md` and `auggie-review.md` say the coordinator does not post after a non-zero exit (F1).
---
> - Before the report is final or posted, run `outputs` over the output folder, including `inputs/` metadata and every inline comment file, naming in `--wrote` only files this run wrote (F5). Unless it exits 0, post nothing and set the run `partial` (M2). Under `--unattended`, `SKILL.md` and `auggie-review.md` say the coordinator does not post after a non-zero exit (F1).
