# Revision 3 log

- old package: TASK-WF-plan06ScanGitHar-20261226-114741
- new package: TASK-WF-plan06ScanGitHar-20261226-115247
- old plan sha256: 17f16f9e84ca119efddbcf2ec77723a7f6b4a31b13d22ee2210f6f4fecb8aa71
- review report: .dev/reflect/pre-TASK-WF-plan06ScanGitHar-20261226-114741-review3/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 13, "note": 0}
- changed sections: Task 1, Task 2, Task 3, Task 4
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R2:F2", "action": "applied", "reason": "Task 4 now changes the scan step so a project copy of the scan script inside a scanned project is not run, no git-state helper is started, and both are listed as not checked."}
{"id": "R2:F3", "action": "applied", "reason": "The unreadable included file now sits behind a condition that does not match, and the user-name include case uses the account nobody, which has no real home."}
{"id": "R2:F4", "action": "applied", "reason": "The relative-path test now first shows that the planted script runs, then removes the marker."}
{"id": "R2:F5", "action": "applied", "reason": "A .git folder must now pass the same HEAD content test, with cases for an empty and a garbage HEAD."}
{"id": "R3:M11", "action": "applied", "reason": "core.bare is read as a yes-or-no value, a value git rejects is not checked, cases were added, and the cost sentence about unusable values was narrowed to agree."}
{"id": "R3:M12", "action": "applied", "reason": "The answer false for a git folder or bare repository now comes only after the owner check and one settings read, with a broken bare repository case."}
{"id": "R3:M13", "action": "applied", "reason": "The helper prompt gains sentences for status 3 with no output and for a question git fails on, and its test requires them."}
{"id": "R3:M14", "action": "applied", "reason": "A private folder that cannot be made is now not checked, with its own reason and a test case."}
{"id": "R3:M15", "action": "applied", "reason": "The cost text and the skill sentence now also name the user's settings included under a condition on the project's folder."}
{"id": "R3:M16", "action": "applied", "reason": "The file system boundary is now found by comparing device numbers with stat, with a case that uses a fake stat."}
{"id": "R3:M17", "action": "applied", "reason": "Ceiling folders are resolved to real paths before comparison, with a case for a ceiling written through a link."}
{"id": "R3:M18", "action": "applied", "reason": "Cases for 50 included files (answered) and 51 (refused) were added, with system settings off so the count is exact."}
{"id": "R3:M19", "action": "applied", "reason": "A TMPDIR that is relative or inside the project is replaced by /tmp, with a case for each."}
```
