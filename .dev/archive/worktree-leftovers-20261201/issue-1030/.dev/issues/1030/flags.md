# Flags decision

- Decided by: user (taken as given)
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | bug | the user passed --mode bug: a hand-run of a closeout step on an open pull request prints a result as if it had merged |
| Type | skill | the user passed --type skill: the change is in the sc-closeout-protocol skill (settle.sh, refs, tests) |
| Issue type | Bug | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Simple | follows depth (quick = simple, standard = medium, deep = complex) |
