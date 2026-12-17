# Flags decision

- Decided by: issue-worker-t2 for Type; Mode taken as given by the user
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Taken as given by the user; unchanged. |
| Type | hook | The requested feature is a Stop hook that blocks a worker from ending its turn without worker_done or ask, with an integration risk assessment. |
| Issue type | Feature | Derived from feature mode in the hook area, not tests. |
| Complexity | Simple | Follows quick depth (quick = simple, standard = medium, deep = complex). |
