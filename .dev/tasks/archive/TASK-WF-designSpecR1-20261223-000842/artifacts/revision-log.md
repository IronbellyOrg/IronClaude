# Revision 2 log

- old package: TASK-WF-designSpecR1-20261222-230129
- new package: TASK-WF-designSpecR1-20261223-000842
- old plan sha256: 7ec433c46276a830d876e280b6958ee2ac5fc8e2fba744c5fb9f4091e45a6ee4
- review report: .dev/reflect/pre-designSpecR1-20261222230433/REPORT.md
- finding_counts: {"blocking": 7, "label_high": 0, "medium": 11, "note": 2}

## Fix map

## Fix map

```fixmap-v1
{"id": "D-001", "action": "applied", "reason": "Edited Task 9 acceptance, the 100-worktree fixture bullet, which now says the scan without progress already exceeds 1,835,008 bytes and lists the post-step-2 state. I added a shorter-lists fixture bullet and the stop-rule bullet in the same hunk."}
{"id": "D-002", "action": "applied", "reason": "Edited Task 3 acceptance: the two-complete, one-blocked, one-untouched fixture now expects phase blocked. I added the running definition bullet and the running fixtures (started task, retrying task)."}
{"id": "D-003", "action": "applied", "reason": "Edited Task 5 (the parse_consumer sentence and the unknown-field acceptance bullet), Task 11 (the parse_sweep sentence), and Task 13 (the View sentence, the snapshot root progress sentence with the open inner schema and the banned-word guard handling, and a new unknown-field-survives bullet)."}
{"id": "D-004", "action": "applied", "reason": "Edited the Task 9 acceptance sentence on byte-equal output to say that after a step-2 cut only progress, the emptied packages lists and the new packages_omitted keys differ."}
{"id": "D-005", "action": "applied", "reason": "Edited the Task 13 acceptance bullet on the band data: the Known measure is now active-measurable over active plus unknown. It says the worktree counts are not decremented when rows are dropped and adds an idle-worktree fixture."}
{"id": "D-006", "action": "applied", "reason": "Edited the Task 2 constants sentence (PROGRESS_SCHEMA_VERSION) and the Task 5 AST-test bullet (four progress constants only, other modules keep their own SCHEMA_VERSION)."}
{"id": "D-007", "action": "applied", "reason": "Edited Task 1 (the worktrees[] reason enum with the five words and the unscanned-text mapping, plus its acceptance bullet), Task 4 (the unknown_worktree sentence and the schema-validation bullet), Task 6 (the _failed_worktree reason words) and Task 7 (the unknown-evidence reasons)."}
```
