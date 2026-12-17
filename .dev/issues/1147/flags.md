# Flags decision

- Decided by: issue-worker-t2
- Depth: standard

| Field | Value | Reason |
|---|---|---|
| Mode | bug | The description reports failed plan reviews reaching pull requests despite blocking findings; this is a failure of the existing review and submission gates, so the user's bug mode fits. |
| Type | skill | The described work concerns workflow, issue-claim, PR submission and implementation skill protocols, including the workflow remediation script; skill is the appropriate primary area. |
| Issue type | Bug | Derived from bug mode regardless of area by refs/labels.md; scout.md lists Bug as an available repo issue type. |
| Complexity | Medium | Follows the user's standard depth under create Wave 2 and refs/labels.md; scout.md lists Medium as an available Complexity option. |

Disagreements with the user's flags: None. Keep --mode bug, --type skill and --depth standard. This is a quick classification validation of description.md and scout.md, not verification of the incident claims or a substitute for the requested troubleshoot run.
