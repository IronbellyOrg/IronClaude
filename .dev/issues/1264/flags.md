# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Adds deterministic recovery for hung API retry loops, a capability outside the existing S12 terminal-error recovery rules. |
| Type | core | Extends shared session-liveness supervision and periodic sweep recovery, whose current safety rules are owned by the worker contract. |
| Issue type | Feature | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Simple | follows depth (quick = simple, standard = medium, deep = complex) |
