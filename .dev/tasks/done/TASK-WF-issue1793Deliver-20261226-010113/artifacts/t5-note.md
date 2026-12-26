# Task 5: the two edits of item 6, for the second commit

Item 6 of `.dev/issues/1793/ponytail-review-d3.md` (the wording follow-up of deliverable 2). Two edits, both exact string replacements, each string found exactly once in its file.

## Edit 1: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (Wave 1 step 8, line 199)

Old string:

```
Any state other than `fresh` only means Wave 3 uses the local floor of Grep, Glob and Read.
```

New string:

```
Any state other than `fresh` only means the lead and the agent use the local floor of Grep, Glob and Read.
```

## Edit 2: `tests/commands/test_auggie_review_engine.py` (the constant `FLOOR_SENTENCE`, lines 1388 and 1389)

Old string (two lines, each with four leading spaces):

```
    "Any state other than `fresh` only means Wave 3 uses the local floor of "
    "Grep, Glob and Read."
```

New string (two lines, each with four leading spaces):

```
    "Any state other than `fresh` only means the lead and the agent use the "
    "local floor of Grep, Glob and Read."
```

The two source lines join to the new sentence of edit 1. No assertion is added, removed or weakened; `git diff -U0 -- tests` shows one hunk, `-1388,2 +1388,2`.

## Reason, for the message of the second commit

The old sentence named Wave 3 only. The reviewer agent of Wave 2 also uses codegraph only when the state is `fresh` (`src/superclaude/agents/auggie-reviewer.md`, the Codegraph bullet of `## Reading rules`), and the `checkout_is_reviewed` paragraph of the skill already says "every codegraph use by the lead and the agent". The new sentence names both readers. The test constant changes with it because the test pins only the wording of that sentence; the behaviour it checks (the sentence is in Wave 1 step 8) is the same.

## sha256 of the three delivery files on the final text (2026-12-26, after both edits)

| File | sha256 |
|---|---|
| `src/superclaude/commands/auggie-review.md` | `9788e2083d3969e43bfee63b0d7e0cc72962629cb674c54e8c0e80712dd5c6c2` |
| `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` | `06bc2ed62a72a6df22a9736d032b78f56d6c3b71d84c5f0c7b66db20cac4ecd4` |
| `tests/commands/test_auggie_review_engine.py` | `fb0f99cc61998bc84ae9c72dceb627abb69c2669736ce26d49fe5055f5689c62` |

With the two old strings put back, `git diff -- src tests` is byte for byte `./artifacts/t4-items-1-5.patch` (the first commit); with the two new strings put back, the three files have the hashes above (the second commit).

## Checks

- `make sync-dev`, `make verify-sync` and `make lint`: all exit 0; `./artifacts/t5-sync.log` (lines 11, 261 and 463).
- The baseline command on the final text: `./artifacts/t5-test.log` (line 86: 5655 passed; exit 0).
- The full run on the final text: `./artifacts/t5-full-run.md`.
