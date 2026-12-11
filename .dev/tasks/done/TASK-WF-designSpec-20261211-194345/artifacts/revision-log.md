# Revision 1 log

- old package: TASK-WF-designSpec-20261211-185353
- new package: TASK-WF-designSpec-20261211-194345
- old plan sha256: 940dc494e3794705790d2c1ba0e3645d0a31ce5ebcbc4e213f0cecd63eabf838
- review report: .dev/reflect/pre-designSpec-20261211190002/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 2, "note": 3}

## Fix map

# Fix map (surgical route, cycle 1)

Review report: .dev/reflect/pre-designSpec-20261211190002/REPORT.md (finding ids M1 to M8). Reviser: workflow-reviser agent (blocking ids M1, M2, M3 only).

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Task 2 body: the paragraph ending 'that those tests use.' gained the gate_open fixture, the _seed_unknown helper with a gh_world world, the now-within-24-hours rule, the first retry_state pending assertion and the counter reset."}
{"id": "M2", "action": "applied", "reason": "Task 2 acceptance: the bullet 'The counting wrapper test shows exactly one read_tail call in each of the four cases' now says one call with a pending retry, one without, none with audit=None and none when the store read raises."}
{"id": "M3", "action": "applied", "reason": "Task 13 acceptance gained one bullet (make sync-dev, then the full uv run pytest, make lint and make verify-sync); the Task 12 bullet 'make verify-sync still passes and no file under .claude/ is changed' now says no tracked file under .claude/ changes."}
```

## Extra edits by the orchestrator (owner's story step 6: fix every gap the check names)

The workflow protocol repairs blocking findings only. The story that drives this run orders every named gap fixed before implementing, so the orchestrator also edited the copy, with one Edit call each, for the non-blocking findings. They are part of this revision and are covered by the re-review.

- M4 (Medium), Task 9 body: the all-token test now covers the four printed tokens and checks that `complete` prints no tag.
- M5 (Medium), Task 10 body: the exactly-at-the-limit file is described as complete JSON object lines ending in a newline.
- M6 (Note), Task 3 body: one sentence that one test is red until Task 4 and that Phase 2 is committed as one unit.
- M7 (Note), Task 5 body: the invalid discovery count rule now states the spec test `type(v) is int and v >= 0`.
- M8 (Note), Task 12 body: places are found by heading or quoted sentence, not by line number.
