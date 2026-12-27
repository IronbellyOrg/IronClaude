# Revision 1 log

- old package: TASK-WF-plan06ScanGitHar-20261226-102112
- new package: TASK-WF-plan06ScanGitHar-20261226-113408
- old plan sha256: f260b4c14af0d06828bdcc550239fe4486bf74eba9c71dfb7e5d92343f4c2013
- review report: .dev/reflect/pre-TASK-WF-plan06ScanGitHar-20261226-102112-20261226102957/REPORT.md
- finding_counts: {"blocking": 10, "label_high": 2, "medium": 9, "note": 3}
- changed sections: Constraints, Task 1, Task 2, Task 3, Task 4, Task 5

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Line 101 (Task 3 intro) now makes the scan's folder absolute before the scan changes into the project, and new line 118 adds the relative-path test with a planted script."}
{"id": "M2", "action": "applied", "reason": "Lines 24, 135 (helper command list and not-installed sentence), 137 (skill sentence giving the folder), 139 (helper prompt test) and 156 (folder placeholder in the Task 5 test) now use only the absolute folder the skill started the scan from."}
{"id": "M3", "action": "applied", "reason": "Line 162 (Task 5 control run) no longer requires a planted-program case to fail."}
{"id": "M4", "action": "applied", "reason": "Line 46 (guard list entries) moves the four entries from 'planted' to 'not visible' and gives the same proof to any entry that none of the ten command lines can start."}
{"id": "M5", "action": "applied", "reason": "Line 156 (planted-program test) now runs, with plain git, the one of the ten command lines through which the entry can start its program."}
{"id": "M6", "action": "applied", "reason": "Line 70 (checks without git) now defines a usable git folder behind a .git file, and line 85 adds the three refusal cases."}
{"id": "M7", "action": "applied", "reason": "Lines 68 (repository search) and 69 (not checked) report a passed damaged or unreadable .git folder as not checked, and line 85 adds both cases."}
{"id": "M8", "action": "applied", "reason": "Lines 68 and 69 refuse a .git folder that holds a commondir file and follow that file for a path inside a git folder, and lines 81 and 85 add the cases."}
{"id": "M9", "action": "applied", "reason": "Line 74 (filter rule) counts the other include path forms as a failed read, and line 86 adds both cases."}
{"id": "M10", "action": "applied", "reason": "Lines 72 and 74 use --list -z for every settings listing and say where a setting name ends, and line 86 adds the line-end and equals-sign cases."}
```
