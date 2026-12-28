# Revision 2 log

- old package: TASK-WF-part8Source-20261228-194508
- new package: TASK-WF-part8Source-20261228-201005
- old plan sha256: 0d61083d79a6d90d1e756e60f94be61a46c56360f1218816bd95988abf9a712f
- review report: .dev/reflect/pre-part8Source-20261228-200900/review.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 3, "note": 6}
- changed sections: Constraints, Task 1, Task 2

## Fix map

```fixmap-v1
B1 applied: Task 1 helper paragraph uses the git command with both protective settings and the older-version limit; new acceptance criterion for the empty and half-made .git tests.
M1 applied: Task 1 and Task 2 name the five existing tests that must also run git init, no assertion changes.
M2 applied: Task 1 requires the package docstring in __init__.py to state the one version-control exception.
M3 applied: a Constraints line records the unchecked lock writer as a known note.
```
