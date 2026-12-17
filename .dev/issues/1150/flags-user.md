# Flags decision

- Decided by: user (taken as given)
- Depth: deep

| Field | Value | Reason |
|---|---|---|
| Mode | bug | The user's flag: agents skip mandatory steps and nothing stops them, a defect in how protocols are enforced. |
| Type | core | The user's flag: the guardrail spans skills, hooks and core files; core is the closest allowed area. |
| Issue type | Bug | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Complex | follows depth (quick = simple, standard = medium, deep = complex) |
