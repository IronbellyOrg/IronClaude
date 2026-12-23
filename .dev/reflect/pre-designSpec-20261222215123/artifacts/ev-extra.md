| # | Verdict | What you saw (one sentence with the line) | Correct range |
|---|---|---|---|
| 1 | KEEP | Line 1315 is `def _package_active(pkg, changed)`, and lines 1317-1319 build the package-folder prefixes and return true if any changed path starts with one. | 1315-1319 |
| 2 | DROP | Line 104 says a pin test (T3) reads the `ledger-grammar-block` fenced text, but it never says the test pins only retry and halt forms. The phrase "retry and halt in the block that starts at :92" only says where those two patterns come from, and the line lists six patterns in all. | none |
| 3 | KEEP | Section 4.1 ("Binding and activity") starts at line 158. Line 163 says "Folder presence never binds", and line 167 has "or a bound spec run whose four milestones are not all present" inside the worktree-activity rule that starts at line 166. | 163-169 |
| 4 | KEEP | Line 176 reads "Header (`# implement ledger — source: ...`), `PLAN: sha256=...` pins, `FINAL:` and archive markers are bookkeeping records", and line 174 says "every record legal". | 176 |
| 5 | KEEP | Line 294 is the T38 row: `make lint-architecture` "passes: schema version and bounds are defined once, in `contracts/progress.py`". | 294 |
| 6 | KEEP | Line 45 says "six compiled patterns" and lists seven names (start, verdict, Ruling, retry, halt, `PLAN:` pin, `FINAL:`). It also says the test reads "the fenced blocks that follow the `ledger-grammar-block` markers", and line 53 says the pin test fails when one pattern is edited to drift. | 45-53 |
| 7 | KEEP | Task 11 (heading at 182, body and criteria at 186-193) and Task 13 (214-222) mention neither an older `observedAt` being shown as newer nor a 30 s clock-ahead error. Task 13 only lists "the age in seconds, the stale flag and the coverage" at line 214. | 186-193 and 214-222 |
| 8 | KEEP | Line 97 reads "`make lint-architecture` passes, because the schema version and the byte bounds are defined once in `src/superclaude/contracts/progress.py` and imported elsewhere." | 97 |

Totals: 8 checked, 7 KEEP, 1 DROP (#2), 0 LINE-OFF.

I did not check item 7 against the rest of the plan. I only confirmed the two rules are absent from the ranges cited.
