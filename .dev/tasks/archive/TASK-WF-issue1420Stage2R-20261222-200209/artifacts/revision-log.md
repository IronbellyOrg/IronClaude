# Revision 2 log

- old package: TASK-WF-issue1420Stage2R-20261222-192102
- new package: TASK-WF-issue1420Stage2R-20261222-200209
- old plan sha256: 2b025febf05c9faf4ce9d6d3029bb41f9e66bcc119548a1fe103d75cf99118ca
- review report: .dev/reflect/pre-TASK-WF-issue1420Stage2R-20261222-192102-20261222192417/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 4, "note": 6}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Edited the Task 7 body sentence that began 'Add tests to ...' (now first changes the `_compare` helper at line 546 to return only the problems, keeping the six existing assertions) and the Task 7 acceptance bullet on `uv run pytest tests/ci_support/test_selection_check.py -q` (now says the six existing `_compare` assertions stay unedited)."}
{"id": "F2", "action": "applied", "reason": "Edited the Task 11 ranking-step clause (the guard file is now named by its path, no longer called 'the serial hook file', and S-03 and S-04 keep it) and the Task 11 acceptance bullet 'no file appears in two manifests, and the serial hook file appears in none' (now scoped to the S-01 and S-02 remainder files, requires `trials` to report no overlap of selected tests, and names `tests/cli/test_verify_sync_hooks.py` as the serial-only file no manifest names)."}
{"id": "F3", "action": "applied", "reason": "Added one sentence in Task 13 step six, right after 'S-03 to S-10 change the test code or the lane table named in the design.', requiring the baseline manifest verified on the baseline commit, a reviewed old-to-new and removal map on the candidate branch, the mapped manifest run and verified, and the map recorded with the results."}
{"id": "F4", "action": "applied", "reason": "Added one sentence in Task 13 step six, right before 'The run:', saying S-05 and S-06 branches also exercise the changed lane selection through the real lanes and record the collected sets and outcomes of the source and destination lanes, because `ci-trial.yml` ignores the lane table and the ledger."}
```
