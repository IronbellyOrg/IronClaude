# Trial of the design in memory (worker, 2026-12-26)

Counts and times only; no test text and no value is recorded here. Every value was made up at run time by a random helper. No product file, test file or brief was changed: the design was installed in memory over the unchanged module by a scratch script outside the repository (`/tmp/ic1930-proto/proto11.py`; helpers `g1.py`, `h1.py`, `fix11.py`, `lim11.py`, `time11x.py`). The scratch scripts are not part of the package and are not needed to check the plan; Task 2 repeats the trial with the final code.

The installed design: today's `_redact` first; then, at most 3 times, the last pass with the three per-match tests; when it replaced something, today's `_redact` again on the changed text; `[REDACTED: unscannable]` when the last pass still finds a match after the third round. The key word list was widened as in the plan.

| Check | Result |
|---|---|
| C1, the H1 text | value gone; hits `private_key_field` 1 and `generic_password` 1; text and hits equal to today's cleaner |
| C2, `pwd=` before a quoted token form | hits `secret_assignment` 1 and `generic_password` 1; a second cleaning gives no hit and the same text; four more texts of this kind also stable |
| C3, forms and variations | 14 of 14 form lines removed; 504 variations, 0 misses; 44 of 44 texts that must stay unchanged with no hit |
| C4, placeholders | 18 of 18 unchanged with no hit; 9 of 9 values removed (8 by the last pass, 1 by today's API key rule); 3 password texts keep today's one `generic_password` hit |
| C5, fewer hits than today | 0 texts in 754 cleaner calls; 0 results that the last pass or today's cleaner would still change |
| Leak cases | 31 removed, 5 stay (known limits (a) to (e) of the plan) |
| Known limits (b), (c), (d), (f), (g), (h), (i) | each behaves as the plan states (value whole, or the named part, still present; for (i) the result equals today's) |
| Accepted over-removals, incl. the closing-quote example and the JSON escape with 6 and with 7 letters | each behaves as the plan states |
| Guard check of the handoff test files and the four brief files with the raw pattern | no brief matches; among the test files only the intake fixture line the plan rewrites |
| Rounds | the trial texts needed at most one extra round; `unscannable` 0 |

Times, whole cleaner, lines of 200,000 characters (seconds):

| Line | Today | This design |
|---|---|---|
| letters and digits, no white space, no hit | 27 to 31 | 26.6 |
| `a.` repeated, no hit | 15.7 to 16.1 | 16.3 |
| `token=` and letters, one hit of today's token rule | 32.5 | 33.2 |
| `token: ` and letters closed by `!`, one hit of today's token rule | 32 to 34 | 34.7 |
| `secret=` and 8 letters, repeated (12,500 last-pass hits) | 0.02 (no hit today) | 0.46 to 0.47 |
| `password=` and a short value, repeated (11,111 hits of today's rule) | 0.37 | 0.38 |
| `pwd:` and a short value, repeated (14,285 hits) | not measured | 0.49 |
| other lines the pattern decides (17 lines) | not measured | 0.05 or less |
| `a.` repeated plus one `secret=` value at the end (one last-pass hit) | 15.9 | 33.6 |
| one `secret=` value, then `a.` repeated (one last-pass hit) | 16.1 | 33.4 |

The last two rows are the exception the plan states under "Time": a line that is slow today and also holds a last-pass hit costs one more run of today's cleaner.

The related test folders (`tests/review`, `tests/audit`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_handoff_protocol_skill.py`) were run once against the in-memory design; the result is in the section "Pre-check" of `./codegraph-grounding.md`.
