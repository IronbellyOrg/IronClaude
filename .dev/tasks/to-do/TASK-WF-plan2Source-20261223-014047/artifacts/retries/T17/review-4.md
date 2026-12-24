f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6 tree=cd7bcb5ece6a6f5c256909dc2c509c59ca7b9f3b
The reviewer numbered this F5.1; it is F4.3 (attempt 4).
- T17.AC1: met. A missing claim row fails the coverage check (`src/superclaude/cli/review/decide/pipeline/claims.py:267`). A contradicted card goes back to the judge twice and is then BLOCKED (`claims.py:326-332`), and so are the cards that depend on it (`claims.py:295-310`). Tests are at `tests/review/decide/test_claims.py:79` and `:92`.
- T17.AC2: met. The verifier's instructions name only `Read`, `Grep` and `Glob` (`src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md:5`). What it is sent is those instructions, the claim rows and the snapshot list (`claims.py:194-209`). The test is at `tests/review/decide/test_claims.py:197`.
- T17.AC3: met. A context recorded for any stage other than `verify` is refused (`claims.py:212-232`). Tests are at `tests/review/decide/test_claims.py:233` and `:243`.
F1.1 resolved
F1.3 resolved
F1.5 resolved
F1.6 resolved
F1.9 resolved
F2.1 resolved
F2.2 resolved
F3.2 resolved
F4.1 resolved
F4.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:67 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:67 chk=n,y,n,n family=extraction fix=let the percentage pattern accept thousands commas, for example `\b\d[\d,]*(?:\.\d+)?%`, and add a test first=A4 origin=fix-induced: The code says every number is a claim "as written" (`claims.py:91`), but a percentage of 1,000 or more is still cut in two. Running the extractor, "It grew 1,200%." gives the claims "200%" and "1", and "Coverage rose 1,050.5% last week." gives "050.5%" and "1". The card wrote neither, and a "contradicted" answer on one sends the card back to the judge. This is an uncommon case.
