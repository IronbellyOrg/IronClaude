Implementer claims, not evidence.
Built: one reader `run_item_times` (folder plus direct sub-folders), `_total` with plain "+", `build_timings` now uses the reader.
Why: one reader serves the rebuild and the later report; duplicates are judged per folder; across folders the larger total wins.
Believed met: AC1 (same summation as before), AC2 to AC5 by new tests, AC6 (no runtime id read).
Gap found by review: the reader lists the exception types a parser can raise, and each round missed one (OverflowError, then RecursionError).
