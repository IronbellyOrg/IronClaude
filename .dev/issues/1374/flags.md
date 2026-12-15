# Flags decision

- Decided by: user (taken as given)
- Depth: standard

| Field | Value | Reason |
|---|---|---|
| Mode | feature | passed as `--mode feature`; the request adds a capability (release-prep nests post-release) |
| Type | skill | passed as `--type skill`; the change is to the release-prep and post-release skills |
| Issue type | Feature | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Medium | follows depth (quick = simple, standard = medium, deep = complex) |

Validation: agrees with the user's flags.
