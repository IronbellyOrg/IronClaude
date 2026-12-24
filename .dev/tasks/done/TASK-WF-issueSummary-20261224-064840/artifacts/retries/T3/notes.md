a9c9e751aceaa2728dfc0ee88aaa167143834f42
A1 r1-1 F1.2 note scripts/ci_selection.py:1124 ac=scope n,n,n,n when a lane has a missing or unexpected record folder its skipped files are never collected, so the line naming the expected entry is not printed; the run already fails, nothing is wrongly accepted
A2 r2-1 F2.1 note scripts/ci_selection.py:1321 ac=scope n,n,n,n the long help says "a listed file" skipped as a whole fails, while a listed single test or a rename's new test in such a file fails too; incomplete, not false
A2 r2-1 F2.2 note scripts/ci_selection.py:1125 ac=scope n,n,n,n a lane rejected early never has its skipped files read; same as F1.2, the command still exits 1
