# Revision 1 log

- old package: TASK-WF-part11PlanSource-20261227-051320
- new package: TASK-WF-part11PlanSource-20261227-053045
- old plan sha256: 7d40718ec4a041cc18c53d6bdbcada2c334dab2f3acb1d96d7e9c499a9b9686a
- review report: .dev/tasks/archive/TASK-WF-part11PlanSource-20261227-051320/artifacts/reflect-1/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 3, "note": 2}
- changed sections: Task 2

## Fix map

```fixmap-v1
F1: applied - The acceptance line now allows the one remaining call in install_hooks.py and forbids it only in the five changed installers.
F2: applied - Each caller reads target.exists() outside every try and passes the result in, the new exception is caught first, and the parent folder is made before the call.
```
