# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | The owner requests a new exception to the existing role-based tier policy, not correction of a defect against an existing contract. |
| Type | skill | The tier-access implementation belongs to the ccsession-tag skill; agent files are consumers of that policy, not the enforcement layer. |
| Issue type | Feature | Derived from feature mode and a non-tests area. |
| Complexity | Simple | Follows quick depth (quick = simple). |
