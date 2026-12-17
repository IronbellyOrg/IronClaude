# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Adds an Implement trigger and automatic pipeline status transitions; the current watcher explicitly accepts only Research, Spec, Plan and Debug. |
| Type | cli | The primary runtime area is the Python issue watcher under `src/superclaude/cli/issue_watch/`: `predicates.py` gates Project Status and `launch.py` maps it to claim stages; coordinator and `/sc:issue` changes support that flow. |
| Issue type | Feature | Derived from feature mode and the non-tests area by the rule in `refs/labels.md`; Feature is available in the repo per `scout.md`. |
| Complexity | Simple | Follows depth by rule: quick = Simple, standard = Medium, deep = Complex; this is not an independent estimate of the implementation effort. |
