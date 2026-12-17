# Flags decision

- Decided by: user (taken as given)
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | bug | given as --mode bug: the guard never releases a guarded pull request on this fork |
| Type | skill | given as --type skill: the guard rule lives in the sc-pr-submit-protocol skill and its pr_submit core |
| Issue type | Bug | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Simple | follows depth (quick = simple, standard = medium, deep = complex) |
