# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Adds API-error-specific detection within minutes and a coordinator retry message; the existing liveness rules cover generic idle recovery, not this explicit recovery trigger. |
| Type | core | Coordinator supervision and permitted recovery actions are defined in the core WORKER-CONTRACT.md liveness rules. |
| Issue type | Feature | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Simple | follows depth (quick = simple, standard = medium, deep = complex) |
