# Flags decision

- Decided by: user (taken as given)
- Depth: standard

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Adds a new release preparation command and skill rather than fixing existing behavior. |
| Type | skill | The skill owns the ordered workflow and checks; the thin command, read-only script and tests support it. |
| Issue type | Feature | The rule in `refs/labels.md` maps feature mode in any area other than tests to Feature. |
| Complexity | Medium | The rule in `refs/labels.md` maps standard depth to Medium. |

## Validation

no difference

`feature` is right because the description adds a new command and skill. Among the allowed areas, `skill` fits better than `command`: the command only checks arguments and activates the skill, while the skill owns the ordered workflow and checks, supported by the repo script and tests. Choosing `command` instead would not change the mode label, GitHub issue type or complexity; `refs/labels.md` says the area is recorded here and decides nothing else. Both user flags remain unchanged.
