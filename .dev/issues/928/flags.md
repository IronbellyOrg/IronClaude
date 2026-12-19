# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | The request adds an agent-only Coder workspace with its own GitHub login and automated workflows, rather than fixing reported faulty behavior. |
| Type | other | The main scope is workspace architecture, identity, operations and risk assessment; code review is its first use case, not the whole scope or a single agent definition. |
| Issue type | Feature | Mode is feature and the area is not tests, so `refs/labels.md` derives Feature. |
| Complexity | Simple | Follows depth quick by the prescribed mapping, not an estimate of the eventual implementation effort. |
