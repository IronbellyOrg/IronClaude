# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Adds an outside-session scheduled check and change-only wake-up; WC-16 currently assigns the sweep to the coordinator and explicitly adds no scheduler. |
| Type | core | The coordinator loop is defined in WC-16 of the core worker contract; the existing CLI sweep supplies read-only observations rather than owning scheduling or session wake-ups. |
| Issue type | derived by the orchestrator | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Simple | follows depth (quick = simple, standard = medium, deep = complex) |
