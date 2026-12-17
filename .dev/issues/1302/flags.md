# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | bug | Corrects existing rule wording that the description says issue 1091 found unverified; it does not request a new capability. |
| Type | core | The primary change is to the worker contract's WC-18 rule and related core guidance; the four quoted test assertions support that correction rather than making this a tests-only change. |
| Issue type | Bug | derived by the orchestrator from the mode (a bug is Bug, `refs/labels.md`) |
| Complexity | Simple | Follows quick depth: a bounded wording correction with corresponding updates to four pinned test assertions. |
