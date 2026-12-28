# Revision 2 log

- old package: TASK-WF-part10C4Labels-20261228-000737
- new package: TASK-WF-part10C4Labels-20261228-001038
- old plan sha256: 40e21e173c720dd75f08b667c2bc14644b4c9b30b3633829d8fc71e0a9335674
- review report: .dev/reflect/rereview-part10C4Labels-20261228001100/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 7, "note": 0}
- changed sections: Constraints, Task 1
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:F1.4", "action": "applied", "reason": "The plan now shows the proposed fix whose text has the lowest hash, and builds the entry id without the fix."}
{"id": "R1:F1.5", "action": "applied", "reason": "The plan now applies the scorer's row checks and reads the study name and freeze hash from the freeze file."}
{"id": "R1:F1.6", "action": "applied", "reason": "Each label record now holds its entry id in an entry field."}
{"id": "R1:F1.7", "action": "applied", "reason": "The labels command rebuilds the entries and refuses a saved sheet that differs."}
{"id": "R1:F1.8", "action": "applied", "reason": "The first task's acceptance line now requires three named cases."}
{"id": "R1:F1.9", "action": "applied", "reason": "All three subcommands check the study name with freeze.study_name."}
{"id": "R1:F2.1", "action": "applied", "reason": "The finding named in a label record must fit the record's question kind."}
```
