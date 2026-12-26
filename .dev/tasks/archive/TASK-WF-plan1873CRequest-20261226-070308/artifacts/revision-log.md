# Revision 1 log

- old package: TASK-WF-plan1873CRequest-20261226-062320
- new package: TASK-WF-plan1873CRequest-20261226-070308
- old plan sha256: e5798586c4ca8870b9ea26622fa12d0afcb23afd808620d2ce96a1abb15cde0f
- review report: .dev/reflect/pre-plan1873CRequest-20261226063344/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 4, "note": 3}
- changed sections: Constraints, Task 2, Task 4, Task 6

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired the three blocking findings (M1, M2, M3) in the candidate plan copy. No other file was touched. |
| NEXT | A fresh reviewer checks the changed lines. I have not graded them. |

The edited plan is `/tmp/sc-workflow-revise.27ymyzox/TASK-WF-plan1873CRequest-20261226-070308/TASK-WF-plan1873CRequest-20261226-070308.md`.

**Size:** 54,504 bytes before and 56,440 bytes after (net +1,936). Both totals are byte counts taken with the search tool. The added and deleted split per finding comes from those counts and the replaced text.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| M1: the draw is never run twice with a rejections file | 664 | 9 |
| M2: the last saved records are never scanned for secrets | 609 | 42 |
| M3: the user's and machine's git attributes files stay active | 714 | 0 |
| **Total** | **1,987** | **51** |

The frontmatter, headings and task numbering are unchanged, and no stated test count needed updating. I left the medium findings and notes alone. I ran no commands or tests.

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Changed hunks: line 127 (two function calls with the same non-empty rejections give equal records), line 133 (the existing two-run command test writes to a different output file and ends with exit code 0) and new line 134 (two command runs with a valid rejections file give equal files, and the rejected candidate's slot visibly changes)."}
{"id": "M2", "action": "applied", "reason": "Changed hunks: line 27 (the constraint now promises the scan as Task 6's last step), line 188 (the scan runs last, covers subfolders, lists each file read, stops on a match in a make record and states what it does not cover) and line 192 (the make checks run after everything except the record scan)."}
{"id": "M3", "action": "applied", "reason": "Changed hunks: line 29 (every git call switches off both attributes files, inherited GIT_ variables are removed, and the known limit names .gitattributes in the working folder), line 28 (test git commands share only the two GIT_CONFIG_ settings) and line 83 (new test with a per-user attributes file that marks the file -diff)."}
```
