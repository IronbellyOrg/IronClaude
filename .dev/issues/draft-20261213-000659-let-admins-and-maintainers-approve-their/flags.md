# Flags decision

- Decided by: orchestrator (all flags given by the user, quick depth: taken at face value)
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Given by the user with `--mode feature`. |
| Type | cli | Given by the user with `--type cli`. |
| Issue type | Feature | derived from the mode (feature) and the area (cli) by the rule in `refs/labels.md` |
| Complexity | Simple | Follows quick depth (quick = simple, standard = medium, deep = complex). |
