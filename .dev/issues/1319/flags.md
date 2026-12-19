# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Requests a process change: after one regeneration and another failed review, require surgical repair instead of the repeated regeneration currently allowed by the workflow protocol. |
| Type | skill | Review repair routing belongs to `sc-workflow-protocol` Wave 4R and its remediation rules; the workflow and tasklist commands delegate their processes to skills. |
| Issue type | Feature | derived from the mode (feature) and the area (skill) by the rule in `refs/labels.md` |
| Complexity | Simple | Follows quick depth (quick = simple, standard = medium, deep = complex). |
