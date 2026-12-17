# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Adds supported ccsession model-ID selection for agent calls and agent files alongside existing aliases, rather than repairing an established supported behavior. |
| Type | agent | The main change is agent model selection and definitions under `src/superclaude/agents/`; the alias-policy tests, ccsession launcher/shim and reference documentation support that agent capability. |
| Issue type | Feature | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Simple | follows depth (quick = simple, standard = medium, deep = complex) |
