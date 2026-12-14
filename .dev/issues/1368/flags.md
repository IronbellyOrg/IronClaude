# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | feature | User supplied `--mode feature`; kept unchanged. |
| Type | cicd | The request is Gitflow automation that keeps the Coordinator branch current across existing and new workspaces, so delivery workflow automation is the closest area. |
| Issue type | Feature | derived from the mode and the area by the rule in `refs/labels.md` (a feature outside the area `tests`) |
| Complexity | Simple | Follows quick depth; Simple is an available option in the scout. |

Evidence limit: Reading the draft directory's `related-issues.md` returned file does not exist. This quick-depth choice uses `description.md` and `scout.md`, the inputs specified by Wave 2; related-issue evidence was not checked.
