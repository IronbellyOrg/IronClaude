12453914dc63a507526b871124df7dee0175011b tree=2e99ef510427c0646c55d1e22f22bd9a10b9ed0d

- **T2.AC1 met.** T2.AC1@docs/developer-guide/dev-archive-format.md:11 states "Yes". The format, `.zip` (deflate), is named at docs/developer-guide/dev-archive-format.md:13, and the evidence rows are at docs/developer-guide/dev-archive-format.md:23-26.
- **T2.AC2 met.** T2.AC2@docs/developer-guide/dev-archive-format.md:45 says plainly that the read time is not the same, with both numbers (0.0047 s and 0.0200 s). They equal artifacts/t2-bench.log:3 and artifacts/t2-bench-large.log:3.
- **T2.AC3 met.** T2.AC3@artifacts/t2-tool-access.md:12-20 has one row per tool and action with the call and the observed result; the Read tool on a path inside the archive is at line 18.
  - I repeated the four file-tool rows on `/tmp/r1442/t2zip/small.zip` and got the same results: Read refused it as binary, Read on an inside path failed with ENOTDIR, Glob found no files, and Grep gave 23 matches on a member name and 0 on the content string.
  - `which unzip zip 7z` exits 1 with no output, so the single merged `unzip` row is correct.
- **T2.AC4 met.** T2.AC4@docs/developer-guide/dev-archive-format.md:23-26 equals artifacts/t2-bench-7z.log:3-6 digit for digit.
  - Page lines 42-43 equal artifacts/t2-bench.log:3-4 and artifacts/t2-bench-large.log:3-4.
  - Page lines 51-54 equal artifacts/t2-tool-access.md:12-15 and artifacts/t2-zip-access.log:2-8.
  - The ratios in the prose (30 times, 9 times, 60%, 3.5 times, 13 times, 23 to 35 times) all recompute correctly from those rows.
- **T2.AC5 met.** T2.AC5@artifacts/t2-bench-7z.log:5-6 holds measured rows for 7z non-solid and 7z solid, with `py7zr=yes` at line 7.
- **T2.AC6 met.** T2.AC6@docs/developer-guide/dev-archive-format.md:105: `git status --short .dev/tasks/done-archive` printed nothing, before and after I reran both plain benchmark commands from the page.

F1.1 sev=blocking trigger=B2 ac=scope at=docs/developer-guide/dev-archive-format.md:103 anchor=.dev/tasks/to-do/TASK-WF-issueSummary-20261225-051429/artifacts/t2-tool-access.md:22 chk=n,y,n,n family=timing-method-wording fix=Change line 103 to say the list, read-one and search-one rows are medians of five runs, and the search-every-member row and the 0.0002 s figure are from one run first=A1 origin=new: The page says the tool table is "a median of five runs", but the search-every-member times (0.0433 s, 0.3004 s, page line 54) and the 0.0002 s figure (page line 45) come from the single "Second Bash run" recorded in t2-tool-access.md:22-34; the median log t2-zip-access.log has no search-every-member line. The numbers themselves are right and no decision rests on the method, so this is wording only.
F1.2 sev=minor trigger=none ac=scope at=docs/developer-guide/dev-archive-format.md:83 anchor=none chk=n,n,n,n family=repeat-commands fix=Optional: add the short Python snippet that produced t2-zip-access.log to the "Repeat the measurement" section first=A1 origin=new: The repeat commands reproduce the benchmark tables but not the timed tool-table rows; the calls are shown in the table, but the timing loop is recorded nowhere. No AC requires it.
