# Related issues

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
| #733 | Related | Both address worker launch conditions, but #733 adds unattended implementation and its review gate, not a required launch-context matrix carried through specification, design, workflow and PR review. No shared deliverable or necessary dependency is established. | "one row per component and launch path" | "The caller is a coordinator-started worker in a worktree" |
| #769 | None | Trimming session startup tokens is separate from tracing runtime identifiers and requiring launch-state evidence throughout the pipeline; no shared work or dependency is established. | "No template or gate asks where a session gets each runtime id per launch path." | "Cut the start-up context that every Claude Code session on this fleet pays before its first answer." |

## Recommendation

None

## Dependencies

None

## Unjudged

None
