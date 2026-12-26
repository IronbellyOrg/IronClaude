# Evidence validator on the draft report (evidence-validator agent, sonnet alias)

Saved by the orchestrating session from the agent's reply of 2026-12-26T21:40Z. The agent had Read, Grep and Glob only.

Result: all 44 citations re-read (12 in the findings block, 32 inferred rows); none dropped. The verdict and both repairs' targets hold.

## What holds

- All 32 quotes are on the cited source lines word for word (the row for source line 61 escapes the bar character for the table).
- Compiled files exist in both `__pycache__` folders; the five relevant ones each hold one of the two removed names. `.gitignore` line 2 is `__pycache__/`.
- `_FRESHNESS_SCRIPTS` is on lines 45 and 276 of `src/superclaude/cli/install_hooks.py` and nowhere else in that file.
- The B1 repair text fits plan line 109. The sentence ending "to be listed here." is on plan line 86.

## Faults named (all corrected by `artifacts/fix_draft.py` before publishing)

1. Too broad: "the searches cover the whole repository outside .dev and .claude-audit". The constant search of plan line 58 reads Python files only and includes `.dev`.
2. The M1 repair text said "finds the same lines as before"; plan line 90 asks for the same files and the same number of lines.
3. "the last gate of Task 4": plan line 109 is followed by two more checks.
4. Overstated: "removing the source code does not remove them". Later test runs may rewrite the compiled copies of edited files; the copy of the deleted module is the one bound to remain, so B1 stands.
5. "Each was confirmed by a text search": the grounding record says "confirmed by Read".
6. The calibrator's point that grep's error-stream notice also puts the source's "prints nothing" at risk was not answered.
7. Half a quote of the calibrator; its next sentence is "This could be a second blocking problem."
8. N3 was unclear about which file Task 3 edits.
9. Too broad: quoted line numbers "will be off by the removed lines".
10. The "Match result" column names the wrong task for INF-009, INF-015 and INF-030 (the word matcher's output).
11. Minor: two paths relative to the review folder; "Escalate? No." joined a heading with its answer.

## What it could not check

The observed grep exit codes, the grep version and its message; that exactly five compiled files match; the "about 25 lines" of N1 (its search tool finds 23); recorded times, the code index's freshness, model names and the owner's quoted words; tests, lint, sync; how `superclaude evidence capture` records exit code 1.
