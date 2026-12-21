# Revision 1 log

- old package: TASK-WF-issue1550Release-20261220-163412
- new package: TASK-WF-issue1550Release-20261220-175338
- old plan sha256: 2ddc22f463e59d33135110cb55d831b64b9679686afb817e5afad67812c6665b
- review report: .dev/reflect/pre-issue1550Release-20261220163853/REPORT.md
- finding_counts: {"blocking": 5, "label_high": 0, "medium": 6, "note": 5}

## Fix map

# Fix map (workflow-reviser, pass_kind: blocking)

Review: .dev/reflect/pre-issue1550Release-20261220163853/REPORT.md (merged card adversarial/merged-card.md), blocking ids F1, F2, F3, F4, F5.
Bytes (reviser hand counts, approximate): F1 +184/-0, F2 +292/-98, F3 +307/-149, F4 +174/-82, F5 +449/-309. Measured file size: 17943 before, 18712 after (+769, including the slug change of the copy).

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Edited the Task 2 hunk for `cmd_rows` (the line ending 'files and sets only the safety rows'), which now says to set `total` again from the selected `ROWS_JSON` so the loops at file-tests.sh:511-519 and 547-548 do not read past it."}
{"id": "F2", "action": "applied", "reason": "Edited the last Task 6 acceptance criterion, which now requires the release-testing pytest command with `tests/release_prep/`, `uv run pytest`, `make lint` and `make verify-sync` along with the size report."}
{"id": "F3", "action": "applied", "reason": "Edited Task 2 criterion 3 to the script-level `open --tests full` and `rows` `mode_conflict` refusals, and added a Task 4 criterion for the command-level `/sc:release-testing --fast` stop against an open full parent."}
{"id": "F4", "action": "applied", "reason": "Edited the Task 5 parent-mode hunk (the parenthesis after 'candidate lookup') so the mode line is read as a body line equal to the marker once a trailing carriage return is removed, as `tests_mode` reads it."}
{"id": "F5", "action": "applied", "reason": "Edited the Task 5 open-parent bullet (its opening words and its closing 'when `--tests` disagrees' clause) and the resume acceptance criterion so the pipeline compares the parent's mode with the mode it would pick, with or without `--tests`, and stops on any difference."}
```
