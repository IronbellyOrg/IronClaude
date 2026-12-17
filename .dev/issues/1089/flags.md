# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Requests a new project setup script and repeatable configuration workflow, rather than a fix for a reported failure. |
| Type | install | The main purpose is to configure a project's prerequisites so IronClaude/Coder workflows work, including GitHub settings and local script setup. |
| Issue type | Feature | Mode is feature and the area is install, not tests, so the labels rule selects Feature. |
| Complexity | Simple | No depth was supplied, so depth defaults to quick; quick maps to Simple by rule, regardless of the requested scope. |
