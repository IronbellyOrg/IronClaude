# Flags decision

- Decided by: orchestrator (no --mode, --type or --depth given; the default depth quick applies and the mode and area follow from the description)
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | The description asks for a new Ready status in the watcher's trigger list. |
| Type | cli | The watcher is the `superclaude issue-watch` command group under `src/superclaude/cli/issue_watch/`. |
| Issue type | Feature | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Simple | follows depth (quick = simple, standard = medium, deep = complex) |
