# Revision 1 log

- old package: TASK-WF-part3Summary-20261227-194815
- new package: TASK-WF-part3Summary-20261227-195324
- old plan sha256: c10c6ce2d6650b0975217a8be33325475664b1c61bd3cb2dddc27fc246331164
- review report: .dev/reflect/pre-part3Summary-20261227195300/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 2, "note": 0}
- changed sections: Task 1

## Fix map

```fixmap-v1
F1 applied: Task 1, the path stays split; that part of C-0803 is recorded as not changed, citing the three tests.
F2 applied: Task 1, tempfile only is added to both allowed-import lists; the origin address is read from the settings file with pathlib and re.
```
