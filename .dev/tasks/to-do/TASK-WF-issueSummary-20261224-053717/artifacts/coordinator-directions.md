# Coordinator directions given with the plan approval (2026-12-24, message msg_466f5d8139ed)

Word for word: "approved ap-1735-plan-8fdf60064f88 plan-sha256=8fdf60064f8869166b97033d469e6994c87f6c927469308c78c4c8afb7c19692 (treat an empty nextCursor as the last page; cover the two warning texts with tests). Run /sc:implement on .dev/tasks/to-do/TASK-WF-issueSummary-20261224-053717/TASK-WF-issueSummary-20261224-053717.md"

- Task 1: an empty-string `nextCursor` ends the read, like an absent or null one. This replaces the plan's "does not match `RUN_CURSOR_RE`" for the empty string only.
- Task 4: tests cover the warning texts `no successful run since` and `reason_code=none recorded`.
