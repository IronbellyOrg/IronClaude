# Revision 1 log

- old package: TASK-WF-remediationSourc-20261220-223431
- new package: TASK-WF-remediationSourc-20261220-231023
- old plan sha256: 37457978d90953f1c13ff24262ac6b27aa6416c8d4bf7b2c9ef394248e0d8b5d
- review report: .dev/reflect/pre-remediationSourc-20261220223628/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 7, "note": 6}
- route: medium

## Fix map

```fixmap-v1
R1:F1 applied: the symlink clause names where the link is created and expects the real path's keys plus the link's own key, and a new acceptance line states the assertion shape.
R1:F2 applied: Task 6 acceptance gained a mypy before-and-after check on relay.py, with the alternative of recording that `make lint` is the repository's type check.
R1:F3 applied: Task 6 acceptance gained the `ruff format --check` line that matches the CI format step.
R1:F4 applied: Task 3 and Task 4 acceptance each name a method (run before Task 1 or against a scratch copy of the old relay.py) and ask to record the failing assertion.
R1:F5 applied: Task 3 names `_build_project_layout(tmp_path)` and its return paths, and Task 5 says its variant layouts are built inline from `tmp_path`.
R1:F6 applied: the Goal and the Task 4 acceptance are narrowed to a worker inside the worktree folder; source.md is untouched and the report already flags REQ-1238001 for the spec's owner.
R1:F7 applied: Task 1 body and Task 1 acceptance now state the removed-worktree-folder limit and the "newly scanned asks" reading.
```
