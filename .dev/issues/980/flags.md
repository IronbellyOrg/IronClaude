# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | bug | Taken as given from the user's explicit mode: existing worker questions fail to reach the coordinator and owner. |
| Type | core | The gap concerns the shared worker contract and coordinator rules for receiving and relaying asks without an active Dispatch; the implementation mechanism remains undecided. |
| Issue type | Bug | Derived from bug mode; this is not a tests-only issue. |
| Complexity | Simple | Follows quick depth (quick = Simple), not an estimate of the eventual implementation effort. |
