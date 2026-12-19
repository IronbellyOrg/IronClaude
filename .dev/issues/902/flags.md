# Flags decision

- Decided by: issue-worker-t2 for the type; mode taken as given from the user
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | bug | Taken as given from the user: the existing guard blocks human-directed agent commits too strictly. |
| Type | hook | The description identifies the session launch-level guard hook as the component refusing commits; the requested correction concerns that hook's permission enforcement. |
| Issue type | Bug | The rule in `refs/labels.md` maps mode bug to Bug for every area. |
| Complexity | Simple | Complexity follows the requested quick depth: quick = Simple. |
