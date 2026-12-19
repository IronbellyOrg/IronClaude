# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Taken as given from the user's explicit --mode feature. |
| Type | core | The shared worker contract and coordinator duties govern delegation of blocked process launches across skills and commands; this is not primarily a change to the enforcing hook. |
| Issue type | Feature | Feature mode with the core area maps to Feature by the rule in `refs/labels.md`. |
| Complexity | Simple | Follows quick depth (quick = simple), rather than estimating implementation breadth. |
