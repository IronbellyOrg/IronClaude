# Revision 1 log

- old package: TASK-WF-part13Source-20261227-002139
- new package: TASK-WF-part13Source-20261227-005919
- old plan sha256: 00d1c5714810cfbba9f51b97f1a7dad042fbf92d436ee82496e9f43ed6df0c26
- review report: .dev/tasks/archive/TASK-WF-part13Source-20261227-002139/artifacts/reflect-1/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 8}
- changed sections: Task 1, Task 3
- route: medium

## Fix map

# Fix map of the Medium pass (reviser: workflow-reviser, pass_kind: medium)

Bytes per finding as the reviser reported them (counted by hand, not measured): R1:M1 415 added, 1 deleted; R1:M2 196 added, 36 deleted; R1:M3 103 added, 4 deleted.

```fixmap-v1
R1:M1 applied: the guide task now drops the words about the pinned copy going on using the file, and gives a last sentence that asks the reader to wait for the installer's line only when both copies are switched on.
R1:M2 applied: the count check now counts only the 10 top-level keys that hold a single value, then the four groups, which gives 27.
R1:M3 applied: the replaced test now also starts with both ids switched on and checks that at least one command ran before checking that none names the new id.
```

Coordinator checks after the reviser returned: the fix map ids equal the brief's ids (R1:M1, R1:M2, R1:M3; none extra, missing or twice); the checkout fingerprint (sha256 of every tracked and untracked, not ignored file) is the same before and after; the original plan and the review report have the same sha256 before and after; `diff -w` of the copy against the original shows the slug line and plan lines 46, 111 and 119 only, each equal to the report's replacement text. The submodule part of the fingerprint command was refused by the launch guard and was not run.
