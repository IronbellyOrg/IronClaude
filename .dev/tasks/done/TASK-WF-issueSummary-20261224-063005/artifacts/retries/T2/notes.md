a173542d983b76213095620fad1a5418346dc08a
A2 r2-1 F2.1 note scripts/ci_selection.py:1226 ac=T2.AC2 n,n,n,n The warning always names tests/ci_support/timings.json, even when --timings points to another record; the CI command passes no --timings, so it is true where it runs.
A2 r2-1 F2.2 note scripts/ci_selection.py:1210 ac=T2.AC2 n,n,n,n Totals are rounded to the millisecond before the 60 s comparison, so a file at 60.0004 s gets no warning.
