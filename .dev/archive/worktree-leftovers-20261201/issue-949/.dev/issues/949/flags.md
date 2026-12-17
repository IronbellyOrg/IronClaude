# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | bug | The owner describes broken coordinator ownership: claim launches leave a second coordinator instead of the primary coordinator owning all active work. |
| Type | skill | The issue pipeline's claim and launch orchestration belongs to the sc-issue-protocol skill, with a related coordinator contract change. |
| Issue type | Bug | Derived from bug mode for any area by the rule in `refs/labels.md`. |
| Complexity | Simple | Follows the requested quick depth (quick = simple, standard = medium, deep = complex). |
