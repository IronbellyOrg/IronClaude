# Related issues

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
| #655 | Overlap | This closed design includes reusing the same Run after a restart, overlapping the coordinator recovery requirement; it does not specify the project's Run lookup for fresh relay sessions. | "A restarted coordinator also has no written way to find the project's Run again." | "one Run per orchestrator, resumed after a restart" |
| #716 | Overlap | Item C5 covers coordinator Run reuse and recovery after restart. The new issue adds a specific project lookup and fixes relay delivery from fresh, unbound automation sessions. | "A restarted coordinator also has no written way to find the project's Run again." | "The coordinator creates or reuses one Orca Run for its repo at start" |

## Recommendation

post with the overlap stated: acknowledge the restart-recovery scope in closed #655 and #716 item C5, while keeping this issue focused on the observed relay failure, project-specific Run discovery and the missing coordinator lookup rule.

## Dependencies

None

## Unjudged

None
