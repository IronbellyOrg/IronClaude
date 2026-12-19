# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Requests a changed ignore policy that keeps collaborative planning artifacts while excluding noise, not a reported regression. |
| Type | skill | The installed setup-bmad skill writes the blanket `/_bmad-output/` exclusion to the project's Git exclude file. |
| Issue type | Feature | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Simple | follows depth (quick = simple, standard = medium, deep = complex) |
