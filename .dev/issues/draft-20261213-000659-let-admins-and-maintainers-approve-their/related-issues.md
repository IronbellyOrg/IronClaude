# Related issues

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
| #716 | Related | The coordinator work is adjacent to the issue watcher, but does not request the launch-account approval change. | "in the issue watcher" | "the coordinator, the watcher and the TUI dashboard" |
| #655 | Related | This closed orchestrator design covers the watcher and its approval gate, but proposes removing that gate rather than changing the launch-account rule. | "in the issue watcher" | "the approval label, approver list and FU-9" |
| #674 | None | This closed issue concerns closeout design findings, not watcher approver rules. |  |  |
| #753 | Overlap | This closed issue already asks for the launch account to count through its admin or maintain role and for the warning to be reconsidered. The new description adds a specific default change and documentation updates. | "Change the default so the launch account approves through its role when it holds maintain or admin" | "The launch account counts when it holds admin or maintain and is not listed in `approval_excluded_ids`" |
| #900 | Related | The protected approvers-list work touches the same watcher approval area, but does not request the new default. | "the issue watcher" | "The list of accounts allowed to approve work for the issue watcher" |

## Recommendation

post with the overlap stated: #753 is closed and covers the role-based outcome, while the new issue specifies the default and follow-up wording changes.

Non-shortlisted #1138 also concerns the watcher approver rule and the interaction of role-based approval with the approvers file; it was not judged.

## Dependencies

None

## Unjudged

None
