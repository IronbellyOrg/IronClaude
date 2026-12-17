# Revision 1 log

- old package: TASK-WF-issueSummary-20261213-023043
- new package: TASK-WF-issueSummary-20261213-030927
- old plan sha256: e10d4b2cbcffcfcca9c3492df13b4a3495cfedb9bd5a633fd58debcaa7e345e4
- review report: .dev/reflect/pre-TASK-WF-issueSummary-20261213-023043-20261213023748/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 1, "note": 7}

## Fix map

## Fix map

```fixmap-v1
{"id": "F-1", "action": "applied", "reason": "Task 1: the paragraph now also makes `single_run` read `runs` only when `scope` is a dict and states what `check` and `send` then do, and the second acceptance bullet adds the `[\"x\"]` scope case for `relay.check` and `relay.send`."}
{"id": "F-2", "action": "applied", "reason": "Task 7: the import of `CURSOR_RE` from `.probes` is replaced by a local copy in `ledger.py`, an acceptance bullet tests the copy equals `probes.CURSOR_RE`, and the final pytest run adds `tests/run_ledger`."}
```
