# Flags decision

- Decided by: issue-worker-t2 (mode taken from the user)
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Taken from the user's supplied mode. |
| Type | skill | The skill runs the whole Decide pipeline; the review-engine CLI module supplies checks and the command starts the skill. |
| Issue type | Feature | The rule in `refs/labels.md` maps feature mode with a non-tests area to Feature, which is listed in scout.md. |
| Complexity | Simple | Follows depth: quick = Simple; this option is listed in scout.md. |
