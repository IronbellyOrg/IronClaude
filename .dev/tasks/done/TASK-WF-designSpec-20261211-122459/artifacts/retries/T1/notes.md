73393cb52de5e7914498c611768197026d7f01e6
A1 r1-1 F1.1 note ./artifacts/baseline-failing.txt:6 ac=T1.AC2 n,n,n,n most first-run and rerun forms read "(no message)" because pytest -qq with --tb=no prints no message; the failure forms are in the aggregate block of the same file (lines 37-44), so the per-id sameness is evidenced by status and id only.
A1 r1-1 F1.2 note ./artifacts/baseline-collected.txt:1 ac=T1.AC1 n,n,n,n the file has 10 header lines (counts, notes) before the 35203 node ids, not the 9 stated in the review prompt; no AC depends on the number.
