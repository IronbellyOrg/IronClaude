# Flags decision

- Decided by: orchestrator (flags given in the description, taken at face value at quick depth)
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | bug | The default environment is wrong against the owner's rule (gateway always), so this is a defect, not a new feature. |
| Type | cli | The default is chosen in `src/superclaude/cli/review/` (`select_env`), with a skill line and data file to change as well. |
| Issue type | Bug | Bug mode maps to Bug (`refs/labels.md`). |
| Complexity | Simple | Follows quick depth. The Complexity field lookup in `scout.md` failed; the field id 49604587 and the option names Complex, Medium, Simple were read earlier today for the same organization. |
