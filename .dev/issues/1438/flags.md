# Flags decision

- Decided by: issue-worker-t2 (type choice; user mode retained)
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Given by the user; retained unchanged. |
| Type | cli | The requested capability belongs to the shared review engine under src/superclaude/cli/review/, including panel model selection, rather than only a consuming command or skill. |
| Issue type | Feature | Feature work outside the tests area; the evaluations support the requested grader and judge capability rather than making this a tests-only issue. |
| Complexity | Simple | Follows the given quick depth rule, not an independent estimate of implementation effort. |
