# Related issues

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
| #655 | None | The closed issue concerns an issue-polling orchestrator, not the security-review receipt or the merge guard's release decision. |  |  |
| #1047 | Overlap | The closed issue covers the guard's final release after Codex security review; the new issue addresses the missing current-head receipt signal. | "define security_review 'answered' from that signal for the pull request's current head" | "every started review, including Codex security review, has answered" |

## Recommendation

post with the overlap stated: #1047 covers the final release condition, while the new issue identifies a specific missing receipt signal and the resulting failure to release.

## Dependencies

None

## Unjudged

None
