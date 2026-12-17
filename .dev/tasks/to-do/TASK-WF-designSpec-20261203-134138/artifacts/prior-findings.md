# Re-review of the issue 706 plan (package TASK-WF-designSpec-20261203-133402), fourth round

Verdict: FAIL. Counts blocking/medium/note: 1/1/2. Prior blockers R1-01, R3-B1, R3-B2 and R3-B3 are resolved.

finding_counts: {"blocking": 1, "label_high": 0, "medium": 1, "note": 2}

## N1. Blocking (Missing)

Where: Task 8 (the change and its check "uv run pytest tests/sweep tests/asks -q passes").
Evidence: `tests/sweep/test_cli_contract.py` line 1034 `if set(value) != set(spec):` inside `_misfits` checks an exact key set per object. `_ROW` (line 947) and `_WORKTREE` (line 962) have no `detail`, `branch` or `origin_repo`. `test_golden_v1_keys_and_types_at_every_level` (line 1079) asserts `_misfits(payload, GOLDEN_V1) == []`. Task 8 adds `detail` to each row and `branch` and `origin_repo` to each worktree entry, so this golden test fails and Task 8's own pytest check fails. The plan names no migration of it.
What changes if corrected: Task 8 also lists extending `_ROW` with `detail` (with its own key and type structure) and `_WORKTREE` with `branch` and `origin_repo` (string or None), says the rest of the golden key set stays as it is, and adds a matching acceptance criterion.

## N2. Medium

Where: Task 15 (the constant `ASK_RELAY_LINE_ENABLED`, True only when Q6 is recorded as facts only) and Task 16 (facts-only branch adds only `("watcher state", UNAVAILABLE)`).
Problem: if Task 15 runs after Q5 and Q7 are answered but before Q6, the constant ships False; if Q6 is later answered facts only, no task sets it True, so the design's ask-relay line never ships.
What changes if corrected: Task 16's facts-only branch also sets `ASK_RELAY_LINE_ENABLED` to True.

## N3. Note

`artifacts/owner-answers.md` says Tasks 6 to 19 may start; Tasks 13, 15, 16 and 19 still wait on Q5 to Q7.

## N4. Note

The Constraints line says "everything else in Tasks 13 to 18 ships normally" and leaves out Task 19.
