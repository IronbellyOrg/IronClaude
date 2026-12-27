# Revision 1 log

- old package: TASK-WF-hookReplay-20261227-125733
- new package: TASK-WF-hookReplay-20261227-130026
- old plan sha256: f64e5aa1ff6922f9b6d6902313b65348805c1bfec2b40591c545edcbcc52a991
- review report: .dev/reflect/pre-hookReplay-r1/review.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 3, "note": 4}
- changed sections: Task 1, Task 2

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Task 2: the level-aware hooks run at all four levels, compared per level, level wording removed before grouping."}
{"id": "F2", "action": "applied", "reason": "Task 1 lists the box programs and private record modes; Task 2 gained a controls test against the five current hooks."}
{"id": "F3", "action": "applied", "reason": "The detached-background payload sets run_in_background and its must-refuse command is sleep 5 &."}
```
