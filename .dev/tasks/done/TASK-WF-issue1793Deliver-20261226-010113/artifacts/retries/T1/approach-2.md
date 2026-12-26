Implementer claims for attempts 1 and 2 of T1 (claims, not facts).

- Built `./artifacts/t1-frozen-behaviours.md` with four parts, `./artifacts/t1-sync.log` and `./artifacts/t1-baseline-test.log`; no delivery file was touched.
- Part three was written as one table row per behaviour with the tests of the plan's starting list, and one sentence per row saying what those tests check, from reading each test body.
- Attempt 2 (the one fix pass) narrowed the sentences of rows 1 and 2, added tests to rows 2 and 3, listed the stop wordings no test pins, and reran the baseline with the plan's exact command.
- Believed met: AC1 at the empty status block, AC2 at the sync log and the four equal checksums, AC3 at the size table, AC4 at the 18 rows, AC5 at the log's summary line.
- Why it failed twice: the "what the tests check" sentences were written as summaries of a row, so they claimed more than a test asserts (row 10), row 2 did not list every stop of the skill, and a sentence added in the fix ("No cut of this plan touches those lines") was not checked against the command file.
